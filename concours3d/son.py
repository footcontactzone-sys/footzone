"""son de l'annonce du concours 3D : python3 son.py SORTIE.wav. La voix passe toujours devant, aucune saturation."""
import sys,os,subprocess,numpy as np; ICI=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,ICI); from cadence import *
from scipy.io import wavfile; from scipy.signal import butter,sosfilt; from scipy.ndimage import uniform_filter1d,minimum_filter1d
SFX=ICI+'../sfx/'; A2D=ICI+'../anim2/'; SR=48000; OUT=sys.argv[1]; N=int(round(FIN_*SR)); T_=np.arange(N)/SR; db=lambda v:10**(v/20); pi=np.pi; sin,exp,cumsum=np.sin,np.exp,np.cumsum
def lire(p,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); return x.reshape(-1,ch) if ch>1 else x
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); lisse=lambda e,d:uniform_filter1d(e,int(d*SR),mode='nearest'); un=lambda x:x/np.abs(x).max(); nm=lambda p:un(lire(p)); TT=lambda d:np.arange(int(d*SR))/SR
bord=lambda x,a=.008,b=.03:x*np.minimum(1,np.arange(len(x))/(a*SR))*np.minimum(1,(len(x)-1-np.arange(len(x)))/(b*SR)); port=lambda a,b,x,y:np.clip((T_-a)/x,0,1)*np.clip((b-T_)/y,0,1)
rg=np.random.default_rng(7); bp=lambda x,a,b,o=2:sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x); lp=lambda x,a,o=2:sosfilt(butter(o,a/(SR/2),'low',output='sos'),x)
def pose(B,s,t,g):
    i=max(0,int(t*SR)); j=min(N,i+len(s)); s=s[:max(0,j-i)]; B[i:j]+=g*(s if s.ndim==2 else s[:,None])
# voix : un blanc après « zarma », mots forts montés à la main
v=nm(ICI+'../voix/concours-3d.mp3'); vo=np.zeros(N); c=int(BL_T*SR); f=int(.01*SR); a,b=v[:c].copy(),v[c:].copy(); a[-f:]*=np.linspace(1,0,f); b[:f]*=np.linspace(0,1,f); vo[:c]+=a; i=c+int(BL_D*SR); n=min(len(b),N-i); vo[i:i+n]+=b[:n]; G=np.ones(N)
for w,g in(('zéro',3.),('euro',2.),('concours',2.5),('maillots',2.5),('choix',2.),('premier',2.),('potes',2.5),('perso',2.),('deuxième',2.),('points',2.),('city',2.),('janvier',2.),('dix-neuf',2.5),('prouver',3.),('zarma',2.),('télécharger',2.),('dix',2.5),('footzone',2.),('point',2.5),('app',2.5)):
    for m in MOTSR:
        if m['text'].lower().strip('.,:?')==w: x,y=sh(m['start']),sh(m['end']); q=slice(int(max(0,x-.03)*SR),int((y+.05)*SR)); G[q]=np.maximum(G[q],db(g))
