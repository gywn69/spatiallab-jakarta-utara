// Clip a point/multipoint feature collection to a drawn polygon in map CRS.
// For multipoints retain only matching coordinates, not the whole original geometry.
export function clipPoints(features, mask) {
  const result=[];
  for (const feature of features) {
    const g=feature.getGeometry();
    if (!g) continue;
    const type=g.getType();
    if(type!=='Point' && type!=='MultiPoint') continue;
    const coords=type==='Point'?[g.getCoordinates()]:g.getCoordinates();
    const kept=coords.filter(c=>mask.intersectsCoordinate(c));
    if(!kept.length) continue;
    const f=feature.clone();
    f.setId(feature.getId());
    f.setGeometry(type==='Point'?new ol.geom.Point(kept[0]):new ol.geom.MultiPoint(kept));
    f.setProperties({kind:'clip',jumlah_titik_clip:kept.length});
    result.push(f);
  }
  return result;
}
