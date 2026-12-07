# Fabrique les sons maison FootZone : sons d'interface (doux, façon haptique) + 3 musiques originales (afrotrap, rap mélo, drill)
# python3 sons.py <dossier_sortie>  → .mp3 (aucun sample sous droits : tout est synthétisé)
import sys, os, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100; OUT = sys.argv[1] if len(sys.argv) > 1 else '.'; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(5); tt = lambda d: np.arange(int(d*SR))/SR; note = lambda n: 440*2**((n - 69)/12)
def flt(x, f, kind): b, a = butter(2, np.array(f)/(SR/2), kind); return lfilter(b, a, x)
def save(name, x, st=False):
    x = x/max(1e-9, np.max(np.abs(x)))*.9; w = f'/tmp/{name}.wav'
    wavfile.write(w, SR, ((np.stack([x, x], 1) if st else x)*32767).astype(np.int16))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-b:a', '192k', f'{OUT}/{name}.mp3'], check=True)
def put(b, s, t, g=1.):
    i = int(t*SR)
    if 0 <= i < len(b): j = min(len(b), i + len(s)); b[i:j] += g*s[:j - i]
# ---------- interface ----------
def tap(): t = tt(.06); return flt(np.sin(2*np.pi*np.cumsum(520 + 380*np.exp(-t*90))/SR), 2000, 'low')*np.exp(-t*70)
def key(): t = tt(.03); return flt(flt(rng.standard_normal(len(t)), 1500, 'high'), 5000, 'low')*np.exp(-t*220)*.5
def notif():
    o = np.zeros(int(.6*SR))
    for i, n in enumerate([84, 91]): t = tt(.4); put(o, (np.sin(2*np.pi*note(n)*t) + .2*np.sin(4*np.pi*note(n)*t))*np.exp(-t*9), i*.1)
    return o
def send(): t = tt(.2); return np.sin(2*np.pi*np.cumsum(700 + 7000*t)/SR)*np.sin(np.pi*t/.2)
def pop(): t = tt(.09); return np.sin(2*np.pi*np.cumsum(700*(1 + .4*np.exp(-t*50)))/SR)*np.exp(-t*40)
def swipe(): t = tt(.35); return flt(rng.standard_normal(len(t)), [800, 4500], 'band')*np.sin(np.pi*t/.35)**2
def heart(): t = tt(.3); return np.sin(2*np.pi*np.cumsum(330 + 300*np.exp(-t*25))/SR)*np.exp(-t*10)
def success():
    o = np.zeros(int(.9*SR))
    for i, n in enumerate([76, 83, 88]): t = tt(.6); put(o, np.sin(2*np.pi*note(n)*t)*np.exp(-t*6), i*.09)
    return o
