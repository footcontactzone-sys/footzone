// Depuis, plus rien : l'équipe fixe le noir, gros plan visages
function frame(t){ DARK = .7; CAM = {x: 0, y: 1.6, z: 6.6 + t*.15, pit: .02, f: 1450, cy: 1060};
  drawScene(t, [{id: 5, x: -1.1, z: 9.6, mood: 'surprised'}, {id: 8, x: .9, z: 9.9, mood: 'surprised', look: -1}, {id: 10, x: 2.6, z: 11.5, mood: 'angry'}]); DARK = 0; }
