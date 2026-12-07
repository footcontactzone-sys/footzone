// Lyon, bus en grève, 2°, nuit à 17h : la rue, l'arrêt du C17 vide, travelling
function frame(t){ CAM = {x: 12 + t*1.1, y: 1.9, z: 24, pit: .04, f: 1250, cy: 1150}; drawScene(t, [{id: 9, x: 16.5, z: 30.3, mode: 'walk', look: 1, phase: t*1.5, x2: 0}].map(a => Object.assign(a, {x: 15 + t*.9})), null); }
