export async function load(name){const r=await fetch(new URL('../data/'+name,import.meta.url));if(!r.ok)throw Error(`${name}: HTTP ${r.status}`);return r.json()}
export const round5=p=>p.map(v=>Math.round(v*1e5)/1e5);
export function decode(topology){
 const arcs=topology.arcs.map(a=>{let x=0,y=0;return a.map(d=>{x+=d[0];y+=d[1];return [x/1e6,y/1e6]})});
 const objects=topology.objects.roads.geometries;
 // Only remove collinear intermediate display vertices not shared by other segments.
 // Endpoints and common junction coordinates remain; analytical arcs stay untouched.
 const counts=new Map();const key=p=>p.map(v=>Math.round(v*1e6)).join(',');
 for(const arc of arcs)for(const p of arc)counts.set(key(p),(counts.get(key(p))||0)+1);
 function display(arc){const rounded=arc.map(round5);if(arc.length<3)return rounded;return rounded.filter((p,i)=>{if(!i||i===arc.length-1||counts.get(key(arc[i]))>1)return true;const a=rounded[i-1].map(v=>Math.round(v*1e5)),b=p.map(v=>Math.round(v*1e5)),c=rounded[i+1].map(v=>Math.round(v*1e5));const u=[b[0]-a[0],b[1]-a[1]],v=[c[0]-b[0],c[1]-b[1]];return u[0]*v[1]-u[1]*v[0]!==0||u[0]*v[0]+u[1]*v[1]<0})}

 const roads={type:'FeatureCollection',features:objects.map(o=>({type:'Feature',id:o.id,properties:o.properties,geometry:{type:'MultiLineString',coordinates:o.arcs.map(([i])=>display(arcs[i]))}}))};
 return {arcs,roads};
}
export function exposures(data,arcs,roads,transit){
 const byId=new Map(roads.features.map(f=>[f.id,f]));const ids=new Set(data.exposed_transit);
 const points=transit.features.filter(f=>ids.has(f.id)).map(f=>({...f,properties:{...f.properties,sourceId:f.id,tipe:'Transportasi terpapar'}}));
 const lines=Object.entries(data.exposure).filter(([,e])=>e.spans.length).map(([id,e])=>({type:'Feature',id:'r'+id,properties:{...byId.get(id).properties,sourceId:id,tipe:'Jalan terpapar',panjang_terpapar_m:e.m},geometry:{type:'MultiLineString',coordinates:e.spans.map(([i,j,a,b])=>{const p=arcs[i][j],q=arcs[i][j+1];return [a,b].map(t=>round5([p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t]))})}}));
 return {type:'FeatureCollection',features:[...lines,...points]};
}
