// Scène test : 6 joueurs entrent par le portail en marchant, un 7e jongle au centre
const T = [[-2.9, 11.8], [-1.3, 10], [.5, 9.4], [2.1, 10.3], [3.1, 12.4], [-3.9, 14.2]];
function frame(t){ CAM = {x: 0, y: 2.3, z: 5, pit: .07, f: 1250, cy: 1180};
  const A = T.map(([x, z], i) => arrival(i + 3, x, z, t, .3 + i*.55));
  A.push({id: 0, x: 0, z: 15, juggle: true});
  drawScene(t, A); }
