function download(name,text,type){const url=URL.createObjectURL(new Blob([text],{type}));const a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}
export function csv(name,rows){download(name+'.csv','\ufeff'+rows.map(r=>r.map(v=>'"'+String(v??'').replaceAll('"','""')+'"').join(',')).join('\r\n'),'text/csv;charset=utf-8')}
export function geojson(name,features){download(name+'.geojson',new ol.format.GeoJSON().writeFeatures(features,{featureProjection:'EPSG:3857',dataProjection:'EPSG:4326'}),'application/geo+json')}
export function geojsonRaw(name,data){download(name+'.geojson',JSON.stringify(data),'application/geo+json')}
