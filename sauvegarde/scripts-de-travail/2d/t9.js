function frame(t){ X.fillStyle = '#4b5a78'; X.fillRect(0, 0, W, H);
  toon(200, 200, 70, who('karim', {mood: 'neutre'}), t); toon(540, 200, 70, who('presentateur', {mood: 'content', arms: {l: 'down', r: 'up'}}), t); toon(880, 200, 70, who('rayan', {mood: 'neutre', arms: {l: 'hip', r: 'shrug'}}), t);
  toon(280, 1150, 70, who('yanis', {mood: 'neutre', arms: {l: 'down', r: 'phone'}}), t); toon(780, 1150, 70, who('ilyes', {mood: 'neutre', arms: {l: 'point', r: 'hip'}}), t); }
