function frame(t){ CAM = {x: 19.2, y: 1.7, z: 25, pit: .03, f: 1200, cy: 1150}; drawScene(t, []);
  const ps = ['hip', 'shrug', 'up', 'point'];
  toon(270, 650, 70, who('yanis', {mood: 'triste', arms: {l: 'hip', r: 'shrug'}}), t);
  toon(780, 650, 70, who('lina', {mood: 'rire', arms: {l: 'up', r: 'point'}}), t);
  toon(540, 1150, 60, who('rayan', {mood: 'content', arms: {l: 'down', r: 'phone'}, phone: true}), t); }
