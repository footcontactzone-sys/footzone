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
for a_, b_, g_ in C.get('segboost', []): vo[int(sh(a_)*SR):int(sh(b_)*SR)] *= g_   # blagues de Mehdi un peu plus fortes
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
boom = load(UP + '75d2fd3d-bithuh-vine-boom-392646.mp3'); boom = boom[max(0, int(np.argmax(np.abs(boom) > .1*np.max(np.abs(boom)))) - 200):];
ahh = load('/mnt/user-data/outputs/ahhh-seul.mp3')   # le « ahhh » seul (sans le « allez ferme ta gueule » qui suit)
# « snipe » : tir de sniper façon mème TikTok (claquement sec + coup sourd + écho), fabriqué ici donc sans droits
def mk_snipe():
    rng = np.random.default_rng(7); n = int(1.1*SR); tt = np.arange(n)/SR
    crack = rng.standard_normal(n)*np.exp(-tt/.012); crack = np.diff(crack, prepend=0)*3
    body = np.sin(2*np.pi*(95*np.exp(-tt*6))*tt)*np.exp(-tt/.18)
    tail = np.convolve(rng.standard_normal(n), np.ones(40)/40, 'same')*np.exp(-tt/.35)*.5
    s = crack + body*1.2 + tail
    for d, g in ((.11, .45), (.23, .25), (.38, .12)):
        k = int(d*SR); s[k:] += s[:n-k]*g
    return s/np.max(np.abs(s))
snipe = load('/home/claude/w/anim2/snipe.wav')   # le vrai snipe du TikTok de référence (le synthé était raté)
ftg = load('/mnt/user-data/outputs/allez-ftg.mp3')   # « allez ferme ta gueule » : son à part, jamais collé au « ahhh »
def sfx_of(kind): return boom if kind == 'boom' else snipe if kind == 'snipe' else ftg if kind == 'ftg' else ahh
for t, kind in C['sfx']: put(fx, sfx_of(kind)/max(1e-6, np.max(np.abs(sfx_of(kind)))), sh(t) if kind in ('boom', 'snipe', 'ftg') else t, .6 if kind == 'snipe' else .55)
for p, d, kind in PA:
    if kind == 'ahhh': put(fx, ahh/np.max(np.abs(ahh)), sh(p) - d + .05, .6)
    else: put(fx, boom/np.max(np.abs(boom)), sh(p) - d, .6)   # vine boom à l'arrivée de chaque mème
env = np.convolve(np.abs(vo), np.ones(int(.1*SR))/int(.1*SR), 'same'); duck = 1 - .55*np.clip(env/.08, 0, 1)
duck = 1 - .7*np.clip(env/.05, 0, 1)
mix = mus*C.get('mgain', .25)*duck + fx*.55 + vo
mix[-int(.6*SR):] *= np.linspace(1, 0, int(.6*SR)); mix = np.tanh(mix*1.1)/np.tanh(1.1); mix = mix/np.max(np.abs(mix))*.95
wavfile.write('son.wav', SR, (mix*32767).astype(np.int16))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'son.wav', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', 'son_n.wav'], check=True)

import json as _j; _j.dump(dict(DUR=DUR, words=words, PA=PA), open('audio_meta.json','w'), ensure_ascii=False)
print('audio ok', DUR)
