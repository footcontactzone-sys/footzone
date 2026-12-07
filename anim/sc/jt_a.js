function frame(t){ CAM = {x: -1.5 + t*.35, y: 2.6, z: 4.2, pit: .08, f: 1200, cy: 1170};
  drawScene(t, [{id: 2, x: -2.2, z: 12, mood: 'talk'}, {id: 7, x: -.8, z: 12.4, mood: 'laugh'}, {id: 9, x: 2, z: 14, mood: 'serious', look: -1}, {id: 11, x: 3.4, z: 13.5, mood: 'surprised'}, {id: 0, x: .6, z: 16, juggle: true}]); }
