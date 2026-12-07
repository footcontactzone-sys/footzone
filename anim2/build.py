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
IMG = {'pin': img('logo_pin.png'), 'word': img('logo_word.png')}; IMG.update({k: img(v) for k, v in mem.items()})
D = dict(DUR=DUR, CAPS=caps, MEMES=MEMES, SHOTS=SHOTS, BADGE=C['badge'], HOOK=C['hook'], HOOK_T=C['hook_t'], NOTES=[[sh(a), sh(b), s] for a, b, s in C.get('notes', [])], IMG=IMG)
open('data.js', 'w').write('const DATA = ' + json.dumps(D, ensure_ascii=False) + ';\n')
subprocess.run(['node', 'render.js', scenes, out, str(DUR), 'son_n.wav'], check=True, env=dict(__import__('os').environ, EXTRA='data.js,ep.js'))
print('ok', out, DUR)