for n, f in [('ui-tap', tap), ('ui-clavier', key), ('ui-notif', notif), ('ui-envoi', send), ('ui-pop', pop), ('ui-swipe', swipe), ('ui-coeur', heart), ('ui-succes', success)]: save(n, f())
# ---------- musiques ----------
def kick(): t = tt(.4); return np.tanh(1.8*np.sin(2*np.pi*np.cumsum(48 + 110*np.exp(-t*38))/SR)*np.exp(-t*7))
def snare(): t = tt(.25); return flt(rng.standard_normal(len(t)), [900, 6000], 'band')*np.exp(-t*22) + .4*np.sin(2*np.pi*190*t)*np.exp(-t*30)
def rim(): t = tt(.08); return flt(rng.standard_normal(len(t)), [1500, 4000], 'band')*np.exp(-t*70)
def hat(o=False): t = tt(.18 if o else .045); return flt(rng.standard_normal(len(t)), 7500, 'high')*np.exp(-t*(16 if o else 110))
def shk(): t = tt(.07); return flt(rng.standard_normal(len(t)), 5000, 'high')*np.sin(np.pi*t/.07)
def b808(f, d, glide=0): t = tt(d); return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f*(1 + glide*np.exp(-t*12)))/SR))*np.minimum(1, t/.01)*np.exp(-t*1.2)
def pluck(f, d=.4): t = tt(d); x = sum(np.sin(2*np.pi*f*k*t)/k**1.6 for k in (1, 2, 3, 4)); return x*np.exp(-t*7)*np.minimum(1, t/.004)
def pad(ns, d): t = tt(d); x = sum(np.sin(2*np.pi*note(n)*t + .3*np.sin(2*np.pi*.3*t)) + .3*np.sin(2*np.pi*note(n)*1.003*t) for n in ns); return x*np.minimum(1, t/.3)*np.minimum(1, (d - t)/.3)
def bell(f, d=1.2): t = tt(d); return (np.sin(2*np.pi*f*t) + .4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6))*np.exp(-t*3)
def track(name, bpm, bars, prog, style):
    B = 60/bpm; N = int(bars*4*B*SR + SR); dr, bs, ch, ld = (np.zeros(N) for _ in range(4))
    mel = {'afro': [0, 3, 7, 10, 7, 3, 5, 3], 'melo': [7, 5, 3, 2, 3, -2, 0, 3], 'drill': [0, 1, 0, -2, 3, 1, 0, -5]}[style]
    for bar in range(bars):
        root, notes = prog[bar % len(prog)]; t0 = bar*4*B; intro = bar < 2
        for s in range(16):
            t = t0 + s*B/4
            if style == 'afro':
                if s in (0, 6, 10) and not intro: put(dr, kick(), t, .9)
                if s in (4, 12): put(dr, rim(), t, .5)
                if s in (3, 7, 11, 15) and not intro: put(dr, snare(), t, .35)
                put(dr, shk(), t, .18 if s % 2 else .1)
                if s in (0, 3, 6, 10) and not intro: put(bs, b808(note(root - 24), B*.9), t, .8)
                if s in (2, 5, 8, 11, 14): put(ch, pluck(note(notes[s % 3] + 12)), t, .25)
            elif style == 'melo':
                if s in (0, 7, 10) and not intro: put(dr, kick(), t, .9)
                if s in (4, 12) and not intro: put(dr, snare(), t, .5)
                if s % 2 == 0 or (s > 12 and bar % 2): put(dr, hat(), t, .25)
                if s == 0: put(bs, b808(note(root - 24), B*3.5, .3), t, .9); put(ch, pad([n + 12 for n in notes], B*4), t, .12)
                if s % 4 == 2: put(ld, pluck(note(root + 24 + mel[(bar*4 + s//4) % 8]), .5), t, .22)
            else:  # drill
                if s in (0, 10) and not intro: put(dr, kick(), t, .9)
                if s in (8,): put(dr, snare(), t, .55)
                if not intro and (s % 3 == 0 or s in (14, 15)): put(dr, hat(), t, .28)
                if s in (0, 6, 11) and not intro: put(bs, b808(note(root - 24 + (1 if s == 11 else 0)), B*1.6, .5), t, .9)
                if s % 4 == 0: put(ld, bell(note(root + 24 + mel[(bar*4 + s//4) % 8])), t, .2)
                if s == 0: put(ch, pad([n + 12 for n in notes], B*4), t, .07)
    m = dr*.9 + bs*.8 + ch + ld; m = flt(m, 30, 'high'); m = np.tanh(m*1.2); m[-SR:] *= np.linspace(1, 0, SR); save('musique-' + name, m, True)
track('afrotrap', 104, 16, [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])], 'afro')
track('rap-melo', 84, 12, [(52, [52, 55, 59]), (48, [48, 52, 55]), (55, [55, 59, 62]), (50, [50, 54, 57])], 'melo')
track('drill', 142, 20, [(53, [53, 56, 60]), (49, [49, 53, 56]), (51, [51, 55, 58]), (48, [48, 51, 55])], 'drill')
print('ok')
