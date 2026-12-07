function frame(t){ CAM = {x: .3, y: 2.1, z: 6, pit: .06, f: 1300, cy: 1170};
  drawScene(t, [{id: 5, x: -1.8, z: 10.5, mood: 'serious', look: 1}, {id: 8, x: .2, z: 10, mood: 'angry'}, {id: 10, x: 2.1, z: 10.8, mood: 'serious', look: -1}, {id: 14, x: 3.6, z: 12.5, mood: 'surprised', wave: t > 2}]); }
