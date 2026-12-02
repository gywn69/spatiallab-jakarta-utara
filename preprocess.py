"""Build assets from original v1.4 archive, preserving analytical precision."""
import argparse,json,pathlib,zipfile,tempfile,subprocess,sys
from shapely.geometry import shape,LineString,Point
from shapely.ops import transform,unary_union
from shapely import make_valid,prepare
from pyproj import Transformer
ROOT=pathlib.Path(__file__).resolve().parent
FWD=Transformer.from_crs(4326,32748,always_xy=True).transform
def parse(s):return json.loads(s.split('=',1)[1].strip().rstrip(';'))
def analysis(s):
 a,b=s.split(';\nconst stats=');b,c=b.split(';\nconst graphData=');return parse(a),json.loads(b),json.loads(c.rstrip(';'))
def rounded(x):return [rounded(v) for v in x] if isinstance(x,(list,tuple)) else round(x,5)
def clean(f,keys):
 a=f['properties'];g=f['geometry'];return {'type':'Feature','id':str(a['fid']),'properties':{k:a[k] for k in keys if a.get(k) not in (None,'')},'geometry':{'type':g['type'],'coordinates':rounded(g['coordinates'])}}
def write(n,o):(ROOT/'data'/n).write_text(json.dumps(o,ensure_ascii=False,separators=(',',':'),allow_nan=False))
def fc(fs):return {'type':'FeatureCollection','features':fs}
def parts(g):
 if g.is_empty:return
 if g.geom_type=='LineString':yield g
 elif hasattr(g,'geoms'):
  for x in g.geoms:yield from parts(x)
def run(source):
 with tempfile.TemporaryDirectory() as tmp:
  with zipfile.ZipFile(source) as z:z.extractall(tmp)
  p=next(pathlib.Path(tmp).glob('*/preprocess.py')).parent;d=p/'data'
  old=analysis((d/'analysis.js').read_text());oldrows=parse((d/'districts.js').read_text())
  for s in ['preprocess.py','summarize.py']:subprocess.run([sys.executable,str(p/s)],check=True)
  ex,stats,graph=analysis((d/'analysis.js').read_text());rows=parse((d/'districts.js').read_text());assert (ex,stats,graph)==old and rows==oldrows
  boundary,floods,roads,stops=[parse((d/(n+'.js')).read_text())['features'] for n in ['JakartaUtara_1','GenanganBerulang_2','JaringanJalan_3','TransportasiUmum_4']]
 fgs=[make_valid(transform(FWD,shape(f['geometry']))) for f in floods];union=unary_union(fgs);prepare(union)
 hotspot={str(f['properties']['fid']):{'road_m':0.,'roads':[],'transit':[],'clips':{}} for f in floods};exlength={str(f['properties']['fid']):f['properties']['panjang_terpapar_m'] for f in ex['features'] if f['properties']['tipe']=='Jalan terpapar'}
 arcs=[];objects=[];nodes=[];nodeidx={};edges=[];seen=set();exposure={}
 def node(c):
  k=tuple(round(v,6) for v in c[:2]);i=nodeidx.get(k)
  if i is None:i=len(nodes);nodeidx[k]=i;nodes.append(list(k))
  return i
 for r in roads:
  a=r['properties'];fid=str(a['fid']);g=transform(FWD,shape(r['geometry']));ids=[];hits=[]
  if fid in exlength:exposure[fid]={'m':exlength[fid],'spans':[]}
  for f,fg in zip(floods,fgs):
   if fg.intersects(g):
    m=fg.intersection(g).length
    if m>0:
     h=hotspot[str(f['properties']['fid'])];h['road_m']+=m;h['roads'].append(fid);clip={'m':round(m,2),'spans':[]};h['clips'][fid]=clip;hits.append((fg,clip))
  for line in r['geometry']['coordinates']:
   arcid=len(arcs);ids.append([arcid]);prev=(0,0);arr=[]
   for c in line:
    q=tuple(int(round(round(v,6)*1e6)) for v in c[:2]);arr.append([q[0]-prev[0],q[1]-prev[1]]);prev=q
   arcs.append(arr)
   for k,(a0,b0) in enumerate(zip(line,line[1:])):
    i,j=node(a0),node(b0);key=tuple(sorted((i,j)))
    if i!=j and key not in seen:seen.add(key);edges.append([i,j])
    if fid in exposure or hits:
     seg=LineString([FWD(*a0[:2]),FWD(*b0[:2])])
     if seg.length:
      for poly,clip in ([(union,exposure[fid])] if fid in exposure else [])+hits:
       if poly.intersects(seg):
        for s in parts(seg.intersection(poly)):
         t0,t1=sorted(seg.project(Point(v),normalized=True) for v in [s.coords[0],s.coords[-1]])
         if round(t1,7)>round(t0,7):clip['spans'].append([arcid,k,round(t0,7),round(t1,7)])
  prop={k:a[k] for k in ['nama_jalan','kecamatan','kode_fungsi','lebar_m'] if a.get(k) not in (None,'')};prop['length_m']=round(g.length,2)
  objects.append({'type':'MultiLineString','id':fid,'properties':prop,'arcs':ids})
 assert nodes==graph['nodes'];assert edges==[e[:2] for e in graph['edges']]
 transit=[]
 for s in stops:
  g=transform(FWD,shape(s['geometry']));fid=str(s['properties']['fid'])
  if union.intersects(g):transit.append(fid)
  for f,fg in zip(floods,fgs):
   if fg.intersects(g):hotspot[str(f['properties']['fid'])]['transit'].append(fid)
 assert len(transit)==stats['exposedStopCount'];assert len(exposure)==stats['exposedRoadCount']
 for h in hotspot.values():h['road_m']=round(h['road_m'],2)
 write('boundary.geojson',fc([clean(x,['nama_wilayah','luas_km2']) for x in boundary]));write('flood_recurrent.geojson',fc([clean(x,['kelurahan','kecamatan','lokasi','perulangan','durasi','penyebab','kategori','luas_m2']) for x in floods]));write('transit.geojson',fc([clean(x,['nama','jenis','kode_rute','rute','jumlah_rute']) for x in stops]));write('roads.topojson',{'type':'Topology','transform':{'scale':[1e-6,1e-6],'translate':[0,0]},'objects':{'roads':{'type':'GeometryCollection','geometries':objects}},'arcs':arcs});write('network.json',{'weights_cm':[round(e[2]*100) for e in graph['edges']],'blocked_edges':[i for i,e in enumerate(graph['edges']) if e[3]]});write('analysis.json',{'stats':stats,'districts':rows,'exposure':exposure,'exposed_transit':transit,'hotspots':hotspot,'method':{'crs':'EPSG:32748','display_decimals':5,'network_decimals':6,'district_geometry':False,'transit_route_geometry':False}})
 print('PASS exact original stats, district rows, exposure lengths, graph nodes and edges. Blocked:',sum(e[3] for e in graph['edges']))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',type=pathlib.Path,required=True);run(p.parse_args().source)
