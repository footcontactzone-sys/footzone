# Montage FootZone (voix Mehdi) : plans réels + sous-titres CapCut + mèmes dans des blancs de voix + boom/ahhh + musique synthétisée
import json, subprocess, sys, re, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.io import wavfile
from scipy.signal import butter, lfilter
C = json.load(open(sys.argv[1]))
WJ = json.load(open(C['words'])); LAST = WJ[-1]['end'] + .3
if C.get('end'): C['shots'].append([C['end'], 0, LAST]); C['tail'] = .3 + 3.3
SR = 44100; W, H, FPS = 1080, 1920, 30
UP = '/mnt/user-data/uploads/'; CL = open('clips.txt').read().split('\n')
def load(p):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.float32).astype(np.float64)
# ---- voix + blancs
PA = sorted(C['pauses'])                      # [t_voix, durée, type]
sh = lambda t: t + sum(d for p, d, _ in PA if t >= p)
v = load(C['voice']); parts = []; last = 0
for p, d, _ in PA: parts += [v[int(last*SR):int(p*SR)], np.zeros(int(d*SR))]; last = p
parts.append(v[int(last*SR):]); voix = np.concatenate(parts); DUR = len(voix)/SR + C.get('tail', 1.2)
N = int(DUR*SR); vo = np.zeros(N); vo[:len(voix)] = voix/np.max(np.abs(voix))*.9
words = [(w['text'], sh(w['start']), sh(w['end'])) for w in json.load(open(C['words']))]
for w, a, b in words:
    if re.sub(r'\W', '', w.lower()) in C['boost']: vo[int((a-.03)*SR):int((b+.05)*SR)] *= C.get('bgain', 1.9)
# ---- musique synthétisée (originale)
rng = np.random.default_rng(3); tt = lambda d: np.arange(int(d*SR))/SR
def lp(x, f): b, a = butter(2, f/(SR/2), 'low'); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f/(SR/2), 'high'); return lfilter(b, a, x)
note = lambda n: 440*2**((n-69)/12)
def put(buf, s, t, g=1.):
    i = int(t*SR)
    if 0 <= i < len(buf): j = min(len(buf), i+len(s)); buf[i:j] += g*s[:j-i]
mus = np.zeros(N); BPM = C['bpm']; B = 60/BPM; prog = C['prog']
def kick(): t = tt(.35); return np.sin(2*np.pi*np.cumsum(45+120*np.exp(-t*40))/SR)*np.exp(-t*9)
def hat(): t = tt(.04); return hp(rng.standard_normal(len(t)), 8000)*np.exp(-t*120)*.35
def clap(): t = tt(.2); return lp(hp(rng.standard_normal(len(t)), 900), 5000)*np.exp(-t*25)*.6
def b808(f, d): t = tt(d); return np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*1.6)*np.minimum(1, t/.01)*.55
def keys(n, d): t = tt(d); return sum(np.sin(2*np.pi*note(m)*t)*(.5 if i else 1) for i, m in enumerate(n))*np.exp(-t*2.2)*np.minimum(1, t/.01)*.12
k = 0; t0 = .0
while t0 < DUR:
    bar = (k//16) % len(prog); st = k % 16; ch = prog[bar]
    if st in C['kicks']: put(mus, kick(), t0, .8)
    if st in (4, 12): put(mus, clap(), t0, .5)
    if st % 2 == 0 or (C['style'] == 'drill' and st in (7, 15)): put(mus, hat(), t0, .5)
    if st == 0: put(mus, b808(note(ch[0]-24), B*4), t0); put(mus, keys([c+12 for c in ch], B*4), t0)
    if C['style'] == 'drill' and st in (10,): put(mus, b808(note(ch[0]-22), B*1.5), t0, .8)
    k += 1; t0 += B/4
if C.get('music'):
    m_ = load(C['music']); m_ = np.tile(m_, int(np.ceil(N/len(m_))))[:N]; mus = m_/np.max(np.abs(m_))*.9
fx = np.zeros(N)
boom = load(UP + '75d2fd3d-bithuh-vine-boom-392646.mp3'); ahh = load('/mnt/user-data/outputs/ahhh-candidat-2.mp3')
for t, kind in C['sfx']: put(fx, (boom if kind == 'boom' else ahh)/max(1e-6, np.max(np.abs(boom if kind == 'boom' else ahh))), sh(t) if kind == 'boom' else t, .55)
for p, d, kind in PA:
    if kind == 'ahhh': put(fx, ahh/np.max(np.abs(ahh)), sh(p) - d + .05, .6)
    else: put(fx, boom/np.max(np.abs(boom)), sh(p) - d, .6)   # vine boom à l'arrivée de chaque mème
env = np.convolve(np.abs(vo), np.ones(int(.1*SR))/int(.1*SR), 'same'); duck = 1 - .55*np.clip(env/.08, 0, 1)
duck = 1 - .7*np.clip(env/.05, 0, 1)
mix = mus*C.get('mgain', .16)*duck + fx*.55 + vo
mix[-int(.6*SR):] *= np.linspace(1, 0, int(.6*SR)); mix = np.tanh(mix*1.1)/np.tanh(1.1); mix = mix/np.max(np.abs(mix))*.95
wavfile.write('son.wav', SR, (mix*32767).astype(np.int16))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'son.wav', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', 'son_n.wav'], check=True)
# ---- plans : [clip, t_source, t_voix_debut]  (le plan dure jusqu'au suivant)
SH = C['shots']; segs = []
for i, (c, s0, a) in enumerate(SH):
    A = sh(a) if a > 0 else 0; Bt = sh(SH[i+1][2]) if i+1 < len(SH) else DUR
    segs.append((c, s0, A, Bt))
fl = []
for i, (c, s0, A, Bt) in enumerate(segs):
    d = Bt - A; f = f'seg{i}.mp4'; fl.append(f)
    src = c if isinstance(c, str) else UP + CL[c]; dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    sp = min(1, (dur - s0 - .1)/d)
    vf = f'setpts=(PTS-STARTPTS)/{sp:.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},eq=brightness={C.get("bright", 0)}'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(s0), '-i', src, '-t', f'{d/1:.3f}', '-an', '-vf', vf, '-t', f'{d:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', f], check=True)
