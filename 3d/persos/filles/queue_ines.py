"""Queue-de-cheval d'Inès : grosses mèches bouclées séparées. Chaque mèche porte un numéro (alpha de la couleur) : finition.py trace l'encre entre elles sous tous les angles."""
import numpy as np,math
from scipy.interpolate import CubicSpline
from coiffures import unit
B=None; T0=np.array([.10,.36,1.17]); AX=unit([.34,.24,.90]); ID0,DID=.80,.01
def norm(v): return v/(np.linalg.norm(v,axis=1)[:,None]+1e-9)
def queue(s,ch,n,I,c):
    r=np.random.default_rng(77); K=np.array([T0+AX*.02,T0+AX*.24,[.52,.74,1.42],[.88,1.08,1.06],[1.03,1.24,.40],[1.03,1.27,-.30],[.99,1.24,-.95],[.96,1.18,-1.50]]); u0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]; L0=u0[-1]; C=CubicSpline(u0/L0,K); V=[];F=[];col=[];k=0; hc=B.lin(c['hc']); M=16
    def tube(P,w,plat,lab,ph,strie=.30,ton=1.):
        nonlocal k
        N=len(P); T=norm(np.gradient(P,axis=0)); e=norm(np.cross(T,[.25,1.,.15])); f=np.cross(T,e); a=np.arange(M)/M*2*np.pi; v=P[:,None]+e[:,None]*(np.cos(a)[None,:,None]*w[:,None,None])+f[:,None]*(np.sin(a)[None,:,None]*(w*plat)[:,None,None]); V.append(v.reshape(-1,3)); F.extend([tuple(i+k for i in g) for g in B.tube_faces(N,M)]); k+=N*M
        q=1+strie*np.cos(4*a[None]+ph+np.linspace(0,7,N)[:,None]); cc=hc[None,None]*q[...,None]*ton; col.append(np.concatenate([cc,np.full((N,M,1),ID0+DID*lab)],-1).reshape(-1,4))
    u=np.linspace(0,.80,40); tube(C(u),.21*np.clip(u*7+.35,0,1)*(1-(u/.82)**4)+.01,1.,0,0.,.15)                                     # coeur : on ne voit jamais au travers
    nl=18; GR=[.150,.074,.112,.060,.138,.086,.052,.126,.070,.100,.095,.055,.120,.065,.085,.045,.058,.050]; TON=[1.18,.74,.96,1.42,.84,1.24,.68,1.06,1.34,.80,.70,1.1,.78,1.3,.9,1.48,.72,1.3]       # tailles et tons de brun différents d'une mèche à l'autre
    for g in range(nl):
        ext=g<10 or g>=15; ph=g*2*np.pi/10 if g<10 else g*2*np.pi/5+.4 if g<15 else (g-15)*2.1+.7; rho=1. if g<10 else .45 if g<15 else 1.12; fin=r.uniform(.78,1.) if ext else r.uniform(.92,1.); N=130; t=np.linspace(0,1,N); uu=t*fin; P=C(uu); T=norm(C(uu,1)); e=norm(np.cross(T,[0,1.,.12])); f=np.cross(T,e); R=np.interp(uu,[0,.10,.32,.65,1.],[.045,.13,.29,.29,.25])*rho; X=P+e*(np.cos(ph)*R)[:,None]+f*(np.sin(ph)*R*.85)[:,None]
        T=norm(np.gradient(X,axis=0)); e=norm(np.cross(T,[.3,1.,.2])); f=np.cross(T,e); th=t**1.05*r.uniform(3.7,4.6)*2*np.pi*(1 if g%2 else -1)+r.uniform(0,6); h=.128*np.clip((t-.05)*4,0,1)*(1+.25*t**4); X=X+e*(np.cos(th)*h)[:,None]+f*(np.sin(th)*h)[:,None]
        w=GR[g]*np.clip(t*5+.42,0,1)*(1-.62*np.clip((t-.15)/.85,0,1)**1.15)*np.clip(1-t**5,0,1)**.9+.004; tube(X,w,.74,(g+1)%19,r.uniform(0,6),.34,TON[g])      # s'affine jusqu'à la pointe
    o=B.obj(n+'queue',np.vstack(V),F,B.mat(n+'queuem',vcol=True,rough=.42,spec=.5),I,np.vstack(col)); o.visible_shadow=False; O=[o]
    a=unit(np.cross(AX,[0,1,0])); b=np.cross(AX,a); th=np.linspace(0,2*np.pi,33); el=B.mat(n+'elastique',c.get('elastique','#facc15'),rough=.6); O.append(B.tubes([(T0+AX*(.07+.085*j)+np.outer(np.cos(th),a)*(.150+.012*j)+np.outer(np.sin(th),b)*(.150+.012*j),.054) for j in(0,1)],el,n+'elastique',I+5,10,AX)); return O
