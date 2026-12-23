"""son du montage : python3 son2.py SORTIE.wav SCENE.mp4 [voix.mp3]. Mélange linéaire, aucune saturation : la voix de Mehdi passe toujours devant."""
import sys,os,json,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt; from scipy.ndimage import uniform_filter1d
ICI=os.path.dirname(os.path.abspath(__file__))+'/'; SFX=ICI+'../sfx/'; SR=48000; OUT,SCENE=sys.argv[1:3]; VOIX=sys.argv[3] if len(sys.argv)>3 else None
sys.path.insert(0,ICI); import decoupe; from temps import *; N=int(round(FIN*SR))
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
if VOIX:                                                                                        # « Footzone point app » : la fin de la prise est inaudible, on la remplace par une prise nette de la même voix
    T6=decoupe.T6; i=int((T6-.06)*SR); vo[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR)); vo[i:]=0; pa=wavfile.read(ICI+'point-app.wav')[1].astype(float); i=int(T6*SR); vo[i:i+len(pa)]+=pa*db(1.5)
S=np.zeros((N,2)); F=np.zeros((N,2)); m_=np.zeros((N,2)); nm=lambda p:(lambda x:x/np.abs(x).max())(lire(p)); un=lambda x:x/np.abs(x).max(); T_=np.arange(N)/SR
from scipy.signal import sosfilt,fftconvolve
rg=np.random.default_rng(5); bp=lambda x,a,b,o=2:sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x); lp=lambda x,a,o=2:sosfilt(butter(o,a/(SR/2),'low',output='sos'),x); TT=lambda d:np.arange(int(d*SR))/SR
bord=lambda x,a=.008,b=.03:x*np.minimum(1,np.arange(len(x))/(a*SR))*np.minimum(1,(len(x)-1-np.arange(len(x)))/(b*SR))
from numpy import cumsum,sin,exp,pi
# instants du montage
from decoupe import *
def impact(k=1.):
    """corps qui s'écrase : coup grave qui descend, claque, pelouse"""
    t=TT(.9); g=sin(2*pi*cumsum(34+165*exp(-t*20))/SR)*exp(-t*7.5); c=un(bp(rg.normal(0,1,len(t)),600,6500)*exp(-t*34))*.8; h=un(lp(rg.normal(0,1,len(t)),420)*exp(-t*13))*.7; return un((g*1.25+c*k+h)*np.minimum(1,t/.0015))
def ohhh(d=1.1,n=22,graine=3):
    """la foule qui fait « OHHH » : une vingtaine de voix fabriquées, qui montent puis retombent"""
    r=np.random.default_rng(graine); t=TT(d); L=np.zeros((len(t),2))
    for i in range(n):
        f=r.choice([112,128,146,168,196,228])*r.uniform(.94,1.07); dec=r.uniform(0,.10); u=np.clip((t-dec)/(d-dec),0,1); f0=f*(1+.34*np.sin(pi*np.clip(u*1.25,0,1))**1.2-.10*u)*(1+.012*lp(r.normal(0,1,len(t)),7)*30); ph=2*pi*cumsum(f0)/SR; s=sum(sin(ph*k)/k**1.15 for k in range(1,26)); s+=.35*r.normal(0,1,len(t)); q=r.uniform(.92,1.10); v=bp(s,390*q,560*q,1)*1.+bp(s,760*q,980*q,1)*.62+bp(s,2300*q,2900*q,1)*.16
        e=np.clip((t-dec)/.07,0,1)*np.clip((d-t)/(d*.55),0,1)**.9; pan=r.uniform(.15,.85); v=un(v)*e*r.uniform(.6,1); L+=np.stack([v*(1-pan),v*pan],1)
    h=TT(.7); ir=np.stack([lp(r.normal(0,1,len(h)),3600)*exp(-h*7) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(L[:,c],ir[:,c])[:len(t)] for c in(0,1)],1); return un(L+.45*w*np.abs(L).max()/np.abs(w).max())
