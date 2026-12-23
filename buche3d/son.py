"""son de la bûche 3D : python3 son.py SORTIE.wav. La voix passe toujours devant, aucune saturation."""
import sys,os,subprocess,numpy as np; ICI=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,ICI); from cadence import *
from scipy.io import wavfile; from scipy.signal import butter,sosfilt,fftconvolve; from scipy.ndimage import uniform_filter1d,minimum_filter1d
SFX=ICI+'../sfx/'; A2D=ICI+'../anim2/'; SR=48000; OUT=sys.argv[1]; N=int(round(FIN_*SR)); T_=np.arange(N)/SR; db=lambda v:10**(v/20); pi=np.pi; sin,exp,cumsum=np.sin,np.exp,np.cumsum
def lire(p,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); return x.reshape(-1,ch) if ch>1 else x
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); lisse=lambda e,d:uniform_filter1d(e,int(d*SR),mode='nearest'); un=lambda x:x/np.abs(x).max(); nm=lambda p:un(lire(p)); TT=lambda d:np.arange(int(d*SR))/SR
bord=lambda x,a=.008,b=.03:x*np.minimum(1,np.arange(len(x))/(a*SR))*np.minimum(1,(len(x)-1-np.arange(len(x)))/(b*SR)); port=lambda a,b,x,y:np.clip((T_-a)/x,0,1)*np.clip((b-T_)/y,0,1)
rg=np.random.default_rng(5); bp=lambda x,a,b,o=2:sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x); lp=lambda x,a,o=2:sosfilt(butter(o,a/(SR/2),'low',output='sos'),x)
def pose(B,s,t,g):
    i=max(0,int(t*SR)); j=min(N,i+len(s)); s=s[:max(0,j-i)]; B[i:j]+=g*(s if s.ndim==2 else s[:,None])
# voix : un blanc de 0,7 s après « hein », mots forts montés à la main, fin remplacée par la prise nette
v=nm(ICI+'../voix/buche-noel.mp3'); vo=np.zeros(N); c=int(BL_T*SR); f=int(.01*SR); a,b=v[:c].copy(),v[c:].copy(); a[-f:]*=np.linspace(1,0,f); b[:f]*=np.linspace(0,1,f); vo[:c]+=a; i=c+int(BL_D*SR); n=min(len(b),N-i); vo[i:i+n]+=b[:n]; G=np.ones(N)
for w,g in(('trois',2.5),('bûches',2.5),('entière',3.),('buffet',3.),('footzone',2.),('chaque',2.),('rentrée',2.),('cours',2.),('part',3.),('télécharger',2.),('dix',2.5)):
    for m in MOTSR:
        if m['text'].lower().strip('.,:')==w: x,y=sh(m['start']),sh(m['end']); q=slice(int(max(0,x-.03)*SR),int((y+.05)*SR)); G[q]=np.maximum(G[q],db(g))
vo*=lisse(G,.03); vo*=db(-17.5)/np.sqrt((vo[np.abs(lisse(np.abs(vo),.05))>.02]**2).mean()); i=int((T6-.05)*SR); vo[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR)); vo[i:]=0; pa=wavfile.read(ICI+'../humilie/point-app.wav')[1].astype(float); i=int(T6*SR); vo[i:i+len(pa)]+=pa*db(1.5)
F=np.zeros((N,2)); wh=lambda d,a,b:un(bp(rg.normal(0,1,int(d*SR)),a,b)*np.sin(pi*np.clip(TT(d)/d,0,1))**2)
def impact(k=1.): t=TT(.9); g=sin(2*pi*cumsum(34+165*exp(-t*20))/SR)*exp(-t*7.5); c_=un(bp(rg.normal(0,1,len(t)),600,6500)*exp(-t*34))*.8; h=un(lp(rg.normal(0,1,len(t)),420)*exp(-t*13))*.7; return un((g*1.25+c_*k+h)*np.minimum(1,t/.0015))
def plof(k):
    """cuillerée de gratin qui tombe : choc mou et humide"""
    t=TT(.42); g=sin(2*pi*cumsum(70+190*exp(-t*28))/SR)*exp(-t*13); m=un(bp(rg.normal(0,1,len(t)),260,1500)*exp(-t*19)*(1+.8*sin(2*pi*31*t))); return un(g+.65*m*(.8+.2*k))