vo*=lisse(G,.03); vo*=db(-17.5)/np.sqrt((vo[np.abs(lisse(np.abs(vo),.05))>.02]**2).mean())
F=np.zeros((N,2)); wh=lambda d,a,b:un(bp(rg.normal(0,1,int(d*SR)),a,b)*np.sin(pi*np.clip(TT(d)/d,0,1))**2)
def tinte(f0=2350,d=.5): t=TT(d); return un(sum(sin(2*pi*f0*r*t)*exp(-t*(9+5*i))/(i+1) for i,r in enumerate((1,2.76,5.4))))
def toc(k=1.): t=TT(.18); return un(bp(rg.normal(0,1,len(t)),250,2400)*exp(-t*42)+.8*k*sin(2*pi*cumsum(70+140*exp(-t*40))/SR)*exp(-t*26))
bo=nm(SFX+'vineboom1.mp3'); bo=bo[max(0,int(np.argmax(np.abs(bo)>.1))-200):]; sn=nm(A2D+'snipe.wav'); ah=nm(A2D+'ahhh-seul.mp3'); tap=nm(SFX+'ui-tap.mp3'); po=nm(SFX+'ui-pop.mp3'); su=nm(SFX+'ui-succes.mp3'); ho=nm(SFX+'air-horn.mp3'); ap=nm(SFX+'applaudissements.mp3'); fo=nm(SFX+'rires-foule.mp3')
pose(F,bo,T0_,db(-7.5)); pose(F,tinte(2100,.6),T0_+.04,db(-21)); [pose(F,tinte(2400+260*q,.35),T0_+.16+.06*q,db(-26)) for q in range(4)]
pose(F,wh(.22,500,5200),TL-.10,db(-18)); pose(F,bord(ho[:int(1.1*SR)],.005,.25),TL+.02,db(-21)); pose(F,bord(ap[:int(2.*SR)],.05,.9),TL+.05,db(-20))
pose(F,wh(.30,400,4200),TJ-.10,db(-17)); pose(F,toc(.4),TJ+.55,db(-20)); pose(F,toc(.4),TJ+.75,db(-20)); pose(F,po,TJ+1.15,db(-20))
pose(F,wh(.22,500,5200),TR-.10,db(-19)); [pose(F,toc(.5),TR+q,db(-25)) for q in(.12,.33,.45,.62,.80,.95,1.12,1.32,1.50)]; pose(F,bord(ap[int(.3*SR):int(1.*SR)],.04,.3),TRF,db(-21))          # des pas : les potes arrivent en marchant
pose(F,wh(.24,500,5200),TP1-.10,db(-18)); pose(F,tap,mot('lien')-.02,db(-15)); pose(F,su,mot('perso')+.10,db(-18))
pose(F,wh(.24,500,5200),TA-.10,db(-19)); [pose(F,toc(.6),TA+.17+q*4/12/1.,db(-21)) for q in range(5)]
pose(F,wh(.24,500,5200),TP2-.10,db(-18)); [pose(F,tinte(1500+260*i,.4),mot('points')+.05+.17*i,db(-20)) for i in range(3)]
pose(F,wh(.22,500,5200),TD-.10,db(-19)); pose(F,toc(1.),TD+.14,db(-14)); pose(F,toc(1.),TD+.50,db(-11))
pose(F,wh(.24,400,3800),TK-.10,db(-19)); pose(F,sn,TK2-.02,db(-9)); e_=np.interp(np.arange(len(ah))/SR,[0,.65,1.0],[1,1,0]); pose(F,ah*e_,mot('zarma')+.52,db(-9))
pose(F,wh(.24,500,5200),TT_-.10,db(-19))
for k in range(11): t=TT(.05); pose(F,bord(bp(rg.normal(0,1,len(t)),2200,5200)*exp(-t*120),.0005,.01),TK0+(TK1-TK0)*k/10,db(-6 if k<10 else -4)*.5)
pose(F,tinte(1760,.8),TK1,db(-15)); pose(F,wh(.24,500,5200),T6-.10,db(-17)); pose(F,bo,T7,db(-7.)); pose(F,bord(ap[int(.2*SR):int(2.4*SR)],.05,.9),T7+.08,db(-17))
# musique : club, coupée net sur « zéro » et sur « prouver », et plus basse sous « Footzone point app »
mu=lire(SFX+'musique-afrotrap.mp3',2); mu=mu/np.sqrt((mu**2).mean())*db(-24.5); a_=np.zeros((N,2)); pose(a_,mu,0,1.); b_=np.zeros((N,2)); pose(b_,mu[int(11.4*SR):],TL,1.)
m_=a_*port(0,T0_,.02,.03)[:,None]*.8+b_*(port(TL,TK2-.02,.04,.03)+port(TT_,FIN_,.08,.5))[:,None]; m_*=(1-.75*port(T6-.10,T7,.10,.01))[:,None]
env=lisse(np.abs(vo),.12); m_*=lisse(1-.45*np.clip(env/.05,0,1),.08)[:,None]; F*=(1-.30*np.clip(lisse(np.abs(vo),.10)/.05,0,1))[:,None]
x=vo[:,None]+F+m_; cr=np.abs(x).max(); LIM=db(-1.5)
if cr>LIM: g=np.minimum(1,LIM/np.maximum(np.abs(x).max(1),1e-9)); g=minimum_filter1d(g,int(.012*SR)); g=np.minimum(lisse(g,.010),1); x*=g[:,None]; print('gain mini aux crêtes %.1f dB'%(20*np.log10(g.min())))
x*=np.clip((FIN_-T_)/.25,0,1)[:,None]; wavfile.write(OUT,SR,np.int16(np.clip(x,-1,1)*32767)); P=np.abs(lisse(np.abs(vo),.05))>.02; print('crête %.1f | voix %.1f dB | musique sous la voix %.1f dB | effets sous la voix %.1f dB'%(20*np.log10(np.abs(x).max()),rms(vo[P]),rms(m_[P]),rms(F[P])))
