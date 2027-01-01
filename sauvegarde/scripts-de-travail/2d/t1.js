function frame(t){ CAM = {x: -6, y: 2.2, z: 16, pit: .06, f: 1100, cy: 1150}; drawScene(t, [{id: 3, x: 3, z: 22, mood: 'talk'}]);
  toon(760, 820, 62, who('ilyes', {mood: 'surpris', noLegs: false}), t);
  toon(420, 560, 125, who('karim', {mood: 'colere', talk: true, arms: {l: 'hip', r: 'hip'}}), t); }
