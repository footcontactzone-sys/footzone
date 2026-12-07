function frame(t){ CAM = {x: .4, y: 1.1 - t*.05, z: 3.2 + t*.4, pit: .03, f: 1500, cy: 1150};
  drawScene(t, [{id: 4, x: -4, z: 17, mood: 'serious'}, {id: 6, x: 4.5, z: 19, mood: 'talk'}], t2 => ball(.2, 0, 8.2, 0)); }
