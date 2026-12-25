// chrono : l'aiguille fait le tour et le temps s'écoule de 0 à 10 s, calé sur « dix secondes »
function chrono(cx, cy, r, p, u, a){ if (a <= 0) return; const sec = p*10, fin = p >= 1, pulse = fin ? 1 + .06*Math.sin((u - 2.7)*14)*Math.exp(-(u - 2.7)*3) : 1;
  X.save(); X.globalAlpha = a; X.translate(cx, cy); X.scale(pulse, pulse);
  rr(-22, -r - 46, 44, 34, 8, '#cbd5e1'); rr(-40, -r - 58, 80, 18, 9, '#94a3b8'); X.save(); X.rotate(.75); rr(-14, -r - 30, 28, 24, 6, '#94a3b8'); X.restore();
  X.fillStyle = '#0b1220'; X.beginPath(); X.arc(0, 0, r + 14, 0, 7); X.fill(); X.strokeStyle = '#e2e8f0'; X.lineWidth = 10; X.stroke();
  X.lineCap = 'round'; X.strokeStyle = 'rgba(34,197,94,.18)'; X.lineWidth = 22; X.beginPath(); X.arc(0, 0, r - 18, 0, 7); X.stroke();
  X.strokeStyle = fin ? '#facc15' : '#22c55e'; X.beginPath(); X.arc(0, 0, r - 18, -Math.PI/2, -Math.PI/2 + p*Math.PI*2); X.stroke();
  for (let i = 0; i < 10; i++){ const an = -Math.PI/2 + i*Math.PI/5; X.strokeStyle = i < sec ? '#ffffff' : '#475569'; X.lineWidth = 6; X.beginPath(); X.moveTo(Math.cos(an)*(r - 48), Math.sin(an)*(r - 48)); X.lineTo(Math.cos(an)*(r - 36), Math.sin(an)*(r - 36)); X.stroke(); }
  X.fillStyle = fin ? '#facc15' : '#ffffff'; X.font = `400 ${fin ? 64 : 66}px Anton`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(Math.floor(sec) + ' s', 0, 6);
  const an = -Math.PI/2 + p*Math.PI*2; X.strokeStyle = '#ef4444'; X.lineWidth = 7; X.beginPath(); X.moveTo(Math.cos(an)*(r - 62), Math.sin(an)*(r - 62)); X.lineTo(Math.cos(an)*(r - 4), Math.sin(an)*(r - 4)); X.stroke();
  X.fillStyle = '#ef4444'; X.beginPath(); X.arc(Math.cos(an)*(r - 4), Math.sin(an)*(r - 4), 9, 0, 7); X.fill(); X.restore();
  if (fin){ const b = ease(cl((u - 2.7)/.25, 0, 1)); X.save(); X.globalAlpha = a*b; rr(cx + r + 24, cy - 35, 200, 70, 35, '#16a34a'); X.fillStyle = '#fff'; X.font = '900 34px Inter, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('DEDANS ✅', cx + r + 124, cy + 1); X.restore(); } }
// « JT du city – édition spéciale : le concours » — annonce du 26/12
const ME = who('presentateur', {});
// maillot réaliste vu de dos (flocage nom + numéro), sans aucun logo : couleurs, rayures, col, coutures, plis
function maillot(x, y, s, c1, c2, num, rot = 0, a = 1, style = 'uni', nom = 'TON NOM'){ if (a <= 0 || s <= 0) return; X.save(); X.globalAlpha = a; X.translate(x, y); X.rotate(rot); X.scale(s, s);
  const forme = () => { X.beginPath(); X.moveTo(-58, -100); X.quadraticCurveTo(0, -88, 58, -100); X.lineTo(108, -70); X.lineTo(122, -22); X.lineTo(80, -6); X.lineTo(70, -30);
    X.quadraticCurveTo(66, 40, 70, 112); X.quadraticCurveTo(0, 122, -70, 112); X.quadraticCurveTo(-66, 40, -70, -30); X.lineTo(-80, -6); X.lineTo(-122, -22); X.lineTo(-108, -70); X.closePath(); };
  X.save(); X.shadowColor = 'rgba(0,0,0,.45)'; X.shadowBlur = 30; X.shadowOffsetY = 14; forme(); X.fillStyle = c1; X.fill(); X.restore();
  X.save(); forme(); X.clip();
  if (style === 'rayures'){ X.fillStyle = c2; for (let i = -120; i < 130; i += 44) X.fillRect(i, -110, 22, 240); }
  if (style === 'bande'){ X.fillStyle = c2; X.beginPath(); X.moveTo(-130, -40); X.lineTo(-90, -110); X.lineTo(-50, -110); X.lineTo(130, 90); X.lineTo(130, 130); X.lineTo(100, 130); X.closePath(); X.fill(); }
  // volume : ombre sur les côtés, lumière au centre
  const g = X.createLinearGradient(-122, 0, 122, 0); g.addColorStop(0, 'rgba(0,0,0,.35)'); g.addColorStop(.3, 'rgba(255,255,255,.08)'); g.addColorStop(.55, 'rgba(255,255,255,.14)'); g.addColorStop(1, 'rgba(0,0,0,.38)'); X.fillStyle = g; X.fillRect(-130, -110, 260, 240);
  // plis du tissu
  X.strokeStyle = 'rgba(0,0,0,.16)'; X.lineWidth = 3; [[-40, -60, -48, 100], [30, -50, 42, 105], [-5, 20, 8, 110]].forEach(([x0, y0, x1, y1]) => { X.beginPath(); X.moveTo(x0, y0); X.quadraticCurveTo((x0 + x1)/2 + 10, (y0 + y1)/2, x1, y1); X.stroke(); });
  // maille (texture fine)
  X.fillStyle = 'rgba(255,255,255,.05)'; for (let yy = -100; yy < 120; yy += 6) X.fillRect(-130, yy, 260, 2);
  // poignets + col
  X.fillStyle = c2; X.save(); X.translate(101, -14); X.rotate(-.35); X.fillRect(-24, -7, 48, 12); X.restore(); X.save(); X.translate(-101, -14); X.rotate(.35); X.fillRect(-24, -7, 48, 12); X.restore();
  X.restore();
  X.strokeStyle = c2; X.lineWidth = 9; X.beginPath(); X.moveTo(-58, -100); X.quadraticCurveTo(0, -86, 58, -100); X.stroke();
  // coutures des épaules et des manches
  X.setLineDash([5, 5]); X.strokeStyle = 'rgba(255,255,255,.35)'; X.lineWidth = 2; X.beginPath(); X.moveTo(-70, -30); X.lineTo(-86, -88); X.moveTo(70, -30); X.lineTo(86, -88); X.stroke(); X.setLineDash([]);
  // flocage : nom en arc + gros numéro
  const fc = c1 === '#f8fafc' ? '#0f172a' : '#facc15'; X.fillStyle = fc; X.strokeStyle = c1 === '#f8fafc' ? 'rgba(255,255,255,.9)' : 'rgba(0,0,0,.45)'; X.lineWidth = 6; X.textAlign = 'center'; X.textBaseline = 'middle';
  X.font = '400 24px Anton'; const L = nom.split(''); L.forEach((ch, i) => { const k = i - (L.length - 1)/2; X.save(); X.translate(k*15, -52 + Math.abs(k)*k*.0 + k*k*.9); X.rotate(k*.05); X.strokeText(ch, 0, 0); X.fillText(ch, 0, 0); X.restore(); });
  X.font = '400 100px Anton'; X.strokeText(num, 0, 30); X.fillText(num, 0, 30);
  X.restore(); }
// décor « promo » : rouge → orange vif, rayons qui tournent, confettis, stickers GRATUIT / 0 €
function studio(t){ const g = X.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#ef4444'); g.addColorStop(.55, '#f97316'); g.addColorStop(1, '#c2410c'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  X.save(); X.translate(540, 900); X.rotate(t*.15); X.fillStyle = 'rgba(255,255,255,.10)'; for (let i = 0; i < 16; i++){ X.rotate(Math.PI/8); X.beginPath(); X.moveTo(0, 0); X.lineTo(-90, -1600); X.lineTo(90, -1600); X.closePath(); X.fill(); } X.restore();
  for (let i = 0; i < 40; i++){ const r = rnd(500 + i), x = r()*W, y = ((r()*H) + t*(90 + r()*80)) % H; X.save(); X.translate(x, y); X.rotate(t*3 + i); X.fillStyle = ['#fde047', '#ffffff', '#22c55e', '#fef08a'][i % 4]; X.fillRect(-7, -4, 14, 8); X.restore(); }
  X.fillStyle = 'rgba(124,45,18,.55)'; X.fillRect(0, 1420, W, 500); }
function pill(s, x, y, size, bg, fg, a = 1, font = 'Anton', w8 = 400, pad = 46){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.font = `${w8} ${size}px ${font}, "Noto Color Emoji"`; const w = X.measureText(s).width + pad*2, h = size*1.55;
  X.fillStyle = bg; X.beginPath(); X.roundRect(x - w/2, y - h/2, w, h, h/2); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, x, y + size*.05); X.restore(); }
function sticker(x, y, r, txt, sub, t, a = 1){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.translate(x, y); X.rotate(-.12 + Math.sin(t*3)*.04); X.scale(1 + .04*Math.sin(t*6), 1 + .04*Math.sin(t*6));
  X.fillStyle = '#fde047'; X.beginPath(); for (let i = 0; i < 32; i++){ const an = i*Math.PI/16, rr2 = i % 2 ? r*.86 : r; X.lineTo(Math.cos(an)*rr2, Math.sin(an)*rr2); } X.closePath(); X.fill();
  X.fillStyle = '#b91c1c'; X.font = `400 ${r*.48}px Anton`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(txt, 0, sub ? -r*.12 : 0); if (sub){ X.font = `400 ${r*.22}px Anton`; X.fillText(sub, 0, r*.34); } X.restore(); }
function bureau(){ rr(110, 1230, 860, 220, 24, '#7c2d12'); rr(110, 1230, 860, 40, 24, '#9a3412'); X.drawImage(IMGS.pin, 500, 1300, 80, 86); }
function bandeau(t, txt){ rr(0, 1500, W, 90, 0, '#fde047'); rr(0, 1500, 240, 90, 0, '#b91c1c'); X.fillStyle = '#fff'; X.font = '400 46px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🎁 GRATUIT', 120, 1547);
  X.save(); X.beginPath(); X.rect(220, 1500, W - 220, 90); X.clip(); X.textAlign = 'left'; X.fillStyle = '#7f1d1d'; X.font = '900 38px Inter, "Noto Color Emoji"'; const w = X.measureText(txt).width + 120; const off = (t*220) % w; for (let k = 0; k < 3; k++) X.fillText(txt, 260 - off + k*w, 1548); X.restore(); }
