"""son du montage : python3 son.py SORTIE.wav SCENE.mp4 [voix.mp3]. Mélange linéaire, aucune saturation : la voix de Mehdi passe toujours devant."""
import sys,os,json,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt; from scipy.ndimage import uniform_filter1d
ICI=os.path.dirname(os.path.abspath(__file__))+'/'; SFX=ICI+'../sfx/'; SR=48000; OUT,SCENE=sys.argv[1:3]; VOIX=sys.argv[3] if len(sys.argv)>3 else None
sys.path.insert(0,ICI); from temps import *; N=int(round(FIN*SR))
M=[(m['text'].lower().strip('.,'),sh(m['start']),sh(m['end'])) for m in MOTS]
def lire(p,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64); return x.reshape(-1,ch) if ch>1 else x
db=lambda v:10**(v/20); rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); lisse=lambda e,d:uniform_filter1d(e,int(d*SR),mode='nearest')
def pose(B,s,t,g):
    i=int(t*SR); j=min(N,i+len(s)); s=s[:j-i]; B[i:j]+=g*(s if s.ndim==2 else s[:,None])
vo=np.zeros(N)
if VOIX:
    v=lire(VOIX); v=v/np.abs(v).max(); f=int(.010*SR); b=[0.]+[x for q in COUPES for x in q]+[len(v)/SR]          # morceaux de voix entre les coupes, fondus de 10 ms dans le silence
    for k in range(0,len(b),2):
        m=v[int(b[k]*SR):int(b[k+1]*SR)].copy(); m[:f]*=np.linspace(0,1,f) if k else 1; m[-f:]*=np.linspace(1,0,f); i=int(sh(b[k]+1e-6)*SR); n=min(len(m),N-i); vo[i:i+n]+=m[:n]
    G=np.ones(N)                                                                                # mots forts montés à la main (là où il y aurait un « ! »)
    for w,g in(('misère',3.),('wallah',2.),('fini',2.),('footzone',2.),('meilleurs',2.),('mehdi',2.5),('prénom',3.),('septième',2.),('cousins',3.),('miskine',2.),('revanche',3.),('vent',3.)):
        for q,a_,b_ in M:
            if q==w: G[int((a_-.03)*SR):int((b_+.05)*SR)]=np.maximum(G[int((a_-.03)*SR):int((b_+.05)*SR)],db(g))
    G[int(sh(13.75)*SR):int(sh(18.85)*SR)]*=db(1.2); vo*=lisse(G,.03)                            # blagues un peu plus fortes
    vo*=db(-17.5)/np.sqrt((vo[np.abs(lisse(np.abs(vo),.05))>.02]**2).mean())                     # voix à -17,5 dB en moyenne
S=np.zeros((N,2)); pose(S,lire(SCENE,2),0,db(-2.5))                                              # sons de la scène 3D (touches, souffle, silence, impact, crissement)
F=np.zeros((N,2)); nm=lambda p:(lambda x:x/np.abs(x).max())(lire(p))
bo=nm(SFX+'vineboom1.mp3'); bo=bo[max(0,int(np.argmax(np.abs(bo)>.1))-200):]; pose(F,bo,mot('prénom')+.02,db(-11)); pose(F,nm(ICI+'../anim2/snipe.wav'),mot('cousins'),db(-9))
ah=nm(ICI+'../anim2/ahhh-seul.mp3'); e=np.interp(np.arange(len(ah))/SR,[0,.62,1.0],[1,1,.0]); pose(F,ah*e,T4+.02,db(-7)); tap=nm(SFX+'ui-tap.mp3'); pose(F,tap,T3+.50,db(-20)); pose(F,tap,T3+1.12,db(-20))
r=np.random.default_rng(5); t=np.arange(int(.5*SR))/SR; bruit=r.normal(0,1,len(t)); wh=sosfiltfilt(butter(2,[400/(SR/2),5000/(SR/2)],'band',output='sos'),bruit)*np.sin(np.pi*np.clip(t/.32,0,1))**2; wh/=np.abs(wh).max(); pose(F,wh,T5-.14,db(-17)); gr=np.sin(2*np.pi*np.cumsum(42+90*np.exp(-t*22))/SR)*np.exp(-t*9)*np.minimum(1,t/.002); pose(F,gr,T5+.12,db(-12))     # l'affiche qui claque
mu=lire(SFX+'musique-drill.mp3',2); mu=mu/np.sqrt((mu**2).mean())*db(-25); m_=np.zeros((N,2)); pose(m_,mu,T2,1.); T_=np.arange(N)/SR; ev=np.clip((T_-T2)/.35,0,1)*np.clip((FIN-T_)/.7,0,1)
env=lisse(np.abs(vo),.12); duck=1-.45*np.clip(env/.05,0,1); m_*=(ev*lisse(duck,.08))[:,None]
x=vo[:,None]+S+F+m_; cr=np.abs(x).max(); LIM=db(-1.5)
if cr>LIM:                                                                                       # crêtes : le gain baisse en douceur autour d'elles (pas d'écrêtage)
    g=np.minimum(1,LIM/np.maximum(np.abs(x).max(1),1e-9)); from scipy.ndimage import minimum_filter1d; g=minimum_filter1d(g,int(.012*SR)); g=np.minimum(lisse(g,.010),1); x*=g[:,None]; print('gain mini aux crêtes %.1f dB'%(20*np.log10(g.min())))
x*=np.clip((FIN-T_)/.25,0,1)[:,None]; wavfile.write(OUT,SR,np.int16(np.clip(x,-1,1)*32767)); print('crête %.1f dB (avant %.1f) | échantillons au plafond %d'%(20*np.log10(np.abs(x).max()),20*np.log10(cr),(np.abs(x)>.999).sum()))
if VOIX: P=np.abs(lisse(np.abs(vo),.05))>.02; P&=T_>4.2; print('voix %.1f dB | musique sous la voix %.1f dB | scène 3D %.1f dB'%(rms(vo[P]),rms(m_[P]),rms(S[:int(4*SR)])))
