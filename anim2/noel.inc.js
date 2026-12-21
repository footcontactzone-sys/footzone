// décor de fête : salle à manger, sapin, guirlande, table dressée (utilisé seulement le 24 et le 25)
function salleNoel(t){ const g = X.createLinearGradient(0, 0, 0, 1400); g.addColorStop(0, '#3b1d2e'); g.addColorStop(1, '#5b2b33'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // fenêtre de nuit avec neige
  rr(640, 500, 340, 360, 12, '#0f172a'); X.fillStyle = '#e2e8f0'; for (let i = 0; i < 26; i++){ const x = 650 + (i*53) % 320, y = 510 + (i*97 + t*60) % 340; X.beginPath(); X.arc(x, y, 3 + i % 3, 0, 7); X.fill(); }
  X.strokeStyle = '#e5e7eb'; X.lineWidth = 12; X.strokeRect(640, 500, 340, 360);
  // sapin
  X.fillStyle = '#166534'; for (let i = 0; i < 4; i++){ const w = 140 + i*60, y = 560 + i*110; X.beginPath(); X.moveTo(200, y - 90); X.lineTo(200 - w/2, y + 60); X.lineTo(200 + w/2, y + 60); X.closePath(); X.fill(); }
  rr(180, 1000, 40, 60, 4, '#78350f'); X.font = '60px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('⭐', 200, 470);
  for (let i = 0; i < 12; i++){ X.fillStyle = ['#ef4444', '#facc15', '#60a5fa', '#f472b6'][i % 4]; X.globalAlpha = .6 + .4*Math.sin(t*5 + i); X.beginPath(); X.arc(130 + (i*47) % 150, 600 + Math.floor(i/3)*110, 9, 0, 7); X.fill(); } X.globalAlpha = 1;
  // guirlande au plafond
  for (let i = 0; i < 14; i++){ const x = 40 + i*75, y = 200 + 22*Math.sin(i*.9); X.fillStyle = ['#f87171', '#facc15', '#4ade80', '#60a5fa'][i % 4]; X.globalAlpha = .55 + .45*Math.sin(t*5 + i); X.beginPath(); X.arc(x, y, 10, 0, 7); X.fill(); } X.globalAlpha = 1;
  X.fillStyle = '#2a1a14'; X.fillRect(0, 1380, W, 540); }
function table(y, plats){ // nappe + plats posés
  rr(40, y, 1000, 60, 14, '#f8fafc'); rr(40, y + 50, 1000, 330, 0, '#dc2626'); X.fillStyle = 'rgba(255,255,255,.15)'; for (let x = 60; x < 1040; x += 80) X.fillRect(x, y + 50, 30, 330);
  X.font = '84px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'alphabetic'; plats.forEach(([e, x]) => X.fillText(e, x, y + 30));
  X.fillStyle = '#fde68a'; [[220, 'c'], [860, 'c']].forEach(([x]) => { rr(x - 8, y - 90, 16, 90, 4, '#fef3c7'); X.globalAlpha = .8; X.beginPath(); X.ellipse(x, y - 102, 10, 18, 0, 0, 7); X.fill(); X.globalAlpha = 1; }); }
function bulle(x, y, s, a, col = '#ffffff'){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.font = '800 40px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 60; rr(x - w/2, y - 50, w, 100, 30, col); X.fillStyle = col; X.beginPath(); X.moveTo(x - 20, y + 48); X.lineTo(x + 20, y + 48); X.lineTo(x, y + 80); X.fill();
  X.fillStyle = '#111'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, x, y + 2); X.restore(); }
function compteur(x, y, s, a, c = '#ef4444'){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.translate(x, y); X.rotate(.12); X.scale(.7 + .3*a, .7 + .3*a); rr(-110, -48, 220, 96, 20, c); X.fillStyle = '#fff'; X.font = '400 62px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 0, 4); X.restore(); }
function lienScene(u, t, dur){ salleNoel(t); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
  const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
  chrono(540, 1045, 110, cl(u/dur, 0, 1), u, k); }
const ME = who('presentateur', {});
const TONTON = who('sofiane', {beard: 'barbe', topType: 'sweat', top: '#7c2d12', pants: '#1f2937'});
const MAMIE = who('lina', {hc: '#d1d5db', top: '#7c3aed', topType: 'sweat', pants: '#334155'});
