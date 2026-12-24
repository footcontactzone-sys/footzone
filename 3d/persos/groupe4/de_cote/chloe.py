"""Chloé : 28 ans, visage allongé et doux, yeux clairs, taches de rousseur, deux tresses blondes plaquées."""
from commun3 import *
F=([-1.2,-.90,-.78,-.62,-.46,-.32,-.20,-.10,.06,.22,.34,.50,.75,1.2],[.715,.685,.640,.530,.395,.265,.14,.07,.13,.11,-.05,-.28,-.44,-.52])
PERSO=dict(cle='chloe',nom='Chloé',age=28,taille=1.75,skin='#f0c4a6',lip='#c4666a',hc='#8a6233',blush=.55,hair='tresses_blondes',cou_z=-.16,seuil=1.,cou=.228,coup=.262,tete=(.915,.97,1.045),
    visage=dict(wx=(.10,.285,.435,.565,.690,.790,.842,.878,.896),joue=(.468,-.60,-.330,.285,.245,.225),menton=(0.,-.775,-1.030,.200,.112,.112),
        ex=.382,el=.388,hu=.098,hb=.076,tilt=.030,ir=.108,irc=('#4f8a78','#1d3f3c'),nez=dict(p=.026,l=.030,w=.90,r=.86,c=-.002,dos=.98),lz=-.684,lw=.198,lh=.046,lb=.066,lp=1.,sourire=.026,bz0=.232,bfin=.250,barc=.060,bep=.026,bx=(.175,.665),taches=46,encre='#0a0508',trait=1.24,monte=.004),
    type='maillot',top='#ff8fb1',topd='#23395b',pants='#23395b',shoe='#ffffff',sole='#23395b',sw='#23395b',lacets='#23395b',chaussettes='#ff8fb1',col='#23395b',ep_col=.070,
    carrure=dict(ep=.86,tx=.88,ta=.82,ha=1.0,ty=.92,br=.79,cu=.97,buste=.11),main=.92,pied=.95,racines=racines(F,.012,.55),longueurs=('tresses',),accessoires=[],decals=[],expression='contente')
def brin(P,r,n,rng,T):
    """tresse à trois brins, chaque brin fait de mèches fines"""
    u=np.linspace(0,1,len(P)); q=np.linspace(0,1,n); Q=np.stack([np.interp(q,u,np.asarray(P)[:,i]) for i in range(3)],1); D=np.gradient(Q,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]+1e-9; N=np.array([nor(p) for p in Q]); a=np.cross(D,N); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(a,D); lon=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum(); R=np.broadcast_to(np.asarray(r,float),(len(P),)); R=np.interp(q,u,R); w=lon/(R.mean()*5.4)*2*math.pi; O=[]
    for j in range(3):
        th=q*w+j*2*math.pi/3; c0=Q+a*(np.sin(th)*R*.62)[:,None]+b*(np.sin(2*th)*R*.34)[:,None]
        for m in range(5): f=(m-2)/2.; O.append((c0+a*(np.cos(th)*0+f*R*.30)[:,None]+b*((1-f*f)*R*.20)[:,None],R*.17,R*.21,b,(T[(j+m)%len(T)]*rng.uniform(.88,1.15))[None]*(.80+.35*np.cos(2*th))[:,None]))
    return O,Q
@K.coiffe
def tresses_blondes(s,ch,n,I,rng,c):
    """raie au milieu, cheveux tirés vers deux tresses plaquées qui descendent derrière les oreilles puis sur les épaules"""
    sourcils(s,'#8a6233',n) if hasattr(s,'brow') else None; L=[]; E_=[]; T=[lin(h) for h in('#b98a45','#dcb56a','#eccb86','#cda055')]; LI={}
    for sd in(-1,1):
        C=np.array([sur([sd*x,y,z]) for x,y,z in((.30,-.74,.76),(.46,-.42,.96),(.60,-.02,.92),(.72,.36,.66),(.72,.66,.22),(.60,.84,-.20),(.50,.86,-.52))]); from scipy.interpolate import CubicSpline as CS; q=np.linspace(0,6,60); X=CS(np.arange(7),C)(q); X=np.array([sur(p,.040) for p in X]); LI[sd]=X; t=np.linspace(0,1,46)[1:]; f=X[-1]; Y=np.stack([f[0]+sd*(.10*np.sin(t*1.6)+.02*np.sin(t*7)),f[1]-.55*B.ss1(.05,.62,t)-.04*np.sin(t*3),f[2]-1.95*t],1); P=np.vstack([X,Y])
        for _ in range(4): P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
        r=np.interp(np.linspace(0,1,len(P)),[0,.12,.45,.85,1],[.060,.105,.120,.090,.045]); o,q_=brin(P,r,300,rng,T); L+=o; E_.append(q_[286:292]); fin=q_[-1]
        for k in range(26): v=rng.normal(0,.035,3); t=np.linspace(0,1,8); L.append((q_[290]+v*.5+np.outer(t,A(v[0]*1.3,v[1]*1.3,-.24*rng.uniform(.7,1.2))),effile(8,.010,.8,.2),effile(8,.016,.8,.2),A(0,-1,0),T[k%4]))
    for i,p in dirs(1900,-.72):
        e=p[2]-ligne(p,F)
        if e<.006+abs(rng.normal(0,.02)): continue
        sd=1 if p[0]>0 else -1
        if abs(p[0])<.012: continue
        X=LI[sd]; d=np.linalg.norm(X-p,axis=1); j=int(np.argmin(d)); j=min(59,j+int(rng.integers(3,9))); D=np.linalg.norm(X[j]-p)
        if D<.07: continue
        k=float(B.ss1(0,.25,e)); P=flux(p,lambda q,t,g=X[j]:unit(g-q),D*1.02,lambda t,k=k,i=i:.006+(.012+.012*(i%3)/2)*k+.018*t,11,-9,(.010,7,i)); w=(.012+.014*k)*rng.uniform(.8,1.25); L.append((P,effile(11,w*.55,.4,.35),effile(11,w,.4,.40),nor(P[5]),T[i%4]*rng.uniform(.75,1.15)))
    G=[]
    for i in range(60):                                                            # petits cheveux échappés, fins
        sd=1 if i%2 else -1; y=-rng.uniform(.35,.92); x=sd*math.sqrt(max(.02,1-((y-.06)/1.02)**2))*.95; p=sur([x,y,ligne([0,y],F)+rng.uniform(-.03,.02)]); cr=rng.uniform(-.6,1.2); P=flux(p,lambda q,t,sd=sd,cr=cr:A(sd*.7,.4,-.7+cr*t),rng.uniform(.10,.24),lambda t:.006+.018*math.sin(t*2.8),10); w=.0055; G.append((P,effile(10,w*.7,.6,.2),effile(10,w,.6,.2),nor(P[4]),T[1]))
    return [dessous(s,n,I,(F[0],[h+.025 for h in F[1]]),'#8f682f',.010,.12),teintees(L,n+'tresses',I+2,rough=.42,spec=.45,M=5,fin=True),B.tubes([(a,.062) for a in E_],B.mat(n+'elast','#23395b',rough=.7),n+'elast',I+7,9),teintees(G,n+'fins',I+2,M=4,fin=True)]
