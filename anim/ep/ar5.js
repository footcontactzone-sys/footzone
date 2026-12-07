// Terrain pas éclairé, 1 degré, personne veut aller le chercher : chacun regarde l'autre
function frame(t){ DARK = .55; CAM = {x: .3, y: 2, z: 5.6, pit: .05, f: 1300, cy: 1150};
  drawScene(t, [{id: 5, x: -2, z: 10.6, mood: 'serious', look: 1}, {id: 8, x: 0, z: 10.2, mood: 'angry', shrug: true}, {id: 10, x: 2.1, z: 10.8, mood: 'serious', look: -1}, {id: 14, x: 3.7, z: 12.5, mood: 'surprised', shrug: t > 1}]); DARK = 0; }
