// node still.js scene.js out_prefix t1,t2,... : quelques images fixes pour vérifier (EXTRA comme render.js)
const {chromium} = require('playwright'), fs = require('fs');
const [,, scene, pre, ts] = process.argv;
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1920}}); p.on('pageerror', e => console.log('ERR', e.message));
  await p.setContent(`<html><body style="margin:0"><canvas id=c></canvas><script>${fs.readFileSync(__dirname + '/engine.js', 'utf8')}\n${fs.readFileSync(__dirname + '/toon.js', 'utf8')}\n${(process.env.EXTRA || '').split(',').filter(Boolean).map(f => fs.readFileSync(f, 'utf8')).join('\n')}\n${fs.readFileSync(scene, 'utf8')}</script></body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.evaluate(() => typeof loadImgs === 'function' ? loadImgs() : 0);
  for (const t of ts.split(',')){ const d = await p.evaluate(t => { frame(t); return document.getElementById('c').toDataURL('image/jpeg', .8); }, +t); fs.writeFileSync(`${pre}_${t}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
  await b.close(); })();
