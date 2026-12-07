// « Trois joueurs. Sept joueurs. Douze joueurs. Match complet. » : les joueurs entrent sur le city, les notifs arrivent, le compteur monte
const N = [[.07, 3], [.96, 7], [1.8, 12]], NAMES = ['Rayan a rejoint ton match', 'Ilyes, Mehdi et Karim arrivent', 'Lina et 4 autres ont rejoint'];
const POS = Array.from({length: 12}, (_, i) => [-3.6 + (i % 6)*1.45, 10 + Math.floor(i/6)*2.4 + (i % 2)*.4]);
const CAPS = [[.07, .9, [['TROIS', 1], ['JOUEURS.', 0]]], [.96, 1.75, [['SEPT', 1], ['JOUEURS.', 0]]], [1.8, 2.7, [['DOUZE', 1], ['JOUEURS.', 0]]], [2.76, 9, [['MATCH', 0], ['COMPLET.', 1]]]];
function frame(t){ CAM = {x: 0, y: 2.6, z: 3.6, pit: .09, f: 1150, cy: 1260};
  let n = 0; N.forEach(([a, k]) => { if (t >= a) n = k; });
  const A = POS.map(([x, z], i) => { const k = N.findIndex(([a, c]) => i < c), t0 = N[k][0] - .9 + (i % 4)*.12; const a = arrival(i + 2, x, z, t + 0, t0, 1.1); return a ? Object.assign(a, t > 2.8 ? {wave: i % 3 == 0, mood: 'laugh'} : {}) : null; });
  drawScene(t, A);
  // notifs (verre sombre), une par palier
  N.forEach(([a, k], j) => { const u = cl((t - a)/.25, 0, 1); if (u <= 0) return; const y = 380 + j*118 - (1 - ease(u))*60;
    X.save(); X.globalAlpha = u; X.fillStyle = 'rgba(17,24,39,.88)'; X.beginPath(); X.roundRect(90, y, 900, 100, 26); X.fill();
    pin(150, y + 36, 20, '#22c55e'); X.fillStyle = '#9ca3af'; X.font = '700 26px Inter'; X.textAlign = 'left'; X.fillText('FootZone · maintenant', 195, y + 38);
    X.fillStyle = '#fff'; X.font = '800 32px Inter'; X.fillText(NAMES[j] + ' · ' + k + '/12', 195, y + 78); X.restore(); });
  // compteur
  const r = 92, cx = 540, cy = 860; X.lineWidth = 18; X.strokeStyle = 'rgba(255,255,255,.18)'; X.beginPath(); X.arc(cx, cy, r, 0, 7); X.stroke();
  X.strokeStyle = n >= 12 ? '#facc15' : '#22c55e'; X.beginPath(); X.arc(cx, cy, r, -Math.PI/2, -Math.PI/2 + 2*Math.PI*n/12); X.stroke();
  X.fillStyle = 'rgba(5,10,25,.55)'; X.beginPath(); X.arc(cx, cy, r - 12, 0, 7); X.fill(); txt(n + '/12', cx, cy, 62, '#fff');
  if (t > 2.76) txt('✅ Match complet · rendez-vous 15h', 540, 1000, 40, '#facc15', 900, cl((t - 2.76)/.3, 0, 1));
  // sous-titre façon CapCut (même place que le reste du film)
  const c = CAPS.find(([a, b]) => t >= a && t < b); if (c){ const q = cl((t - c[0])/.12, 0, 1); X.save(); X.translate(540, 300); X.scale(1.15 - .15*q, 1.15 - .15*q);
    X.font = '900 104px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.lineJoin = 'round'; const sp = 26, ws = c[2], tot = ws.reduce((s, w) => s + X.measureText(w[0]).width, 0) + sp*(ws.length - 1); let x = -tot/2;
    ws.forEach(w => { X.lineWidth = 16; X.strokeStyle = '#000'; X.strokeText(w[0], x, 0); X.fillStyle = w[1] ? '#facc15' : '#fff'; X.fillText(w[0], x, 0); x += X.measureText(w[0]).width + sp; }); X.restore(); } }
