// C'était le JT du city : présentateur qui conclut, sourire
function frame(t){ CAM = {x: 0, y: 1.55, z: 7.2 + t*.08, pit: .02, f: 1500, cy: 1050};
  drawScene(t, [{id: 7, x: 0, z: 9.3, mood: t < 1.2 ? 'talk' : 'smile'}], () => { const g = X.createLinearGradient(0, 1380, 0, 1920); g.addColorStop(0, '#1e1b4b'); g.addColorStop(1, '#0b0a24'); X.fillStyle = g; X.beginPath(); X.roundRect(-40, 1380, 1160, 600, 40); X.fill(); X.fillStyle = '#facc15'; X.fillRect(0, 1380, 1080, 10); }); }