const TICK = '100 % GRATUIT · 1 MAILLOT DÈS 10 JOUEURS, 2 DÈS 20 · SANS ACHAT · DU 26/12 AU 04/01 · ';
// jauge des paliers : 10 joueurs → 1 maillot, 20 joueurs → 2 maillots
function jaugePaliers(cx, y, w, p, a = 1, t = 0){ if (a <= 0) return; X.save(); X.globalAlpha = a; const x0 = cx - w/2, h = 46;
  rr(x0 - 16, y - 120, w + 32, 272, 30, 'rgba(31,16,19,.92)');
  X.fillStyle = '#fff'; X.font = '400 46px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🎯 MAILLOTS DÉBLOQUÉS SELON LES JOUEURS', cx, y - 78);
  rr(x0, y - h/2, w, h, h/2, 'rgba(255,255,255,.18)'); const f = Math.max(h, w*cl(p, 0, 1)); const g = X.createLinearGradient(x0, 0, x0 + w, 0); g.addColorStop(0, '#fde047'); g.addColorStop(1, '#ef4444'); rr(x0, y - h/2, f, h, h/2, g);
  [[.5, '10 JOUEURS', '1 👕'], [1, '20 JOUEURS', '2 👕']].forEach(([k, a1, a2]) => { const x = x0 + w*k - (k === 1 ? 28 : 0), on = p >= k - .001;
    X.fillStyle = on ? '#16a34a' : '#475569'; X.beginPath(); X.arc(x, y, 34, 0, 7); X.fill(); X.strokeStyle = '#fff'; X.lineWidth = 5; X.stroke();
    X.fillStyle = '#fff'; X.font = '400 30px Anton, "Noto Color Emoji"'; X.fillText(on ? '✓' : '🔒', x, y + 2);
    X.font = '400 34px Anton'; X.fillStyle = on ? '#fde047' : '#e5e7eb'; X.fillText(a1, x - (k === 1 ? 60 : 0), y + 66); X.font = '400 40px Anton, "Noto Color Emoji"'; X.fillStyle = '#fff'; X.fillText(a2, x - (k === 1 ? 60 : 0), y + 104 - 30 + 30); });
  X.restore(); }
