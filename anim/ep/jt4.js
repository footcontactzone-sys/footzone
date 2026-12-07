// Il a raté le match, le bus d'avant, sa jeunesse : gros plan Yanis désespéré
function frame(t){ CAM = {x: 19.4, y: 1.7, z: 27.9 - t*.12, pit: .03, f: 1500, cy: 1030}; drawScene(t, [{id: 4, x: 19.4, z: 30.2, street: true, mood: t < 1.2 ? 'surprised' : 'angry', shrug: t > 1.2}]); }