open('list.txt', 'w').write(''.join(f"file '{f}'\n" for f in fl))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-i', 'list.txt', '-c', 'copy', 'base.mp4'], check=True)
# ---- calques : titre, sous-titres CapCut, mèmes
F = '/usr/share/fonts/opentype/inter/'; import subprocess as _sp; AN = _sp.run(['fc-match', '-f', '%{file}', 'Anton'], capture_output=True, text=True).stdout
fB = ImageFont.truetype(AN, 112) if C.get('style') == 'ep' else ImageFont.truetype(F + 'Inter-Black.otf', 104); fH = ImageFont.truetype(AN, 118); fP = ImageFont.truetype(F + 'Inter-Black.otf', 38); fT = ImageFont.truetype(F + 'Inter-Black.otf', 54); fS = ImageFont.truetype(F + 'Inter-ExtraBold.otf', 36)
KEY = re.compile(C['key'], re.I); caps = []; cur = []
for i, (w, a, b) in enumerate(words):
    cur.append((w, a, b)); nxt = words[i+1][1] if i+1 < len(words) else b + 1
    if w[-1] in '.,?' or len(cur) == 3 or nxt - b > .35:
        caps.append([cur[0][1], min(nxt, b + .4), [(x.upper().strip('.,'), bool(KEY.search(x))) for x, _, _ in cur]]); cur = []
MEM = [(sh(p) - d, sh(p), m) for p, d, m in [(p, d, kd) for p, d, kd in PA] if m.endswith('.jpeg') or m.endswith('.jpg')]
cache = {}
def capimg(ws, q):
    key = (tuple(ws), round(q, 2))
    if key in cache: return cache[key]
    im = Image.new('RGBA', (W, 260)); d = ImageDraw.Draw(im); txt = ' '.join(x for x, _ in ws)
    tw = d.textlength(txt, font=fB); s = min(1, 980/tw)*(1.15 - .15*q); f = fB.font_variant(size=int(fB.size*s)); tw = d.textlength(txt, font=f); x = (W - tw)/2
    for x_, hl in ws:
        d.text((x, 130), x_, font=f, fill='#facc15' if hl else 'white', anchor='lm', stroke_width=10, stroke_fill='black'); x += d.textlength(x_ + ' ', font=f)
    cache[key] = im; return im
mimg = {}
def meme(p):
    if p not in mimg:
        im = Image.open(UP + p).convert('RGB'); bg = im.resize((W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: v*.45)
        s = W/im.width; fg = im.resize((W, int(im.height*s))); bg.paste(fg, (0, (H - fg.height)//2 - 60)); mimg[p] = bg.convert('RGBA')
    return mimg[p]
P = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'son_n.wav',
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-shortest', C['out']], stdin=subprocess.PIPE)
for fi in range(int(DUR*FPS)):
    t = fi/FPS; fr = Image.new('RGBA', (W, H))
    m = [x for x in MEM if x[0] <= t < x[1]]
    if C.get('end') and t >= sh(LAST): pass
    elif m: fr = meme(m[0][2]).copy()
    else:
        d = ImageDraw.Draw(fr)
        def pill(tx, cx, y, bg, fg, font=fP):
            w = d.textlength(tx, font=font) + 56; h = font.size + 30; d.rounded_rectangle((cx - w/2, y - h/2, cx + w/2, y + h/2), radius=h//2, fill=bg); d.text((cx, y), tx, font=font, fill=fg, anchor='mm')
        if C.get('style') == 'ep':
            if C.get('badge'): pill(C['badge'], 540, 110, (30, 27, 75, 235), 'white')
            if t < C.get('hook_t', 0):
                for k_, (ln, col) in enumerate(C['hook']): d.text((540, 250 + k_*130), ln, font=fH, fill=col, anchor='mm', stroke_width=12, stroke_fill='black')
            if any(A_ <= t < B_ for c_, _, A_, B_ in segs if isinstance(c_, str) and 'tuto' in c_): pill('VUE APPLI', 200, 250, (17, 24, 39, 230), '#86efac')
            for a_, b_, tx in C.get('notes', []):
                if sh(a_) <= t < sh(b_): pill(tx, 540, C.get('capy', 1150) + 330, (17, 24, 39, 235), 'white', fP.font_variant(size=54))
        if C.get('title') and not any(A_ <= t < B_ for c_, _, A_, B_ in segs if isinstance(c_, str) and 'tuto' in c_):
            d.text((60, 170), C['title'], font=fT, fill='white', stroke_width=6, stroke_fill='black')
            if C.get('live') and int(t*2) % 2 == 0: d.ellipse((62, 250, 90, 278), fill='#ef4444')
            if C.get('live'): d.text((102, 264), C['live'], font=fS, fill='white', anchor='lm', stroke_width=4, stroke_fill='black')
        c = [x for x in caps if x[0] <= t < x[1]]
        if c: q = min(1, (t - c[0][0])/.12); fr.alpha_composite(capimg(c[0][2], q), (0, C.get('capy', 900)))
    P.stdin.write(fr.tobytes())
P.stdin.close(); P.wait(); print('ok', C['out'], round(DUR, 2))