const SCENES = {
  jt: (u, t) => { studio(t); toon(540, 1330 - 8.75*78, 78, Object.assign({}, ME, {mood: u > 1.6 ? 'rire' : 'surpris', look: 0, arms: {l: 'down', r: 'point'}}), t); bureau();
    const k = ease(cl((u - .5)/.25, 0, 1)); if (k > 0){ X.save(); X.globalAlpha = k; X.translate(250, 760); X.rotate(-.1); rr(-130, -70, 260, 140, 20, '#ffffff'); X.fillStyle = '#111'; X.font = '400 92px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('50 €', 0, 6);
      X.strokeStyle = '#dc2626'; X.lineWidth = 12; X.beginPath(); X.moveTo(-110, 40); X.lineTo(110, -30); X.stroke(); X.restore(); }
    sticker(830, 760, 150, '0 €', 'GRATUIT', t, ease(cl((u - 1.75)/.2, 0, 1))); bandeau(t, TICK); },
  maillots: (u, t) => { studio(t);
    const k1 = ease(cl(u/.35, 0, 1)), k2 = ease(cl((u - .2)/.35, 0, 1));
    maillot(300, 1000, 1.55*k1, '#b91c1c', '#1e3a8a', '10', -.1 + Math.sin(t*2)*.04, k1, 'rayures'); maillot(780, 1000, 1.55*k2, '#f8fafc', '#dc2626', '7', .1 - Math.sin(t*2)*.04, k2, 'bande');
    if (u > .7){ const k = ease(cl((u - .7)/.25, 0, 1)); pill('LE MAILLOT DE TON CLUB PRÉFÉRÉ', 540, 640, 52, '#fde047', '#7f1d1d', k); pill('PSG · OM · OL · REAL · BARÇA…', 540, 750, 36, '#ffffff', '#b91c1c', k, 'Inter', 900, 36); pill('🎯 1 maillot dès 10 joueurs · 2 dès 20', 540, 1420, 34, '#1f1013', '#ffffff', k, 'Inter', 900, 34); }
    sticker(900, 1260, 110, 'GRATUIT', null, t, ease(cl((u - 1)/.2, 0, 1)));
    bandeau(t, TICK); },
  appli: (u, t) => { studio(t); holdHand(SK.mat, '#166534'); phoneKey(); },
  dates: (u, t) => { studio(t);
    [['26', 'DÉC', 300, 0], ['04', 'JANV', 780, .15]].forEach(([d, m, x, dl]) => { const k = ease(cl((u - dl)/.3, 0, 1)); X.save(); X.globalAlpha = k; X.translate(x, 620); X.scale(.6 + .4*k, .6 + .4*k);
      rr(-160, -170, 320, 340, 26, '#f8fafc'); rr(-160, -170, 320, 90, 26, '#dc2626'); X.fillStyle = '#fff'; X.font = '400 56px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(m, 0, -124); X.fillStyle = '#111'; X.font = '400 170px Anton'; X.fillText(d, 0, 50); X.restore(); });
    X.fillStyle = '#fde047'; X.font = '400 120px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('→', 540, 620); jaugePaliers(540, 965, 860, ease(cl((u - .25)/.9, 0, 1)), ease(cl(u/.2, 0, 1)), t); bandeau(t, TICK); },
  pote: (u, t) => { CAM = {x: 0, y: 3, z: 2.5, pit: .11, f: 1150, cy: 1150}; drawScene(t, []);
    toon(540, 1760 - 8.75*84, 84, who('yanis', {topType: 'sweat', top: '#ea580c', pants: '#1f2937', mood: u > 2.9 ? 'surpris' : 'rire', look: 0, arms: u > 2.9 ? {l: 'shrug', r: 'shrug'} : {l: 'hip', r: 'up'}}), t);
    pill('« CHAUD DEPUIS 2019 » 🔥', 540, 610, 54, '#ea580c', '#ffffff', ease(cl((u - .3)/.25, 0, 1)));
    if (u > 2.9){ const s = ease(cl((u - 2.9)/.2, 0, 1)); X.save(); X.translate(540, 820); X.rotate(-.15); X.scale(2 - s, 2 - s); X.globalAlpha = s; X.font = '400 84px Anton'; const tw = X.measureText('PROUVE-LE').width + 70; X.strokeStyle = '#dc2626'; X.lineWidth = 12; X.strokeRect(-tw/2, -62, tw, 124); X.fillStyle = '#dc2626'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('PROUVE-LE', 0, 6); X.restore(); } },
  lien: (u, t) => { studio(t); X.fillStyle = 'rgba(15,23,42,.72)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/2.75, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : 2 maillots sur cintres + dates + mentions légales du concours
const DATA_END = { card: (t) => { studio(t + 40); X.fillStyle = `rgba(60,10,5,${.35*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  X.strokeStyle = '#94a3b8'; X.lineWidth = 8; X.beginPath(); X.moveTo(140, 300); X.lineTo(940, 300); X.stroke();
  [[330, '#b91c1c', '#1e3a8a', '1', 0, 'rayures'], [750, '#f8fafc', '#dc2626', '2', .15, 'bande']].forEach(([x, c1, c2, n, dl, st]) => { const k = ease(cl((t - dl)/.35, 0, 1)); const sw = Math.sin(t*2.5 + x)*.05*k;
    X.save(); X.translate(x, 300); X.rotate(sw); X.strokeStyle = '#cbd5e1'; X.lineWidth = 6; X.beginPath(); X.moveTo(0, 0); X.lineTo(0, 40); X.stroke(); X.restore(); maillot(x + sw*200, 470, 1.3*k, c1, c2, n, sw, k, st, 'GAGNANT'); });
  aText('JUSQU\'À 2 MAILLOTS À GAGNER', 540, 740, 78, '#facc15', cl((t - .5)/.3, 0, 1));  aText('DU 26/12 AU 04/01', 540, 840, 70, '#ffffff', cl((t - .6)/.3, 0, 1));
  aText('TAGUE TON POTE « CHAUD » 🔥👇', 540, 935, 58, '#ffffff', cl((t - .8)/.3, 0, 1));
  const q = ease(cl((t - 1)/.45, 0, 1)); X.save(); X.globalAlpha = q; X.drawImage(IMGS.pin, 540 - 55*q, 1160 - 120*q, 110*q, 120*q); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.1)/.35, 0, 1); const lw = 540, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1175, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 42px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 36, w, 72, 36); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1340, '#16a34a', '#fff', cl((t - 1.3)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1435, '#facc15', '#111', cl((t - 1.4)/.3, 0, 1));
  X.save(); X.globalAlpha = cl((t - 1.5)/.3, 0, 1); X.fillStyle = '#cbd5e1'; X.font = '600 26px Inter'; X.textAlign = 'center'; X.fillText('Gratuit, sans achat · règlement dans l\'appli', 540, 1530); X.fillText('Non organisé ni parrainé par Instagram, Facebook ou TikTok', 540, 1570); X.restore();
  badgeAt('👕 PARTICIPER ? APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
