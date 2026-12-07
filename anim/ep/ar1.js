// Avis de recherche : le ballon seul sous le projecteur, la caméra s'approche
function frame(t){ CAM = {x: 0, y: .9 - t*.06, z: 4 + t*.9, pit: .04, f: 1500, cy: 1150}; drawScene(t, [], () => ball(0, 0, 9, 0)); }
