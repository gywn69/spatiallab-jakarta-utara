// Query immutable canonical exposure membership against local point attributes.
export function filterTransit(features, exposedIds, {status='all', category='all', keyword=''}={}) {
  const ids=exposedIds instanceof Set?exposedIds:new Set(exposedIds.map(String));
  const text=String(keyword).trim().toLocaleLowerCase('id');
  return features.filter(f=>{
    const exposed=ids.has(String(f.getId()));
    const type=f.get('jenis')||'Tidak tercatat';
    const name=String(f.get('nama')||'').toLocaleLowerCase('id');
    const codes=String(f.get('kode_rute')||'').toLocaleLowerCase('id');
    return (status==='all'||(status==='exposed'?exposed:!exposed)) &&
      (category==='all'||category===type) && (!text||name.includes(text)||codes.includes(text));
  });
}
