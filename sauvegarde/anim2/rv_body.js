// « Réveillon : t'échapper de la table » — 24/12 (sans wallah ni zarma)
const SCENES = {
  hook: (u, t) => { salleNoel(t); toon(760, 1500 - 8.75*80, 80, Object.assign({}, TONTON, {mood: 'rire', look: -1, arms: {l: 'point', r: 'hip'}}), t); toon(320, 1500 - 8.75*80, 80, Object.assign({}, ME, {mood: u > 2.4 ? 'colere' : 'neutre', look: 1}), t);
    table(1140, [['🍗', 540], ['🥖', 380], ['🥗', 700]]); bulle(760, 560, 'Et la copine alors ? 😏', ease(cl((u - 1)/.2, 0, 1))); compteur(900, 820, 'x10', ease(cl((u - 2.2)/.2, 0, 1))); },
  mamie: (u, t) => { salleNoel(t); toon(320, 1500 - 8.75*80, 80, Object.assign({}, ME, {mood: 'triste', look: 1, arms: {l: 'down', r: 'shrug'}}), t); toon(760, 1500 - 8.75*80, 80, Object.assign({}, MAMIE, {mood: 'content', look: -1, arms: {l: 'up', r: 'down'}}), t);
    table(1140, [['🥘', 540], ['🥘', 400], ['🥘', 680]]); bulle(760, 560, 'Encore un peu de gratin ? 🥘', ease(cl(u/.2, 0, 1))); compteur(330, 760, 'NON x3', ease(cl((u - 2)/.2, 0, 1))); },
  envie: (u, t) => { salleNoel(t); const k = ease(cl((u - 1.3)/.25, 0, 1)); X.save(); X.globalAlpha = .4 + .6*k; rr(700, 900, 260, 480, 10, '#78350f'); X.fillStyle = '#facc15'; X.beginPath(); X.arc(920, 1150, 12, 0, 7); X.fill();
      X.shadowColor = '#22c55e'; X.shadowBlur = 40*k; rr(700, 820, 260, 70, 12, '#16a34a'); X.fillStyle = '#fff'; X.font = '400 50px Anton, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🚪 SORTIE', 830, 857); X.restore();
    toon(380, 1700 - 8.75*84, 84, Object.assign({}, ME, {mood: u > 1.3 ? 'rire' : 'surpris', look: 1, arms: {l: 'down', r: 'point'}}), t); },
  appli: (u, t) => { salleNoel(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#166534'); phoneKey(); },
  excuse: (u, t) => { salleNoel(t); toon(760, 1500 - 8.75*80, 80, Object.assign({}, TONTON, {mood: 'surpris', look: -1}), t); table(1140, [['🍗', 540], ['🥘', 380], ['🎁', 700]]);
    const w = walkTo([-.5, 9], [-3.8, 9], .2, 1.6, u); const x = 540 + w.x*90; toon(x, 1700 - 8.75*84, 84, Object.assign({}, ME, {mood: 'rire', walk: w.walking, look: -1, arms: {l: 'up', r: 'down'}}), t);
    bulle(x, 700, 'J\'ai match demain 👋⚽', ease(cl((u - .9)/.2, 0, 1)), '#bbf7d0'); },
  lien: (u, t) => lienScene(u, t, 2.85),
};
SCENES.appli.appli = true;
// affiche de fin inédite : l'assiette du réveillon… avec le pin FootZone dedans
const DATA_END = { card: (t) => { salleNoel(t + 40); X.fillStyle = `rgba(10,6,20,${.62*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  const k = ease(cl((t - .2)/.4, 0, 1)); X.save(); X.globalAlpha = k; X.fillStyle = '#f8fafc'; X.beginPath(); X.arc(540, 520, 230*k, 0, 7); X.fill(); X.strokeStyle = '#cbd5e1'; X.lineWidth = 10; X.beginPath(); X.arc(540, 520, 180*k, 0, 7); X.stroke();
  X.drawImage(IMGS.pin, 540 - 80*k, 520 - 86*k, 160*k, 172*k); X.font = '80px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🍴', 260, 520); X.fillText('🔪', 820, 520); X.restore();
  aText('LE PLAT DU SOIR :', 540, 830, 70, '#ffffff', cl((t - .6)/.3, 0, 1)); aText('UN MATCH DEMAIN ⚽', 540, 920, 84, '#facc15', cl((t - .7)/.3, 0, 1));
  aText('TAGUE LE POTE QUI VA', 540, 1050, 58, '#ffffff', cl((t - .9)/.3, 0, 1)); aText('SE FAIRE CUISINER CE SOIR 😭👇', 540, 1120, 58, '#ffffff', cl((t - 1)/.3, 0, 1));
  X.save(); X.globalAlpha = cl((t - 1.2)/.35, 0, 1); const lw = 560, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1200, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1380, '#16a34a', '#fff', cl((t - 1.4)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1480, '#facc15', '#111', cl((t - 1.5)/.3, 0, 1));
  badgeAt('✨ BON RÉVEILLON · APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
