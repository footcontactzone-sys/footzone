"""son de « Le STMG a réveillé le groupe » : python3 son.py SORTIE.wav. La voix passe toujours devant, aucune saturation."""
import sys,os,subprocess,numpy as np; ICI=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,ICI); from cadence import *
from scipy.io import wavfile; from scipy.signal import butter,sosfilt; from scipy.ndimage import uniform_filter1d,minimum_filter1d
SFX=ICI+'../sfx/'; A2D=ICI+'../anim2/'; SR=48000; OUT=sys.argv[1]; N=int(round(FIN*SR)); T_=np.arange(N)/SR; db=lambda v:10**(v/20); pi=np.pi; sin,exp,cumsum=np.sin,np.exp,np.cumsum
def lire(p,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); return x.reshape(-1,ch) if ch>1 else x
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); lisse=lambda e,d:uniform_filter1d(e,int(d*SR),mode='nearest'); un=lambda x:x/np.abs(x).max(); nm=lambda p:un(lire(p)); TT=lambda d:np.arange(int(d*SR))/SR
bord=lambda x,a=.008,b=.03:x*np.minimum(1,np.arange(len(x))/(a*SR))*np.minimum(1,(len(x)-1-np.arange(len(x)))/(b*SR)); port=lambda a,b,x,y:np.clip((T_-a)/x,0,1)*np.clip((b-T_)/y,0,1)
rg=np.random.default_rng(7); bp=lambda x,a,b,o=2:sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x); lp=lambda x,a,o=2:sosfilt(butter(o,a/(SR/2),'low',output='sos'),x)
def pose(B,s,t,g):
    i=max(0,int(t*SR)); j=min(N,i+len(s)); s=s[:max(0,j-i)]; B[i:j]+=g*(s if s.ndim==2 else s[:,None])
# --- voix : blancs raccourcis ou allongés (EDITS, toujours dans un silence), mots forts montés à la main
v=nm(ICI+'../voix/stmg-3d.mp3'); M=[]; p=0; f=int(.008*SR)
for c,d in EDITS:
    q=int(c*SR); s=v[p:q].copy(); s[-f:]*=np.linspace(1,0,f); M.append(s)
    if d>0: M.append(np.zeros(int(round(d*SR))))
    p=q+(int(round(-d*SR)) if d<0 else 0); v[p:p+f]*=np.linspace(0,1,f)
M.append(v[p:]); v=np.concatenate(M); vo=np.zeros(N); n=min(N,len(v)); vo[:n]=v[:n]; G=np.ones(N)
for w,g in(('mort',2.5),('stmg',2.),('wallah',3.),('zéro',3.),('match',2.),('lui',2.5),('colorié',3.),('terrain',2.),('dix',2.),('terminé',3.),('génie',3.),('hein',2.5),('footzone',2.),('point',2.5),('app',3.)):
    for m,a,b in MOTS:
        if m.lower().strip('.,?')==w: q=slice(int(max(0,sh(a)-.03)*SR),int((sh(b)+.05)*SR)); G[q]=np.maximum(G[q],db(g))
vo*=lisse(G,.03); vo*=db(-17.5)/np.sqrt((vo[np.abs(lisse(np.abs(vo),.05))>.02]**2).mean())
# --- bruitages
F=np.zeros((N,2)); wh=lambda d,a,b:un(bp(rg.normal(0,1,int(d*SR)),a,b)*np.sin(pi*np.clip(TT(d)/d,0,1))**2)
def tinte(f0=2350,d=.5): t=TT(d); return un(sum(sin(2*pi*f0*r*t)*exp(-t*(9+5*i))/(i+1) for i,r in enumerate((1,2.76,5.4))))
def toc(k=1.): t=TT(.18); return un(bp(rg.normal(0,1,len(t)),250,2400)*exp(-t*42)+.8*k*sin(2*pi*cumsum(70+140*exp(-t*40))/SR)*exp(-t*26))
def grillon(): t=TT(.42); return bord(sin(2*pi*4350*t)*np.clip(sin(2*pi*31*t),0,1)**2*np.sin(pi*t/.42)**.5,.01,.05)                          # le groupe est mort : des grillons
def craie(d=.16): t=TT(d); return un(bp(rg.normal(0,1,len(t)),1800,6500)*np.sin(pi*t/d)**.7*(.6+.4*sin(2*pi*38*t)))                            # la craie sur le tableau
def feutre(d=.11): t=TT(d); return un(bp(rg.normal(0,1,len(t)),900,4200)*np.sin(pi*t/d)**.6+.12*sin(2*pi*cumsum(1500+500*t/d)/SR)*np.sin(pi*t/d)**2)
def croque():                                                                                                                              # la chips qui croque
    x=np.zeros(int(.34*SR))
    for q,g in((0,1.),(.028,.75),(.055,.9),(.10,.5),(.135,.65),(.19,.4),(.235,.3)):
        t=TT(.05); s=bp(rg.normal(0,1,len(t)),1300,9000)*exp(-t*95)+.5*bp(rg.normal(0,1,len(t)),300,1200)*exp(-t*70); i=int(q*SR); x[i:i+len(s)]+=g*un(s)[:len(x)-i]
    return un(x)
