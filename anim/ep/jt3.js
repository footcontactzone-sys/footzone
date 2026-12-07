// Yanis attend le C17 depuis 40 minutes (gros plan à l'arrêt)
function frame(t){ CAM = {x: 19.2, y: 1.6, z: 26.6, pit: .02, f: 1400, cy: 1080}; drawScene(t, [{id: 4, x: 19.4, z: 30.2, street: true, mood: t < 2.5 ? 'serious' : 'angry', look: Math.sin(t*1.3) > .6 ? -1 : 0}]); }
