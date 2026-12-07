// Pourtant y'a un city à côté : travelling de la rue vers le city éclairé plein de joueurs
const T = [[-2.6, 11.5], [-1, 10], [.8, 9.6], [2.4, 10.6], [-3.4, 13.5], [3.2, 13]];
function frame(t){ const k = ease(cl(t/1.6, 0, 1)); CAM = {x: lerp(14, 0, k), y: lerp(1.8, 2.4, k), z: lerp(24, 4.8, k), pit: .07, f: 1250, cy: 1180};
  const A = T.map(([x, z], i) => ({id: 12 + i, x, z, mood: ['laugh', 'talk', 'smile'][i % 3], wave: i == 2 && t > 1.6})); A.push({id: 1, x: 0, z: 14, juggle: true}); drawScene(t, A); }
