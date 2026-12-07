// Scènes du JT du city (tout fabriqué : décor 3D + persos détaillés)
function desk(){ studioLive = 1; const g = X.createLinearGradient(0, 1460, 0, 1920); g.addColorStop(0, '#312e81'); g.addColorStop(1, '#0b0a24'); X.fillStyle = g; X.beginPath(); X.moveTo(0, 1480); X.lineTo(1080, 1480); X.lineTo(1080, 1920); X.lineTo(0, 1920); X.fill();
  X.fillStyle = '#facc15'; X.fillRect(0, 1474, 1080, 10); X.save(); X.globalAlpha = .9; X.drawImage(IMGS.word, 400, 1640, 420, 67); X.restore(); }
let studioLive = 0;
function studioBg(t){ CAM = {x: -2 + Math.sin(t*.2), y: 6, z: 12, pit: .02, f: 900, cy: 900}; drawScene(t, []); X.fillStyle = 'rgba(15,10,45,.35)'; X.fillRect(0, 0, W, H);
  }
function live(t){ X.save(); X.fillStyle = 'rgba(239,68,68,.95)'; X.beginPath(); X.roundRect(60, 1505, 230, 58, 12); X.fill(); X.fillStyle = '#fff'; X.font = '900 32px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText((Math.floor(t*2) % 2 ? '● ' : '○ ') + 'EN DIRECT', 175, 1535); X.restore(); }
const SCENES = {
  plateau: (u, t) => { studioBg(t); toon(540, 620, 132, who('presentateur', {mood: 'neutre', talk: true, noLegs: true, arms: {l: 'down', r: u > 1.5 ? 'point' : 'down'}}), t); desk(); live(t); },
  rue: (u, t) => { CAM = {x: 8 + u*1.6, y: 2.2, z: 22, pit: .04, f: 1150, cy: 1180}; drawScene(t, []);
    for (let i = 0; i < 60; i++){ const x = (i*97 + t*40) % 1080, y = (i*211 + t*(120 + i % 5*20)) % 1500; X.fillStyle = 'rgba(255,255,255,.7)'; X.beginPath(); X.arc(x, y, 3 + i % 3, 0, 7); X.fill(); }
    X.save(); X.fillStyle = 'rgba(15,23,42,.92)'; X.beginPath(); X.roundRect(620, 300, 380, 150, 18); X.fill(); X.fillStyle = '#f59e0b'; X.font = '800 34px "DejaVu Sans Mono", monospace'; X.textAlign = 'left'; X.fillText('C17  ·  ---', 650, 360); X.fillStyle = '#ef4444'; X.font = '700 26px Inter'; X.fillText('TRAFIC INTERROMPU · GRÈVE', 650, 415); X.restore(); },
  arret: (u, t) => { CAM = {x: 19.6, y: 1.8, z: 24.8, pit: .03, f: 1300, cy: 1180}; drawScene(t, []);
    toon(560, 560, 108, who('yanis', {mood: u > 2.4 ? 'colere' : 'triste', look: Math.sin(u*1.4) > .5 ? 1 : 0, arms: {l: 'down', r: 'phone'}, phone: true}), t); },
  desespoir: (u, t) => { CAM = {x: 19.6, y: 1.8, z: 25.6, pit: .03, f: 1400, cy: 1150}; drawScene(t, []); X.fillStyle = 'rgba(30,20,60,.25)'; X.fillRect(0, 0, W, H);
    toon(540, 480 - u*6, 150 + u*4, who('yanis', {mood: u < 1.3 ? 'surpris' : u < 3 ? 'colere' : 'triste', talk: false, noLegs: true, arms: {l: 'shrug', r: 'shrug'}}), t); },
  city: (u, t) => { const k = ease(cl(u/1.4, 0, 1)); CAM = {x: lerp(14, 0, k), y: lerp(1.9, 2.6, k), z: lerp(24, 3.6, k), pit: .08, f: 1200, cy: 1200}; drawScene(t, [{id: 0, x: 0, z: 15, juggle: true}]);
    if (k > .6){ const a = cl((k - .6)/.4, 0, 1); X.save(); X.globalAlpha = a; toon(230, 760, 62, who('ilyes', {mood: 'rire', arms: {l: 'up', r: 'down'}}), t); toon(540, 700, 66, who('rayan', {mood: 'content', talk: true}), t); toon(850, 760, 62, who('lina', {mood: 'content', arms: {l: 'down', r: 'up'}}), t); X.restore(); } },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.35)'; X.fillRect(0, 0, W, H);
    hand(470, 1380, 1.0, SK.brun, '#374151'); phoneFrame(560, 1010, 560, 1120, .12, (w, h) => appMap(w, h, u, {pin: (u - 1.4)/.5, zoom: u*.05})); fingers(470, 1380, 1.0, SK.brun); },
  conclu: (u, t) => { studioBg(t); toon(540, 620, 132, who('presentateur', {mood: u > 1.2 ? 'content' : 'neutre', talk: u < 1.6, noLegs: true, arms: {l: 'down', r: 'down'}}), t); desk(); live(t); },
};
SCENES.appli.appli = true;
const DATA_END = {l1: 'ENVOIE ÇA À TON POTE', l2: 'QUI ATTEND ENCORE LE C17', next: '📺 JT DU CITY N°2 BIENTÔT 👀',
  bg: t => { CAM = {x: 0, y: 3.4, z: 3.2, pit: .13, f: 1150, cy: 1260}; drawScene(t, [{id: 0, x: 0, z: 15, juggle: true}]); } };
