"""Cheveux d'Inès (visage validé A) : racines irrégulières, petits cheveux fins, mèches devant l'oreille, queue-de-cheval bouclée et dense."""
import numpy as np,math
import coiffures as K
from coiffures import flux,effile,meches,sur,nor,unit,ligne,dirs
B=None
F=([-1.2,-.86,-.70,-.55,-.42,-.30,-.20,-.12,-.02,.10,.22,.29,.36,.46,.62,.85,1.2],[.745,.685,.60,.49,.37,.25,.12,.05,.12,.17,.10,-.03,-.20,-.33,-.43,-.50,-.53])
def onde(p): return .026*np.sin(17*p+.6)+.020*np.sin(41*p+1.9)+.016*np.sin(83*p+.4)
def densite(x,y,z):
    """racines peintes : bord dentelé, opacité qui monte doucement"""
    ss1=B.ss1; ph=np.arctan2(x,-y); L=np.interp(y,F[0],F[1])+onde(ph); e=z-L; av=ss1(-.45,-.70,y); return np.clip((.62-.34*av)*ss1(-.02,.045,e)+(.38+.34*av)*ss1(.0,.16+.10*av,e),0,1)
def queue_ines(s,ch,n,I,rng,c):
    T0=np.array([.03,.44,1.18]); L=[]; H=ch.mhair
    for i,p in dirs(1900,-.80):
        e=p[2]-ligne(p,F)-float(onde(math.atan2(p[0],-p[1])))+rng.normal(0,.012); d=np.linalg.norm(p-T0)
        if e<(.012 if p[1]>-.5 else .012+abs(rng.normal(0,.05))) or d<.16: continue
        k=float(B.ss1(0,.34,e)); j=rng.normal(0,.05,3); P=flux(p,lambda q,t,j=j:unit(T0-q)+j,min(d,.75*rng.uniform(.8,1.1)),lambda t,k=k,i=i:.006+(.022+.022*(i%3)/2)*(k+.35*t)+.010*math.sin(t*3),14,-9,(.016,6,i)); w=(.016+.034*k)*rng.uniform(.8,1.2); L.append((P,effile(14,w*.62,.08,.35),effile(14,w,.10,.40),nor(P[7])))
    O=[meches(L,H,n+'meches',I+2)]; ax=unit([.05,.22,.95]); a=unit(np.cross(ax,[0,1,0])); b=np.cross(ax,a); th=np.linspace(0,2*math.pi,25); O.append(B.tubes([(T0+ax*.05*q+np.outer(np.cos(th),a)*.150+np.outer(np.sin(th),b)*.150,.042) for q in(-.3,.7)],B.mat(n+'elastique',c.get('elastique','#16a34a'),rough=.6),n+'elastique',I+3,8,ax)); L=[]; G=[]
    t=np.linspace(0,1,34); m=np.sin(np.clip(t*1.8,0,1)*math.pi/2)
    def guide(q,l,am,fr,ph,ev): X=T0+ax*.08+np.outer(m*(1-.62*t**2),q*np.array([.44,.25,.21]))+np.outer(m,[.27,.44,.32])+np.outer(t**1.5*l,[.32,.14,-1.]); X[:,0]+=ev*q[0]*t+am*t**.8*np.sin(t*fr+ph); X[:,1]+=am*.9*t**.8*np.cos(t*fr*.9+ph); return X
    for q0,l0,w0 in(((.15,.1,0.),2.45,.22),((-.35,.0,.2),2.1,.15),((.55,.1,-.2),2.15,.15)): X=guide(np.array(q0),l0,.04,9.,.6,0.); w=w0*np.clip(t*6+.4,0,1)*(1-t**2.2)**.8+.004; L.append((X,w,w,np.array([1.,.1,.1])))
    for g in range(48):
        an=g*2.4; k=.30+.65*((g*11)%48)/47; q=np.array([math.cos(an),math.sin(an)*.9,.9*math.sin(an*1.7)])*k; X=guide(q,rng.uniform(2.05,2.65),rng.uniform(.045,.08),rng.uniform(8.,10.),g*.5,.10); n_=78; s_=np.linspace(0,1,n_); Q=np.stack([np.interp(s_,t,X[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a_=np.cross(T,[.2,1.,.1]); a_/=np.linalg.norm(a_,axis=1)[:,None]+1e-9; b_=np.cross(T,a_); th=(s_**1.1)*rng.uniform(3.4,4.8)*2*math.pi*(1 if g%2 else -1)+rng.uniform(0,6); N=a_*np.cos(th)[:,None]+b_*np.sin(th)[:,None]; r_=rng.uniform(.085,.115)*np.clip(s_*3.2,.05,1)*(1-.60*s_**2); w=rng.uniform(.078,.096)*np.clip(s_*9+.4,0,1)*(1-.93*s_**3.4); L.append((Q+N*r_[:,None],w*.45,w,N))
    O.append(meches(L,H,n+'queue',I,8)); O[-1].visible_shadow=False
    # petits cheveux fins sur tout le tour : front, tempes, derrière l'oreille, nuque
    for i in range(300):
        ph=rng.uniform(-math.pi,math.pi); y=-math.cos(ph)*.98+.04; x=math.sin(ph)*.95; z=ligne([0,y],F)+float(onde(ph))
        if -.10<y<.24: continue                                                     # pas sur l'oreille
        p=sur([x,y,z-rng.uniform(.005,.055)]); T=unit(T0-p); lat=unit(np.cross(nor(p),T)); sg=rng.normal(0,.38); cr=rng.uniform(-.9,.9); av=y<-.55; l=rng.uniform(.14,.28)
        if av and(rng.uniform()<.45 or abs(x)<.16): continue
        if av: sg=np.sign(x)*rng.uniform(.5,1.5); p=sur([x,y,z+rng.uniform(-.03,.05)])          # au front : couchés vers les tempes, pas en frange
        P=flux(p,lambda q,t_,T=T,lat=lat,sg=sg,cr=cr:T+lat*(sg+cr*(t_-.4)),l,lambda t_:.006+.022*math.sin(t_*2.6),10); w=rng.uniform(.0050,.0085); G.append((P,effile(10,w*.7,.6,.2),effile(10,w,.6,.2),nor(P[4])))
    # une ou deux mèches souples devant l'oreille
    for sd in(-1,1):
        for z0,y0,lg,am,w0 in((.40,-.46,1.02,.085,.024),(.30,-.37,.66,.065,.017)):
            u=np.linspace(0,1,30); z=z0-lg*u; y=y0+am*np.sin(u*4.4+.2)+.05*u; x=s.cote(sd,y,z)
            for j in range(3): o=(j-1)*w0*.75; f=1-.16*j; k_=max(8,int(30*f)); q=np.stack([x+sd*(.014+.030*np.sin(u*math.pi*.9)+.004*j),y+o*(1-.75*u)+.012*np.sin(u*6+j*1.4)*u,z],1)[:k_]; v=np.linspace(0,1,k_); w=w0*np.clip(v*6+.30,0,1)*(1-.93*v**1.9); G.append((q,w*.55,w,np.array([sd*1.,-.3,0.])))
    mf=B.mat(n+'finsm',c['hc'],rough=.45,spec=.3); [setattr(q.inputs['Value'],'default_value',.5) for q in mf.node_tree.nodes if q.type=='OUTPUT_AOV']
    O.append(meches(G,mf,n+'fins',I,6)); O[-1].visible_shadow=False; return O