sc=lire(SCENE,2); def_=lambda a,b:np.stack([bord(sc[int(a*SR):int(b*SR),c]) for c in(0,1)],1)
IMP3=F0+4/7.
# 1. chute + foule
pose(F,impact(),IMP,db(-5)); O=ohhh(1.5); pose(F,O,IMP+.08,db(-13)); ri=nm(SFX+'rires-foule.mp3'); pose(F,bord(ri[int(.4*SR):int(2.0*SR)],.05,.25),IMP+.16,db(-12))
# 2. rembobinage, dribble (sons d'origine de la scène, recalés), chute entière
rb=nm(SFX+'rembobinage.mp3'); pose(F,bord(rb[:int(.52*SR)],.005,.08),RW-.10,db(-14)); pose(S,def_(1.55,2.35),P3,db(-3)); pose(S,def_(2.683,3.35),FLASH-.15,db(-3))
pose(F,impact(),IMP2,db(-4.5)); pose(F,ohhh(1.35,24,8),IMP2+.07,db(-14)); pose(F,bord(ri[int(1.2*SR):int(2.9*SR)],.10,.7),IMP2+.22,db(-15.5))
t=TT(1.35); ac=(sin(2*pi*5150*t)+.5*sin(2*pi*5163*t))*np.clip(t/.10,0,1)*np.clip((1.35-t)/.9,0,1)**1.5; pose(F,un(ac),D0-.05,db(-33))                             # oreilles qui sifflent
# 3. vrai plan filmé : air du dehors, un petit choc à chaque coupe
t=TT(T3-R0); pose(F,bord(un(lp(rg.normal(0,1,len(t)),700,1)),.15,.2),R0,db(-33)); wh=lambda d,a,b:un(bp(rg.normal(0,1,int(d*SR)),a,b)*np.sin(pi*np.clip(TT(d)/d,0,1))**2)
for a in(R0-.12,R1-.10,V0-.10,V1-.08): pose(F,wh(.26,500,5200),a,db(-19))
tap=nm(SFX+'ui-tap.mp3'); pose(F,tap,T3+.50,db(-20)); pose(F,tap,T3+1.12,db(-20)); po=nm(SFX+'ui-pop.mp3')
for i,a in enumerate((.08,.20,.31,.44,.56)): pose(F,po,V0+a,db(-19-i*.6))
# 4. Mehdi, flashback, prénom, cousins, cri, affiche
pose(F,un(impact(.5)),M0,db(-13)); r_=wh(.30,300,3000)[::-1]*np.linspace(.2,1,int(.30*SR)); pose(F,r_,F0-.22,db(-15)); pose(F,un(impact(.6)),F0,db(-11)); et=lambda x,f=520:np.stack([lp(x[:,c],f) for c in(0,1)],1); pose(F,un(et(np.repeat(impact(.3)[:,None],2,1),300)),IMP3,db(-7)); pose(F,un(et(ohhh(1.0,18,12),620)),IMP3-.10,db(-14))
for a in(.10,.30,.78,.96): t=TT(.16); pose(F,un(sin(2*pi*cumsum(52+26*exp(-t*40))/SR)*exp(-t*24)),F0+a,db(-9))                                                  # coeur qui bat
t=TT(F1-F0); pose(F,bord(sin(2*pi*3900*t),.05,.15),F0,db(-38))
bo=nm(SFX+'vineboom1.mp3'); bo=bo[max(0,int(np.argmax(np.abs(bo)>.1))-200):]; pose(F,bo,T7,db(-6.5)); pose(F,bord(ri[int(.4*SR):int(2.3*SR)],.05,.5),T7+.10,db(-12)); pose(F,un(impact(.4)),T6-.02,db(-14)); pose(F,bo,mot('prénom')+.02,db(-9.5)); pose(F,nm(ICI+'../anim2/snipe.wav'),mot('cousins'),db(-9))
ah=nm(ICI+'../anim2/ahhh-seul.mp3'); e=np.interp(np.arange(len(ah))/SR,[0,.62,1.0],[1,1,.0]); pose(F,ah*e,T4+.02,db(-7))
t=np.arange(int(.5*SR))/SR; bruit=rg.normal(0,1,len(t)); w2=sosfiltfilt(butter(2,[400/(SR/2),5000/(SR/2)],'band',output='sos'),bruit)*np.sin(np.pi*np.clip(t/.32,0,1))**2; w2/=np.abs(w2).max(); pose(F,w2,T5-.14,db(-17)); gr=np.sin(2*np.pi*np.cumsum(42+90*np.exp(-t*22))/SR)*np.exp(-t*9)*np.minimum(1,t/.002); pose(F,gr,T5+.12,db(-12))
# musique : elle tape dès le rembobinage, se coupe net sur la chute, revient avec l'appli, s'étouffe pendant le flashback
mu=lire(SFX+'musique-drill.mp3',2); mu=mu/np.sqrt((mu**2).mean())*db(-24.5); a_=np.zeros((N,2)); pose(a_,mu,P3,1.); b_=np.zeros((N,2)); pose(b_,mu,R0,1.)
port=lambda a,b,x,y:np.clip((T_-a)/x,0,1)*np.clip((b-T_)/y,0,1); ev1=port(P3,IMP2,.04,.02); ev2=port(R0+.05,F0,.30,.03)+port(F1,FIN,.05,.7); m_=a_*ev1[:,None]+b_*ev2[:,None]+et(b_,240)*(port(F0,F1,.05,.05)*.8)[:,None]
m_*=(1-port(T6-.10,T7,.10,.01))[:,None]                                                         # silence musique : on n'entend que « Footzone point app »
env=lisse(np.abs(vo),.12); duck=1-.45*np.clip(env/.05,0,1); m_*=lisse(duck,.08)[:,None]
F*=(1-.30*np.clip(lisse(np.abs(vo),.10)/.05,0,1))[:,None]                                         # la voix passe devant les bruitages
x=vo[:,None]+S+F+m_; cr=np.abs(x).max(); LIM=db(-1.5)
if cr>LIM:                                                                                       # crêtes : le gain baisse en douceur autour d'elles (pas d'écrêtage)
    g=np.minimum(1,LIM/np.maximum(np.abs(x).max(1),1e-9)); from scipy.ndimage import minimum_filter1d; g=minimum_filter1d(g,int(.012*SR)); g=np.minimum(lisse(g,.010),1); x*=g[:,None]; print('gain mini aux crêtes %.1f dB'%(20*np.log10(g.min())))
x*=np.clip((FIN-T_)/.25,0,1)[:,None]; wavfile.write(OUT,SR,np.int16(np.clip(x,-1,1)*32767)); print('crête %.1f dB (avant %.1f) | échantillons au plafond %d'%(20*np.log10(np.abs(x).max()),20*np.log10(cr),(np.abs(x)>.999).sum()))
if VOIX: P=np.abs(lisse(np.abs(vo),.05))>.02; P&=T_>4.2; print('voix %.1f dB | musique sous la voix %.1f dB | scène 3D %.1f dB'%(rms(vo[P]),rms(m_[P]),rms(S[:int(4*SR)])))