def tinte(f0=2350,d=.5): t=TT(d); return un(sum(sin(2*pi*f0*r*t)*exp(-t*(9+5*i))/(i+1) for i,r in enumerate((1,2.76,5.4))))
# il avale tout : une bouchée par bûche, la dinde, puis le ventre
def croc(k): t=TT(.30); c_=sum(np.roll(bp(rg.normal(0,1,len(t)),500,4200)*exp(-t*70),int(.07*q*SR)) for q in range(3)); return un(c_+.5*sin(2*pi*cumsum(150-60*t)/SR)*exp(-t*14))
def gonfle(d=.32,a=150,b=330): t=TT(d); return bord(un(sin(2*pi*cumsum(np.linspace(a,b,len(t)))/SR)+.35*sin(2*pi*2.02*cumsum(np.linspace(a,b,len(t)))/SR)),.02,.08)
for i,q in enumerate(MANGE): pose(F,croc(i),q-.03,db(-10)); pose(F,gonfle(.24,130+20*i,260+40*i),q+.02,db(-21))
bo=nm(SFX+'vineboom1.mp3'); bo=bo[max(0,int(np.argmax(np.abs(bo)>.1))-200):]; pose(F,bo,MANGE[3]+.10,db(-9)); pose(F,wh(.22,500,5200),TF-.10,db(-19)); pose(F,wh(.22,500,5200),TB-.10,db(-19)); pose(F,plof(2),TG+.08,db(-9)); [pose(F,tinte(1800+350*i,.35),TG+.09+.05*i,db(-24)) for i in range(3)]; pose(F,bo,mot('buffet')+.02,db(-8.5))
tap=nm(SFX+'ui-tap.mp3'); po=nm(SFX+'ui-pop.mp3'); su=nm(SFX+'ui-succes.mp3'); pose(F,wh(.24,500,5200),TA-.10,db(-19)); pose(F,po,A3,db(-19)); pose(F,tap,A4-.06,db(-18)); pose(F,tap,A5-.08,db(-18)); pose(F,su,A5,db(-17))
t=TT(TR-TV); pose(F,bord(un(lp(rg.normal(0,1,len(t)),700,1)),.05,.12),TV,db(-28)); pose(F,wh(.24,500,5200),TV-.10,db(-19)); pose(F,wh(.22,700,6000),TR-.08,db(-17))
for i in range(7): t=TT(.16); pose(F,un(bp(rg.normal(0,1,len(t)),300,2600)*exp(-t*38)+.6*sin(2*pi*85*t)*exp(-t*30)),TR+(2.6+4*i)/12,db(-20))
sn=nm(A2D+'snipe.wav'); pose(F,sn,mot('part')-.02,db(-9)); ah=nm(A2D+'ahhh-seul.mp3'); e_=np.interp(np.arange(len(ah))/SR,[0,.65,1.0],[1,1,0]); pose(F,ah*e_,mot('hein')+.20,db(-9))
pose(F,wh(.24,500,5200),TI-.10,db(-19))
for k in range(11): t=TT(.05); pose(F,bord(bp(rg.normal(0,1,len(t)),2200,5200)*exp(-t*120),.0005,.01)*1.,TK0+(TK1-TK0)*k/10,db(-6 if k<10 else -4)*.5)
pose(F,tinte(1760,.8),TK1,db(-15)); pose(F,un(impact(.4)),T6-.02,db(-14)); pose(F,bo,T7,db(-6.5)); ri=nm(SFX+'rires-foule.mp3'); pose(F,bord(ri[int(.4*SR):int(2.3*SR)],.05,.5),T7+.10,db(-13))
# musique : afrotrap, coupée quand la dinde y passe et pendant « Footzone point app »
mu=lire(SFX+'musique-afrotrap.mp3',2); mu=mu/np.sqrt((mu**2).mean())*db(-24.5); a_=np.zeros((N,2)); pose(a_,mu,0,1.); b_=np.zeros((N,2)); pose(b_,mu,TA,1.)
m_=a_*port(0,MANGE[3]+.08,.02,.03)[:,None]*.8+b_*(port(TA,mot('hein')+.15,.05,.05)+port(TI,FIN_,.08,.5))[:,None]; m_*=(1-port(T6-.10,T7,.10,.01))[:,None]
env=lisse(np.abs(vo),.12); m_*=lisse(1-.45*np.clip(env/.05,0,1),.08)[:,None]; F*=(1-.30*np.clip(lisse(np.abs(vo),.10)/.05,0,1))[:,None]
x=vo[:,None]+F+m_; cr=np.abs(x).max(); LIM=db(-1.5)
if cr>LIM: g=np.minimum(1,LIM/np.maximum(np.abs(x).max(1),1e-9)); g=minimum_filter1d(g,int(.012*SR)); g=np.minimum(lisse(g,.010),1); x*=g[:,None]; print('gain mini aux crêtes %.1f dB'%(20*np.log10(g.min())))
x*=np.clip((FIN_-T_)/.25,0,1)[:,None]; wavfile.write(OUT,SR,np.int16(np.clip(x,-1,1)*32767)); P=np.abs(lisse(np.abs(vo),.05))>.02; print('crête %.1f | voix %.1f dB | musique sous la voix %.1f dB'%(20*np.log10(np.abs(x).max()),rms(vo[P]),rms(m_[P])))
