/* Lazy loading and topology decoding happen off the main thread.
   The original network worker and its algorithms are unchanged. */
importScripts('./network.worker.js');
const runOriginal=self.onmessage;
self.onmessage=async e=>{
 if(e.data.type!=='init-remote')return runOriginal(e);
 const id=e.data.id;
 try{
  const load=async name=>{const r=await fetch(new URL('../data/'+name,self.location.href));if(!r.ok)throw Error(name+': HTTP '+r.status);return r.json()};
  const [t,net]=await Promise.all([load('roads.topojson'),load('network.json')]);
  const arcs=t.arcs.map(line=>{let x=0,y=0;return line.map(([dx,dy])=>{x+=dx;y+=dy;return [x/1e6,y/1e6]})});
  await runOriginal({data:{id,type:'init',arcs,net}});
 }catch(err){postMessage({id,error:err.message})}
};
