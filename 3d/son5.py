"""Son de la mise en scène 4 s, calé sur les images (12 dessins/s). Tout est fabriqué ici, aucune musique."""
import sys,os,numpy as np; from temps5 import T4
DOS=sys.argv[1] if len(sys.argv)>1 else 'v5'; os.makedirs(DOS,exist_ok=True)
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=4.0; N=int(D*SR); g=np.random.default_rng(11)
T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x); lp=lambda x,a,o=2:sosfilt(butter(o,a/(SR/2),'low',output='sos'),x); hp=lambda x,a,o=2:sosfilt(butter(o,a/(SR/2),'high',output='sos'),x)
br=lambda n:g.normal(0,1,n)
def res(x,f,q):                                                                             # résonance simple (corps d'un objet)
    w=2*np.pi*f/SR; r=np.exp(-np.pi*f/q/SR); from scipy.signal import lfilter; return lfilter([1-r],[1,-2*r*np.cos(w),r*r],x)
def pose(B,s,t,v=1.,pan=0.):
    s=s/np.abs(s).max()                                                                      # chaque son est ramené à la même crête, v = son niveau
    i=int(round(t*SR)); j=min(N,i+len(s)); k=0
    if i<0: k=-i; i=0
    for c,q in((0,np.cos((pan+1)*np.pi/4)),(1,np.sin((pan+1)*np.pi/4))): B[i:j,c]+=v*q*1.414*s[k:k+j-i]
def touche(f=1.,cuir=1.):
    """pied sur ballon : petit claquement de cuir + air dans le ballon"""
    t=T(.20); ex=br(len(t))*np.exp(-t*420); corps=np.sin(2*np.pi*(118*f*t+34*(1-np.exp(-t*38))/38*3))*np.exp(-t*27); air=res(ex,265*f,9)*5+res(ex,410*f,8)*3; peau=bp(br(len(t)),900,3800)*np.exp(-t*150)*.55*cuir; return (corps*.95+air*.9+peau)*np.minimum(1,t/.0008)
def pas(v=1.):
    """semelle sur synthétique : frottement court"""
    t=T(.16); return (bp(br(len(t)),500,2600)*np.exp(-t*38)*.5+lp(br(len(t)),240)*np.exp(-t*30)*1.6)*np.minimum(1,t/.002)*v
def souffle(d,exp=True):
    """respiration : bruit d'air passé dans la forme de la bouche"""
    t=T(d); u=t/d; n=br(len(t)); F=((520,5),(1180,7),(2450,8),(3600,9)) if exp else ((900,6),(1900,7),(3100,8),(4600,9)); P=(1.,.9,.55,.3); un=lambda z:z/np.sqrt((z**2).mean()); v1,v2=[sum(un(res(n,f*c_,q))*a for (f,q),a in zip(F,P)) for c_ in((1.,.86) if exp else (1.,1.12))]; x=v1*(1-u)+v2*u; x+=un(hp(lp(n,7000),1500))*.35; env=np.sin(np.pi*np.clip(u,0,1)**(.62 if exp else 1.5))**1.3; return x*env*(1+.12*lp(br(len(t)),14)*3)
def crissement(d=.13,f0=2050,f1=2550,rug=.5):
    """basket qui crisse : son frotté, harmoniques, tremblement rapide"""
    t=T(d); u=t/d; f=f0+(f1-f0)*np.sin(u*np.pi*.62)+55*np.sin(2*np.pi*46*t)+lp(br(len(t)),90)*420; ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*k+k)*a for k,a in((1,1.),(2,.55),(3,.34),(4,.16))); x=x/np.abs(x).max(); am=.55+.45*np.sign(np.sin(2*np.pi*np.cumsum(118+26*np.sin(2*np.pi*9*t))/SR))*rug; x=x*lp(am,900)+bp(br(len(t)),1800,5200)*.35; e=np.minimum(1,t/.006)*np.minimum(1,(d-t)/.030)*(1-.35*u); return x*e
def impact():
    """impact BD : claque + coup grave qui descend + souffle court"""
    t=T(.95); f=36+150*np.exp(-t*17); ph=2*np.pi*np.cumsum(f)/SR; grave=(np.sin(ph)+.20*np.sin(2*ph)+.07*np.sin(3*ph))*np.exp(-t*8.5); un=lambda z,v:z/np.abs(z).max()*v; claq=un(bp(br(len(t)),700,7500)*np.exp(-t*30),1.5); corps=un(res(br(len(t))*np.exp(-t*60),190,5),1.); tail=un(bp(br(len(t)),180,1500)*np.exp(-t*7.),.40); return (grave*1.35+claq*.55+corps*.8+tail)*np.minimum(1,t/.0015)      # aucun écrêtage : somme simple
