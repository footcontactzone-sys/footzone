const T = [[-2.6, 11.5], [-1, 10], [.8, 9.6], [2.4, 10.6]];
function frame(t){ CAM = {x: 0, y: 2.3, z: 5, pit: .07, f: 1250, cy: 1180};
  const A = T.map(([x, z], i) => arrival(i + 12, x, z, t + 1.2, .2 + i*.5)); A.push({id: 1, x: 3.2, z: 14.5, juggle: true}); drawScene(t, A); }
