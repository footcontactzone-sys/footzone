# build.py config.json scenes.js out.mp4 : son (voix Mehdi devant, mots montés, boom/ahhh) + image 100 % fabriquée (moteur + persos + habillage)
import json, sys, subprocess, base64, re
cfg, scenes, out = sys.argv[1:4]
subprocess.run(['python3', 'audio.py', cfg], check=True)
C = json.load(open(cfg)); M = json.load(open('audio_meta.json')); PA = M['PA']; words = M['words']; DUR = M['DUR']
sh = lambda t: t + sum(d for p, d, _ in PA if t >= p)
KEY = re.compile(C['key'], re.I); caps = []; cur = []
for i, (w, a, b) in enumerate(words):
    cur.append((w, a, b)); nxt = words[i+1][1] if i+1 < len(words) else b + 1
    if w[-1] in '.,?' or len(cur) == 2 or nxt - b > .35:
        caps.append(dict(a=cur[0][1], b=min(nxt, b + .4), w=[[x.upper().strip('.,'), 1 if KEY.search(x) else 0] for x, _, _ in cur])); cur = []
mem = {}; MEMES = []
for p, d, k in PA:
    if k.endswith(('.jpg', '.jpeg', '.png')): key = 'm%d' % len(mem); mem[key] = '/mnt/user-data/uploads/' + k; MEMES.append([sh(p) - d, sh(p), key])
LAST = sh(json.load(open(C['words']))[-1]['end'] + .3)
SH = C['scenes']; SHOTS = [[s, sh(v) if v > 0 else 0, 0] for s, v in SH]
for i in range(len(SHOTS)): SHOTS[i][2] = SHOTS[i+1][1] if i+1 < len(SHOTS) else LAST
SHOTS.append(['END', LAST, DUR + 1])
caps = [c for c in caps if c['a'] < LAST]
img = lambda p: 'data:image/%s;base64,' % ('png' if p.endswith('png') else 'jpeg') + base64.b64encode(open(p, 'rb').read()).decode()
IMG = {'pin': img('logo_pin.png'), 'word': img('logo_word.png')}; IMG.update({k: img(v) for k, v in mem.items()}); IMG.update({k: img(v) for k, v in C.get('imgs', {}).items()})
D = dict(W=[[a, b] for _, a, b in words], DUR=DUR, CAPS=caps, MEMES=MEMES, SHOTS=SHOTS, BADGE=C['badge'], HOOK=C['hook'], HOOK_T=C['hook_t'], NOTES=[[sh(a), sh(b), s] for a, b, s in C.get('notes', [])], FLASH=[sh(t) for t, k in C['sfx'] if k == 'snipe'], IMG=IMG)
open('data.js', 'w').write('const DATA = ' + json.dumps(D, ensure_ascii=False) + ';\n')
raw = out.replace('.mp4', '_raw.mp4') if C.get('app') else out
if not (C.get('app') and __import__('os').environ.get('SKIPRENDER')): subprocess.run(['node', 'render.js', scenes, raw, str(DUR), 'son_n.wav'], check=True, env=dict(__import__('os').environ, EXTRA='data.js,ep.js'))
if C.get('app'):   # la VRAIE vidéo de l'appli dans l'écran du téléphone (zone verte), barre d'état coupée
    A = [s for s in SHOTS if s[0] == 'appli'][0]; src, s0 = C['app'][:2]; spd = C['app'][2] if len(C['app']) > 2 else 1; x, y, w, h = 270, 430, 540, 1150
    fc = (f"[1:v]trim=start={s0},setpts=(PTS-STARTPTS)/{spd}+{A[1]}/TB,crop=1170:2532-140:0:140,scale={w}:{h},fps=30[app];"
          f"color=black:s=1080x1920:r=30:d={DUR}[bg];[bg][app]overlay={x}:{y}:eof_action=pass:enable='between(t,{A[1]},{A[2]})'[b2];"
          f"[0:v]split[a0][a1];[a1]colorkey=0x00ff00:0.28:0.05[k];[b2][k]overlay=0:0:format=auto[comp];[a0][comp]overlay=0:0:enable='between(t,{A[1]},{A[2]})',format=yuv420p[v]")
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', raw, '-i', src, '-filter_complex', fc, '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'copy', '-t', str(DUR), out], check=True)
print('ok', out, DUR)