def filant(d,a,b,forme=1.): t=T(d); u=t/d; n=br(len(t)); return (bp(n,a,a*2.4)*(1-u)+bp(n,b*.55,b)*u)*np.sin(np.pi*u**forme)**2
def reverb(x,d=1.1,m=.16):                                                                   # le city : murs autour, réponse courte
    t=T(d); h=np.stack([lp(br(len(t)),4200)*np.exp(-t*5.2) for _ in(0,1)],1); h/=np.sqrt((h**2).sum(0)); 
    for k,q in((.023,.5),(.041,.4),(.067,.3)): h[int(k*SR)]+=q
    return x+m*np.stack([fftconvolve(x[:,c],h[:,c])[:N] for c in(0,1)],1)
IM=lambda k:k/12.                                                                            # début de l'image dessinée k
from numpy import interp
quand=lambda t:IM(30+float(interp(t,T4,range(12))))                       # temps du mouvement -> seconde, plan 4
CONTACT=IM(34); SIL=CONTACT-.15
A_,B_=np.zeros((N,2)),np.zeros((N,2))                                                        # A : avant le crochet (coupé net) ; B : à partir de l'impact
t=T(D); amb=np.stack([lp(br(N),320)*1.4+bp(br(N),500,1600)*.10 for _ in(0,1)],1); amb/=np.abs(amb).max(); A_+=amb*.045*(1+.15*np.sin(2*np.pi*.4*t))[:,None]; b2=amb[::-1]*.045*np.clip((t-CONTACT-.5)/.5,0,1)[:,None]; B_+=b2
for k,f,p in((3,1.,-.05),(7,1.06,.08),(11,.97,-.02)): pose(A_,touche(f),IM(k),.62,p)         # 3 touches de balle, une par foulée
for k in(0.,3.6,7.6): pose(A_,pas(),IM(k)+.0,.30,-.1)
pose(A_,souffle(.40,False),IM(12)+.06,.21); pose(A_,filant(.22,500,2600),IM(14)-.05,.10,.3)        # regard : inspiration, petit filé quand les yeux partent
pose(A_,souffle(.80,True),IM(18)+.10,.40); t_=T(1.0); pose(A_,filant(.95,130,900,.9),IM(18)+.02,.16,.1)       # ralenti : long souffle + air lourd autour du pied
for k in(0,.46): u=T(.30); pose(A_,np.sin(2*np.pi*(46*u+9*(1-np.exp(-u*30))/30*4))*np.exp(-u*15),IM(19)+k,.42)                    # deux battements sourds
pose(A_,pas(1.),IM(28.6),.45,.2)                                                             # le pied gauche se pose
pose(B_,impact(),CONTACT,.62); pose(B_,touche(.86,1.6),CONTACT,.34)
pose(B_,filant(.42,300,5200,.7),CONTACT+.10,.24,.3)
pose(B_,crissement(.15,1950,2560),quand(25.8),.50,.05); pose(B_,crissement(.10,2300,2750,.4),quand(25.8)+.17,.17,.15); pose(B_,crissement(.11,2150,2500),quand(28.6),.24,.4)
pose(B_,pas(),quand(25.8),.45); pose(B_,touche(1.),quand(28.),.55,.3); pose(B_,pas(),quand(28.6),.35,.4)
for k,tt in enumerate((19.6,)): pass
for im,v in((42.6,.20),(44.,.30),(46.6,.14)): pose(B_,touche(1.02) if im==44. else pas(),IM(im),v,.35)                              # Mehdi s'éloigne
A_=reverb(A_,m=.10); B_=reverb(B_,m=.20)
c=np.clip((SIL-t)/.018,0,1)[:,None]; A_*=c; B_*=(t>=CONTACT-1e-9)[:,None]                    # silence net avant le crochet
x=A_*1.05+B_*1.05; x*=np.clip((D-t)/.10,0,1)[:,None]*np.clip(t/.01,0,1)[:,None]; x=x/np.abs(x).max()*10**(-4/20)                                       # pas de saturation : mélange linéaire, crête à -4 dB
wavfile.write(DOS+'/son.wav',SR,np.int16(x*32767)); r=lambda a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('crête %.1f dB, échantillons au plafond : %d'%(20*np.log10(np.abs(x).max()),(np.abs(x)>.99).sum())); print('contact %.3f s | silence %.3f-%.3f'%(CONTACT,SIL,CONTACT)); [print('%-22s %.1f dB'%(n,r(a,b))) for n,a,b in(('touche 1',.25,.31),('entre touches',.42,.52),('inspiration',1.1,1.45),('souffle ralenti',1.65,2.3),('silence',SIL+.02,CONTACT-.002),('impact',CONTACT,CONTACT+.12),('crissement',quand(25.8),quand(25.8)+.14),('fin',3.6,3.95))]
