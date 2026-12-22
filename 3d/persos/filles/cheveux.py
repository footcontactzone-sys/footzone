"""Cheveux d'Inès (visage validé A) : racines irrégulières, petits cheveux fins, mèches devant l'oreille, queue-de-cheval bouclée et dense."""
import numpy as np,math
import coiffures as K
from coiffures import flux,effile,meches,sur,nor,unit,ligne,dirs
B=None
F=([-1.2,-.86,-.70,-.55,-.42,-.30,-.20,-.12,-.02,.10,.22,.29,.36,.46,.62,.85,1.2],[.745,.685,.60,.49,.37,.25,.12,.05,.12,.17,.10,-.03,-.20,-.33,-.43,-.50,-.53])
def onde(p):
    b=np.abs(np.abs(p)-np.pi); nuque=-.15*np.exp(-(b/.30)**2)+.05*np.exp(-((b-.62)/.20)**2)              # nuque : pointe douce au milieu, pas une coupe droite
    return nuque+.026*np.sin(17*p+.6)+.020*np.sin(41*p+1.9)+.016*np.sin(83*p+.4)
def densite(x,y,z):
    """racines peintes : bord dentelé, opacité qui monte doucement"""
    ss1=B.ss1; ph=np.arctan2(x,-y); L=np.interp(y,F[0],F[1])+onde(ph); e=z-L; av=np.maximum(ss1(-.45,-.70,y),ss1(.50,.80,y)); return np.clip((.62-.34*av)*ss1(-.02,.045,e)+(.38+.34*av)*ss1(.0,.16+.10*av,e),0,1)
def queue_ines(s,ch,n,I,rng,c):
    import queue_ines as Q0; T0=Q0.T0; L=[]; H=ch.mhair
    for i,p in dirs(1900,-.80):
        e=p[2]-ligne(p,F)-float(onde(math.atan2(p[0],-p[1])))+rng.normal(0,.012); d=np.linalg.norm(p-T0)
        if e<(.012 if -.5<p[1]<.55 else .012+abs(rng.normal(0,.05))) or d<.16: continue
        k=float(B.ss1(0,.34,e)); j=rng.normal(0,.05,3); P=flux(p,lambda q,t,j=j:unit(T0-q)+j,min(d,.75*rng.uniform(.8,1.1)),lambda t,k=k,i=i:.006+(.022+.022*(i%3)/2)*(k+.35*t)+.010*math.sin(t*3),14,-9,(.016,6,i)); w=(.016+.034*k)*rng.uniform(.8,1.2); L.append((P,effile(14,w*.62,.08,.35),effile(14,w,.10,.40),nor(P[7])))
    import queue_ines as Q_; Q_.B=B; O=[meches(L,H,n+'meches',I+2)]+Q_.queue(s,ch,n,I,c); G=[]
    # petits cheveux fins sur tout le tour : front, tempes, derrière l'oreille, nuque
    for i in range(300):
        ph=rng.uniform(-math.pi,math.pi); y=-math.cos(ph)*.98+.04; x=math.sin(ph)*.95; z=ligne([0,y],F)+float(onde(ph))
        if -.10<y<.24: continue                                                     # pas sur l'oreille
        p=sur([x,y,z-rng.uniform(.005,.055)]); T=unit(T0-p); lat=unit(np.cross(nor(p),T)); sg=rng.normal(0,.38); cr=rng.uniform(-.9,.9); av=y<-.55; l=rng.uniform(.14,.28)
        if (av and abs(x)<.16) or ((av or y>.5) and rng.uniform()<.5): continue
        if av: sg=np.sign(x)*rng.uniform(.5,1.5); p=sur([x,y,z+rng.uniform(-.03,.05)])          # au front : couchés vers les tempes, pas en frange
        P=flux(p,lambda q,t_,T=T,lat=lat,sg=sg,cr=cr:T+lat*(sg+cr*(t_-.4)),l,lambda t_:.006+.022*math.sin(t_*2.6),10); w=rng.uniform(.0050,.0085); G.append((P,effile(10,w*.7,.6,.2),effile(10,w,.6,.2),nor(P[4])))
    # une ou deux mèches souples devant l'oreille
    for sd in(-1,1):
        for z0,y0,lg,am,w0 in((.40,-.46,1.02,.085,.024),(.30,-.37,.66,.065,.017)):
            u=np.linspace(0,1,30); z=z0-lg*u; y=y0+am*np.sin(u*4.4+.2)+.05*u; x=s.cote(sd,y,z)
            for j in range(3): o=(j-1)*w0*.75; f=1-.16*j; k_=max(8,int(30*f)); q=np.stack([x+sd*(.014+.030*np.sin(u*math.pi*.9)+.004*j),y+o*(1-.75*u)+.012*np.sin(u*6+j*1.4)*u,z],1)[:k_]; v=np.linspace(0,1,k_); w=w0*np.clip(v*6+.30,0,1)*(1-.93*v**1.9); G.append((q,w*.55,w,np.array([sd*1.,-.3,0.])))
    mf=B.mat(n+'finsm',c['hc'],rough=.45,spec=.3); [setattr(q.inputs['Value'],'default_value',.5) for q in mf.node_tree.nodes if q.type=='OUTPUT_AOV']
    O.append(meches(G,mf,n+'fins',I,6)); O[-1].visible_shadow=False; return O
