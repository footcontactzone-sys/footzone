// Prépare le dossier www : l'appli charge https://footzone.app en direct (toujours à jour, sans republier sur les stores).
// www ne contient que la page « pas de réseau » affichée si le téléphone est hors ligne.
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), www = path.join(root, 'www'), site = path.join(root, '..');
fs.mkdirSync(www, {recursive: true});
for (const f of ['icon-512-v8.png', 'favicon.png']) if (fs.existsSync(path.join(site, f))) fs.copyFileSync(path.join(site, f), path.join(www, f));
const page = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>FootZone</title>
<style>html,body{margin:0;height:100%;background:#0c0f14;color:#e5e7eb;font-family:-apple-system,system-ui,sans-serif}main{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:24px;text-align:center}
img{width:96px;height:96px;border-radius:22px}h1{font-size:20px;margin:0}p{margin:0;color:#9ca3af;font-size:15px;max-width:280px}button{margin-top:8px;background:#22c55e;color:#08170d;border:0;border-radius:999px;padding:12px 22px;font-weight:700;font-size:15px}</style></head>
<body><main><img src="icon-512-v8.png" alt=""><h1>Pas de réseau</h1><p>FootZone a besoin d'internet pour afficher les terrains et les matchs. Vérifie ta connexion.</p>
<button onclick="location.href='https://footzone.app'">Réessayer</button></main></body></html>`;
fs.writeFileSync(path.join(www, 'offline.html'), page);
fs.writeFileSync(path.join(www, 'index.html'), page.replace('<button', '<script>location.replace("https://footzone.app")</script><button'));
console.log('www prêt');
