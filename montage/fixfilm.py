# Remonte la voix de Mehdi dans un film déjà monté (copie de la voix calée par corrélation) + nouvelle affiche de fin
import sys, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve
SR = 44100; film, voice, PS, cut, end, out = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5], sys.argv[6]   # PS = 't:durée,t:durée' (blancs insérés dans la voix), cut = couper le film à ce temps (0 = non)
ld = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(np.float64)
a = ld(film)
if cut > 0: a = a[:int(cut*SR)]
if voice != '-':
    v = ld(voice)
    for pt, pp in sorted([tuple(map(float, x.split(':'))) for x in PS.split(',') if x], reverse=True): v = np.concatenate([v[:int(pt*SR)], np.zeros(int(pp*SR)), v[int(pt*SR):]])
    n = min(len(a), int(12*SR)); c = fftconvolve(a[:n], v[:n][::-1], 'full'); lag = int(np.argmax(c)) - (n - 1)
    vv = np.zeros(len(a)); s0 = max(0, lag); seg = v[max(0, -lag):][:len(a) - s0]; vv[s0:s0 + len(seg)] = seg
    g = np.dot(a, vv)/max(1e-9, np.dot(vv, vv)); a = a + 1.2*g*vv; print('décalage voix', lag/SR, 's, gain', round(g, 3))
a = np.tanh(a/np.max(np.abs(a))*1.3); wavfile.write('/tmp/fa.wav', SR, (a/np.max(np.abs(a))*.95*32767).astype(np.int16))
D = len(a)/SR; O = D - .4
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', film, '-i', end, '-i', '/tmp/fa.wav', '-filter_complex',
  (f"[0:v]trim=0:{cut},setpts=PTS-STARTPTS," if cut > 0 else "[0:v]") + f"fps=30,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[a][b]xfade=transition=fade:duration=0.4:offset={O:.3f}[v];[2:a]apad=pad_dur=3[x];[x]loudnorm=I=-14:TP=-1.5[au]",
  '-map', '[v]', '-map', '[au]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('ok', out)
