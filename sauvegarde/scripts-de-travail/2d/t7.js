function frame(t){ X.fillStyle = '#4b5a78'; X.fillRect(0, 0, W, H);
  const n = ['yanis','karim','presentateur','ilyes','rayan','sofiane'];
  n.forEach((k, i) => toon(170 + (i%3)*370, 260 + Math.floor(i/3)*900, 52, who(k, {mood: ['colere','neutre','content','surpris','neutre','dents'][i]}), t)); }
