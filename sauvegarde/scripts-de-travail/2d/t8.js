function frame(t){ X.fillStyle = '#4b5a78'; X.fillRect(0, 0, W, H);
  toon(200, 300, 46, who('yanis', {mood: 'neutre', arms: {l: 'down', r: 'phone'}}), t);
  toon(540, 300, 46, who('karim', {mood: 'colere'}), t);
  toon(880, 300, 46, who('rayan', {mood: 'content', look: 1}), t);
  toon(540, 1150, 120, who('yanis', {mood: 'neutre', noLegs: true, arms: {l: 'down', r: 'phone'}}), t); }
