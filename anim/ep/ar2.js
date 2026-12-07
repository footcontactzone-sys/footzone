// Disparu dans le noir mardi 17h30 : le city s'éteint
function frame(t){ DARK = cl((t - .8)/1.2, 0, 1); CAM = {x: 0, y: 3.4, z: 2.5, pit: .12, f: 1150, cy: 1220};
  drawScene(t, [{id: 5, x: -1.6, z: 12, mood: DARK > .5 ? 'surprised' : 'smile'}, {id: 8, x: 1.4, z: 13, mood: DARK > .5 ? 'surprised' : 'talk'}, {id: 10, x: 3, z: 16}]); DARK = 0; }
