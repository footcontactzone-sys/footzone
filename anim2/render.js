// node render.js scene.js out.mp4 durée [audio.wav] — rendu image par image (30 i/s) vers ffmpeg
const {chromium} = require('playwright'), {spawn} = require('child_process'), fs = require('fs');
const [,, scene, out, dur, audio] = process.argv;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1920}});
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.setContent(`<html><body style="margin:0;background:#000"><canvas id=c></canvas><script>${fs.readFileSync(__dirname + '/engine.js', 'utf8')}\n${fs.readFileSync(__dirname + '/toon.js', 'utf8')}\n${(process.env.EXTRA || '').split(',').filter(Boolean).map(f => fs.readFileSync(f, 'utf8')).join('\n')}\n${fs.readFileSync(scene, 'utf8')}</script></body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.evaluate(() => typeof loadImgs === 'function' ? loadImgs() : 0);
  const args = ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '30', '-i', '-'];
  if (audio) args.push('-i', audio, '-c:a', 'aac', '-b:a', '192k', '-shortest');
  args.push('-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', out);
  const ff = spawn('ffmpeg', args, {stdio: ['pipe', 'inherit', 'inherit']});
  const n = Math.round(+dur*30);
  for (let i = 0; i < n; i++){
    const d = await p.evaluate(t => { frame(t); return document.getElementById('c').toDataURL('image/jpeg', .9); }, i/30);
    if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('ok', out, n);
})();