def corde(f0,d=.42): t=TT(d); return bord(sum(sin(2*pi*f0*k*t)*exp(-t*(7+4*k))/k**1.4 for k in range(1,7)),.002,.05)                        # petite corde pincée : l'air sérieux de Hugo
bo=nm(SFX+'vineboom1.mp3'); bo=bo[max(0,int(np.argmax(np.abs(bo)>.1))-200):]; sn=nm(A2D+'snipe.wav'); ah=nm(A2D+'ahhh-seul.mp3'); tap=nm(SFX+'ui-tap.mp3'); po=nm(SFX+'ui-pop.mp3'); su=nm(SFX+'ui-succes.mp3'); no=nm(SFX+'ui-notif.mp3'); ri=nm(SFX+'rires-foule.mp3'); bz=nm(SFX+'buzzer.mp3')
[pose(F,grillon(),t,db(-30)) for t in(.05,.80,1.30)]
pose(F,no,TA1-.02,db(-14)); [pose(F,po,TA1+q,db(-23)) for q in(.35,.62)]
pose(F,wh(.22,500,5200),TB-.10,db(-19)); pose(F,bo,TW,db(-10.5))
pose(F,wh(.22,500,5200),TC-.10,db(-20)); [(pose(F,craie(),t+.02,db(-20)),pose(F,craie(.10),t+.20,db(-22)),pose(F,toc(.5),t,db(-20))) for t in(TC2,TC3,TC4)]
pose(F,bo*np.interp(np.arange(len(bo))/SR,[0,.22,.45,1.2],[1,1,.45,.2]),TC1,db(-8)); e_=np.interp(np.arange(len(ah))/SR,[0,.60,.88],[1,1,0]); pose(F,ah*e_,mot('match')+.52,db(-9))
pose(F,wh(.24,400,4200),TD-.10,db(-18)); [pose(F,feutre(.10+.02*(k%2)),TD1+.02+.135*k,db((-17 if k<5 else -23)+2*(k%2))) for k in range(8)]
pose(F,wh(.22,500,5200),TA2-.08,db(-20)); pose(F,tap,mot('ouvert')+.02,db(-14))
pose(F,wh(.26,400,4600),TE+.12,db(-22)); pose(F,tap,TOK-.14,db(-14)); pose(F,su,TOK+.02,db(-17))
for k in range(9):
    t0=TJ0-.12+(TJ1-TJ0+.10)*k/9; r=1+.055*k; i=np.arange(0,len(po)-1,r); pose(F,np.interp(i,np.arange(len(po)),po),t0,db(-17))                  # les joueurs rejoignent : un petit son de plus en plus aigu
pose(F,tinte(2100,.35),TH,db(-22)); pose(F,sn,TOKK-.10,db(-10))
pose(F,wh(.24,500,5200),TF-.10,db(-18)); pose(F,toc(1.),TG,db(-13)); pose(F,croque(),TCR,db(-9)); pose(F,croque()[:int(.2*SR)],TCR+.36,db(-15)); pose(F,bord(ri[int(.4*SR):int(1.5*SR)],.10,.5),TCR+.10,db(-24))
pose(F,wh(.22,500,5200),TZ-.12,db(-18)); pose(F,bo,TZ+.0,db(-8.5))
# --- musique : l'intro presque vide quand le groupe est mort, une petite corde pour Hugo, coupée sur « zéro match », puis la vraie rythmique quand le STMG arrive ; très basse sous « Footzone point app »
mu=lire(SFX+'musique-drill.mp3',2); REF=np.sqrt((mu[int(16*SR):int(22*SR)]**2).mean()); mu=mu/REF*db(-24.5); a_=np.zeros((N,2)); pose(a_,mu[int(1.*SR):],0,db(5)); b_=np.zeros((N,2)); pose(b_,mu[int(16.*SR):],TD,1.); c_=np.zeros((N,2)); pose(c_,mu[int(22.*SR):],TB-.02,1.)
P_=np.zeros((N,2)); k=0; t=TC+.02
while t<TC1-.10: pose(P_,corde((196,247,294,247,220,262,330,262)[k%8]*(1 if k%2 else .5)),t,db(-21)); t+=.215; k+=1
m_=a_*port(0,TB,.02,.05)[:,None]+c_*port(TB-.02,TC-.02,.02,.10)[:,None]+P_+b_*port(TD-.02,FIN,.02,.5)[:,None]; m_*=(1-.72*port(TZ-.06,FIN+1,.10,.01))[:,None]; m_*=(1-.9*port(TCR-.03,TZ-.10,.02,.06))[:,None]
env=lisse(np.abs(vo),.12); m_*=lisse(1-.42*np.clip(env/.05,0,1),.08)[:,None]; F*=(1-.28*np.clip(lisse(np.abs(vo),.10)/.05,0,1))[:,None]
x=vo[:,None]+F+m_; cr=np.abs(x).max(); LIM=db(-1.5)
if cr>LIM: g=np.minimum(1,LIM/np.maximum(np.abs(x).max(1),1e-9)); g=minimum_filter1d(g,int(.012*SR)); g=np.minimum(lisse(g,.010),1); x*=g[:,None]; print('gain mini aux crêtes %.1f dB'%(20*np.log10(g.min())))
x*=np.clip((FIN-T_)/.25,0,1)[:,None]; wavfile.write(OUT,SR,np.int16(np.clip(x,-1,1)*32767)); P=np.abs(lisse(np.abs(vo),.05))>.02; print('durée %.2f | crête %.1f | voix %.1f dB | musique sous la voix %.1f dB | effets sous la voix %.1f dB'%(FIN,20*np.log10(np.abs(x).max()),rms(vo[P]),rms(m_[P]),rms(F[P])))
for a,b,n in((0,TB,'groupe mort'),(TB,TC,'wallah'),(TC,TC1,'Hugo'),(TC1,TD,'zéro match'),(TD,TE,'STMG'),(TE,TF,'appli'),(TF,TZ,'génie'),(TZ,FIN,'fin')): i=slice(int(a*SR),int(b*SR)); print('%-12s voix %.1f musique %.1f effets %.1f'%(n,rms(vo[i]),rms(m_[i]),rms(F[i])))
