"""Verify generated data against the immutable v1.4 archive and report sizes."""
import argparse
import gzip
import json
from pathlib import Path
import zipfile
from preprocess import analysis, parse

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'


def run(source):
    with zipfile.ZipFile(source) as z:
        entries = {Path(n).name: z.read(n) for n in z.namelist() if '/data/' in n and n.endswith('.js')}
    old_ex, old_stats, old_graph = analysis(entries['analysis.js'].decode())
    original_districts = parse(entries['districts.js'].decode())
    a = json.loads((DATA / 'analysis.json').read_text())
    topo = json.loads((DATA / 'roads.topojson').read_text())
    net = json.loads((DATA / 'network.json').read_text())
    assert a['stats'] == old_stats
    assert a['districts'] == original_districts
    old_lengths = {str(f['properties']['fid']): f['properties']['panjang_terpapar_m'] for f in old_ex['features'] if f['properties']['tipe'] == 'Jalan terpapar'}
    assert {k: v['m'] for k, v in a['exposure'].items()} == old_lengths
    nodes, index, seen, edges = [], {}, set(), []
    arcs = []
    for arc in topo['arcs']:
        x = y = 0
        coords = []
        for dx, dy in arc:
            x += dx
            y += dy
            coords.append((x, y))
        arcs.append(coords)
        for p, q in zip(coords, coords[1:]):
            ids = []
            for c in [p, q]:
                if c not in index:
                    index[c] = len(nodes)
                    nodes.append([c[0]/1e6, c[1]/1e6])
                ids.append(index[c])
            key = tuple(sorted(ids))
            if ids[0] != ids[1] and key not in seen:
                seen.add(key)
                edges.append(ids)
    blocked = set(net['blocked_edges'])
    assert nodes == old_graph['nodes']
    assert [[x, y, net['weights_cm'][i]/100, int(i in blocked)] for i, (x, y) in enumerate(edges)] == old_graph['edges']
    road_ids = {f['id'] for f in topo['objects']['roads']['geometries']}
    transit_ids = {f['id'] for f in json.loads((DATA / 'transit.geojson').read_text())['features']}
    assert len(road_ids) == old_stats['roadCount'] and len(transit_ids) == old_stats['stopCount']
    assert len(a['exposed_transit']) == old_stats['exposedStopCount'] and set(a['exposed_transit']) <= transit_ids
    for scope in [a['exposure']] + [h['clips'] for h in a['hotspots'].values()]:
        assert set(scope) <= road_ids
        for v in scope.values():
            assert v['spans'] or v['m'] == 0
            for i, j, t0, t1 in v['spans']:
                assert 0 <= i < len(arcs) and 0 <= j < len(arcs[i])-1 and 0 <= t0 < t1 <= 1
    def size(b): return {'raw_bytes': len(b), 'gzip_bytes': len(gzip.compress(b, mtime=0))}
    before = {n: size(b) for n, b in sorted(entries.items())}
    after = {f.name: size(f.read_bytes()) for f in sorted(DATA.iterdir()) if f.suffix != '.js'}
    totals = {label: {k: sum(x[k] for x in fs.values()) for k in ('raw_bytes','gzip_bytes')} for label, fs in [('before', before), ('after', after)]}
    totals['initial_after'] = {k: totals['after'][k] - after['network.json'][k] for k in ('raw_bytes','gzip_bytes')}
    result = {'regression':'PASS', 'stats':a['stats'], 'districts':a['districts'], 'blocked_edges':len(blocked), 'before':before, 'after':after, 'totals':totals}
    (ROOT / 'verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', required=True, type=Path)
    run(parser.parse_args().source)
