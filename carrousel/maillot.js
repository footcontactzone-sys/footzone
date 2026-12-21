let X;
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
