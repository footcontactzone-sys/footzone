"""Coiffures des nouveaux persos (repère de la tête : x côté, -y devant, z haut ; crâne = ellipsoïde C0,R). Les bords rétrécissent toujours vers le dégradé : pas de plaque."""
import numpy as np,math
B=None; COIFFES={}
C0=np.array([0,.06,.12]); R=np.array([.95,1.02,1.03]); OR=math.pi*(3-5**.5)
def init(b): global B; B=b
def coiffe(f): COIFFES[f.__name__]=f; return f
unit=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
def sur(p,h=0.): q=(np.asarray(p,float)-C0)/R; return C0+R*(1+h)*unit(q)
def nor(p): return unit((np.asarray(p,float)-C0)/R**2)
def rayon(p): return np.linalg.norm((np.asarray(p,float)-C0)/R)
def dirs(n,zmin=-1.):
    for i in range(n): z=1-(i+.5)/n*(1-zmin); r=math.sqrt(max(0,1-z*z)); yield i,C0+R*np.array([r*math.cos(i*OR),r*math.sin(i*OR),z])
def ligne(p,F): return float(np.interp(p[1],F[0],F[1]))                       # hauteur du bord des cheveux selon la profondeur
def ruban(P,r1,r2,M,N):
    """ruban dont la face plate suit la normale N, point par point"""
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; n=N-T*(N*T).sum(1)[:,None]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; b=np.cross(T,n); a=np.arange(M)/M*2*np.pi; return (P[:,None]+n[:,None]*(np.cos(a)[None,:,None]*r1[:,None,None])+b[:,None]*(np.sin(a)[None,:,None]*r2[:,None,None])).reshape(-1,3)
def meches(L,m,nom,idx,M=8):
    """L = [(points, épaisseur, largeur, normale)] : mèches plates effilées"""
    V=[];F=[];k=0
    for P,r1,r2,ref in L: v=B.sweep(P,r1,r2,M,ref) if np.ndim(ref)==1 else ruban(P,r1,r2,M,ref); V.append(v); F+=[tuple(i+k for i in q) for q in B.tube_faces(len(P),M)]; k+=len(v)
    return B.obj(nom,np.vstack(V),F,m,idx)
def flux(p,flot,L,lift,n=18,zf=-9.,ondes=(0,0,0)):
    """une mèche : part du crâne en p, suit flot(p,t), à hauteur lift(t) ; sous zf elle pend"""
    p=sur(p,lift(0)); P=[p]; ds=L/(n-1); a,fr,ph=ondes
    for i in range(1,n):
        t=i/(n-1); T=np.asarray(flot(p,t),float); N=nor(p)
        if p[2]>zf: T=T-N*(T@N); q=sur(p+unit(T)*ds,lift(t))
        else:
            q=p+unit(T*np.array([.35,.35,1])+np.array([0,0,-1.2]))*ds
            if rayon(q)<1+lift(t): q=sur(q,lift(t))
        P.append(q); p=q
    P=np.array(P)
    if a: t=np.linspace(0,1,n); T=np.gradient(P,axis=0); s_=np.cross(T,[nor(q) for q in P]); s_/=np.linalg.norm(s_,axis=1)[:,None]+1e-9; P=P+s_*(a*t*np.sin(t*fr+ph))[:,None]
    return P
def effile(n,r,deb=.45,fin=.12,haut=.45): t=np.linspace(0,1,n); return r*np.where(t<haut,deb+(1-deb)*np.sin(t/haut*np.pi/2),fin+(1-fin)*np.cos((t-haut)/(1-haut)*np.pi/2)**.8)
def boucle(C,rng,Rr,ep,l,tours=(1.5,2.4),n=22,axe=.55):
    dr=unit(np.asarray(C)-C0); ax=unit(dr+rng.normal(0,axe,3)); u=unit(np.cross(ax,[0,0,1.01])); w=np.cross(ax,u); T=np.linspace(0,rng.uniform(*tours)*2*math.pi,n)+rng.uniform(0,6)
    s=(T-T[0])/(T[-1]-T[0]); return np.asarray(C)+np.outer(np.cos(T)*Rr*(1-.25*s),u)+np.outer(np.sin(T)*Rr*(1-.25*s),w)+np.outer((s-.3)*l,ax),ep*np.clip(np.minimum(np.linspace(0,5,n),np.linspace(5,0,n)),.35,1)
def anglaise(P,r,ep,tours,ph=0,n=None):
    """boucle en ressort le long d'une ligne P"""
    n=n or int(12*tours)+4; u=np.linspace(0,1,len(P)); s=np.linspace(0,1,n); Q=np.stack([np.interp(s,u,np.asarray(P)[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; a=np.cross(T,[.31,.2,.93]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(T,a); th=s*tours*2*math.pi+ph; rr=r*np.clip(np.minimum(s*5+.25,(1-s)*3.5+.35),0,1)
    return Q+a*(np.cos(th)*rr)[:,None]+b*(np.sin(th)*rr)[:,None],ep*np.clip(np.minimum(s*8+.4,(1-s)*7+.25),0,1)
def calotte(s,n,I,F,h=.03,fin=.22):
    """base sous les mèches ; son épaisseur tombe à zéro au bord : elle se pose sur la peau sans marche"""
    q=B.grid((-1.2,-1.25,-1.0),(1.2,1.4,1.6),.032); Q=q[0]; e=Q[...,2]-np.interp(Q[...,1],F[0],F[1]).astype(np.float32); return B.obj(n+'cap',*B.mesh(np.maximum(B.ell(Q,C0,R*1.002)-h*B.ss1(-.02,fin,e),-e),q[1],.032),s.ch.mhair,I+2)
def afro_court(s,n,I,rng,F,nb,h,Rr,ep,bord=.30,zmin=-.2):
    """petites boucles serrées ; F = bord (y -> z) ; tout rétrécit à l'approche du bord"""
    L=[]
    for i,p in dirs(nb,zmin):
        e=p[2]-ligne(p,F)
        if e<-.05: continue
        k=float(B.ss1(-.05,bord,e)); av=float(B.ss1(-.55,-.80,p[1])); k=max(k*.95,av*.62*(e>.015))+.05
        if rng.uniform()>k**.35 or(av>.3 and e<.015): continue
        C=sur(p,h*k*rng.uniform(.75,1.15)-.012*(1-k)); L.append(boucle(C,rng,Rr*(.45+.55*k),ep*(.45+.55*k),.05*k,(1.1,1.7),13,.5))
    return B.tubes(L,s.ch.mhair,n+'curls',I+2,6,(.13,.31,.94))
# ================================================================= groupe 1
@coiffe
def americain(s,ch,n,I,rng,c):
    """dégradé américain : dessus court et texturé, contours nets, côtés qui fondent de la tempe à l'oreille"""
    F=([-1.2,-.80,-.55,.2,.75,1.2],[.62,.62,.62,.58,.42,.34]); return [afro_court(s,n,I,rng,F,1500,.105,.050,.021,.34)]
@coiffe
def espagnol(s,ch,n,I,rng,c):
    """dégradé espagnol : dessus texturé coiffé vers l'avant, tempes fondues, nuque gardée plus longue"""
    L=[]; F=([-1.2,-.7,-.5,.1,.45,.8,1.2],[.66,.62,.56,.48,.22,-.22,-.40])
    for i,p in dirs(860,-.55):
        e=p[2]-ligne(p,F)-.55*abs(p[0])*float(B.ss1(.35,.80,p[1])); y=p[1]; av=float(B.ss1(.72,.20,y))                       # av : 1 devant (coiffé vers l'avant), 0 derrière (descend vers la nuque), passage doux à l'épi
        if e<0: continue
        k=float(B.ss1(-.02,.30+.38*(1-av),e)); j=rng.normal(0,.20,3)
        if av>.5 and e<.10 and rng.uniform()<.4: continue
        if av<.6 and rng.uniform()>.30+.75*k: continue
        LL=((.28+.36*k)*av+(.16+.34*k)*(1-av))*rng.uniform(.8,1.2); fl=lambda q,t,j=j,av=av:np.array([.10*np.sign(q[0])*av-.35*q[0]*(1-av)+j[0],-1.*av+.25*(1-av)+j[1]*.3,-.15*av-1.*(1-av)]); h=(.030+.115*k*av+.050*k*(1-av))*rng.uniform(.75,1.2); P=flux(p,fl,LL,lambda t,h=h:.010+h*math.sin(min(1,t*1.2+.14)*math.pi*.82),13,.30 if av>.5 else -9,(.05,5,rng.uniform(0,6)))
        w=(.026+.056*k)*rng.uniform(.85,1.15); L.append((P,effile(13,w*.55),effile(13,w),nor(P[6])))
    return [meches(L,ch.mhair,n+'meches',I+2)]
@coiffe
def queue_bouclee(s,ch,n,I,rng,c):
    """cheveux tirés en arrière ; racines irrégulières qui se fondent dans la peau, petits cheveux au front ; queue haute et bouclée, visible de face"""
    F=([-1.2,-.84,-.62,-.42,-.20,.10,.35,.7,1.2],[.70,.66,.56,.42,.25,.32,.09,-.24,-.33]); F=([-1.2,-.84,-.66,-.50,-.34,-.20,-.10,.06,.22,.36,.60,.85,1.2],[.68,.63,.57,.47,.33,.14,.04,.13,.13,-.10,-.40,-.54,-.58]) if 'visage' in c else F; T0=np.array([.03,.44,1.18]); L=[]
    for i,p in dirs(1150 if 'visage' not in c else 1500,-.62 if 'visage' not in c else -.85):
        e=p[2]-ligne(p,F)+rng.normal(0,.035); d=np.linalg.norm(p-T0)
        if e<((.12 if -.80<p[1]<.34 else .03) if 'visage' not in c else .065) or d<.16: continue
        k=float(B.ss1(0,.34,e)); j=rng.normal(0,.05,3); P=flux(p,lambda q,t,j=j:unit(T0-q)+j,min(d,.75*rng.uniform(.8,1.1)),lambda t,k=k,i=i:.010+(.022+.022*(i%3)/2)*(k+.35*t)+.010*math.sin(t*3),14,-9,(.016,6,i)); w=(.020+.030*k)*rng.uniform(.8,1.2); L.append((P,effile(14,w*.62,.10,.35),effile(14,w,.12,.40),nor(P[7])))
    O=[meches(L,ch.mhair,n+'meches',I+2)]; ax=unit([.05,.22,.95]); a=unit(np.cross(ax,[0,1,0])); b=np.cross(ax,a); th=np.linspace(0,2*math.pi,25); O.append(B.tubes([(T0+ax*.05*q+np.outer(np.cos(th),a)*.150+np.outer(np.sin(th),b)*.150,.042) for q in(-.3,.7)],B.mat(n+'elastique',c.get('elastique','#16a34a'),rough=.6),n+'elastique',I+3,8,ax)); L=[]
    G=[];t=np.linspace(0,1,34)                                                     # queue : 13 grosses mèches souples en S, chacune torsadée et effilée jusqu'à une pointe fine
    m=np.sin(np.clip(t*1.8,0,1)*math.pi/2)
    def guide(q,l,am,fr,ph,ev): X=T0+ax*.08+np.outer(m,q*np.array([.50,.25,.22])+np.array([.27,.44,.32]))+np.outer(t**1.5*l,[.34,.14,-1.]); X[:,0]+=ev*q[0]*t+am*t**.8*np.sin(t*fr+ph); X[:,1]+=am*.9*t**.8*np.cos(t*fr*.9+ph); return X
    X=guide(np.array([.15,.1,0.]),1.7,.05,10.,.6,0.); w=.17*np.clip(t*6+.4,0,1)*(1-t**1.6)**.8+.004; L.append((X,w,w,np.array([1.,.1,.1])))      # coeur de la queue : on ne voit pas au travers
    for g in range(38):                                                            # belles boucles souples : rubans enroulés autour d'une ligne en S, de plus en plus fins
        an=g*2.4; k=.35+.65*((g*11)%38)/37; q=np.array([math.cos(an),math.sin(an)*.9,.9*math.sin(an*1.7)])*k; X=guide(q,rng.uniform(1.9,2.95),rng.uniform(.05,.09),rng.uniform(8.,10.),g*.5,.16); n_=78; s_=np.linspace(0,1,n_); Q=np.stack([np.interp(s_,t,X[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a_=np.cross(T,[.2,1.,.1]); a_/=np.linalg.norm(a_,axis=1)[:,None]+1e-9; b_=np.cross(T,a_); th=(s_**1.1)*rng.uniform(3.6,5.0)*2*math.pi*(1 if g%2 else -1)+rng.uniform(0,6); N=a_*np.cos(th)[:,None]+b_*np.sin(th)[:,None]; r_=rng.uniform(.085,.115)*np.clip(s_*3.2,.05,1)*(1-.55*s_**2); Y_=Q+N*r_[:,None]; w=rng.uniform(.076,.094)*np.clip(s_*9+.4,0,1)*(1-.93*s_**3.6); c1=int(n_*rng.uniform(.84,.91)); L.append((Y_[:c1],w[:c1]*.42,w[:c1],N[:c1])); G.append((Y_[c1-2:],w[c1-2:]*.42,w[c1-2:],N[c1-2:]))     # le bout n'a pas de contour d'encre : pointe douce
    for i in range(6): q=rng.normal(0,1,3); q/=np.linalg.norm(q); X=guide(q*1.05,rng.uniform(1.6,2.6),rng.uniform(.07,.11),rng.uniform(9,12),rng.uniform(0,6),.16); w=.011*(1-.9*t**2); G.append((X,w,w,np.array([1.,.1,.1])))
    for i in range(26): x=rng.uniform(-.46,.46); p=sur([x,.93,ligne([0,.95],F)-.10+rng.uniform(-.05,.05)]); G.append((flux(p,lambda q,t_:np.array([-.4*q[0],.1,1.]),.16,lambda t_:.010+.012*math.sin(t_*3),8),np.full(8,.007),np.full(8,.009),nor(p)))      # nuque : cheveux relevés, pas de dégradé
    O.append(meches(L,ch.mhair,n+'queue',I if 'visage' in c else I+2,8)); O[-1].visible_shadow=False; O.append(meches(G,ch.mhair,n+'folles',I,5)); O[-1].visible_shadow=False; L=[]
    for i in range(34):                                                            # petits cheveux du front et des tempes : fins, courts, tous différents
        x=rng.uniform(-.64,.64); y=-math.sqrt(max(.05,1-(x/.95)**2))*.93; p=sur([x,y,ligne([0,y],F)-rng.uniform(.0,.05)-.05*ax_(x)]); l=rng.uniform(.10,.22); sg=np.sign(x+rng.normal(0,.25)); cr=rng.uniform(-1.2,1.2); P=flux(p,lambda q,t,sg=sg,cr=cr:np.array([sg*(.9-.6*t),.2,.55+cr*(t-.35)]),l,lambda t:.012+.022*math.sin(t*3),10); L.append((P,effile(10,.0065,.7,.15),effile(10,.0085,.7,.15),nor(P[4])))
    O.append(meches(L,ch.mhair,n+'duvet',I,5)); L=[]
    for sd in(-1,1): p=np.array([sd*.884,-.40,.345]); u=np.linspace(0,1,9); L.append(anglaise(p+np.stack([sd*(.03*np.sin(u*2.6)),-.02*u-.060*np.sin(u*4.6),-.56*u+.03],1),.006,.0110,1.,sd)) if 0 else L.append(anglaise(p+np.stack([sd*(.055*np.sin(u*2.6)),-.08*u,-.60*u],1),.050,.017,2.6,sd))
    if 'visage' in c:                                                              # nouveau visage : quelques vraies mèches souples qui encadrent, ou rien
        L=[]
        for sd in(-1,1):
            for j in range(c.get('encadre',0)):
                u=np.linspace(0,1,40); lg=c.get('encadre_l',1.15)*(1-.16*j); x=.80-.030*j+.13*np.sin(u*2.6)-.05*u; y=-.60+.10*j-.05*np.sin(u*2.2); X=np.stack([sd*x,y+.02*np.sin(u*7+j),.50-.05*j-lg*u],1); w_=c.get('encadre_o',.02)*u**.6; X[:,0]+=sd*w_*np.sin(u*(11+1.5*j)+j*1.7); X[:,1]+=w_*np.cos(u*(11+1.5*j)+j*1.7)*.8; w=.034*np.clip(u*7+.25,0,1)*(1-.93*u**2.6); L.append((X,w*.6,w,np.array([sd*1.,-.5,0.])))
        return O+([meches(L,ch.mhair,n+'encadre',I+2,8)] if L else [])
    return O+[B.tubes(L,ch.mhair,n+'curls2',I,6,(.13,.31,.94))]
def ax_(x): return max(0.,abs(x)-.45)/.35
@coiffe
def texture_taper(s,ch,n,I,rng,c):
    """dessus texturé et volumineux, mèches souples en désordre ; taper bas : tempe et nuque fondues, le volume déborde au-dessus de l'oreille"""
    F=([-1.2,-.85,-.55,-.30,.05,.30,.60,.90,1.2],[.74,.70,.60,.55,.53,.45,.20,.04,-.02]); L=[]; E0=np.array([.12,.42,1.1])                     # E0 : épi décalé
    for i,p in dirs(820,-.40):
        e=p[2]-ligne(p,F)
        if e<0: continue
        k=float(B.ss1(-.02,.36,e)); av=float(B.ss1(-.15,-.70,p[1])); ar=float(B.ss1(.35,.85,p[1])); j=rng.normal(0,.42,3); haut=float(B.ss1(.45,1.0,p[2])); d=unit(p-E0); sg=1 if p[0]>-.18 else -1
        fl=lambda q,t,d=d,j=j,av=av,ar=ar,sg=sg:np.array([d[0]*(1-av)+.75*sg*av,d[1]*(1-av)-.62*av*(1-t),-.15-.55*t*(1-av)-.7*ar])+j*(1-.35*t)
        LL=(.20+.22*k+.24*haut-.06*ar)*rng.uniform(.75,1.2); h=(.030+(.13+.17*haut+.05*av)*k*(1-.25*ar))*rng.uniform(.6,1.25); P=flux(p,fl,LL,lambda t,h=h:.012+h*math.sin(min(1,t*1.05+.12)*math.pi*.72),16,-9,((.025+.050*k)*rng.uniform(.6,1.2)*(1-.4*av),rng.uniform(5,8.),rng.uniform(0,6)))
        w=(.018+.036*k)*rng.uniform(.75,1.2); P[:,2]=np.maximum(P[:,2],np.where(P[:,1]<-.35,.40,-9)); L.append((P,effile(16,w*.6,.45,.10,.4),effile(16,w,.45,.10,.4),nor(P[7])))
    return [meches(L,ch.mhair,n+'meches',I+2)]
@coiffe
def boucles_souples(s,ch,n,I,rng,c):
    """grandes boucles souples qui tombent un peu sur le front, taper bas aux tempes et à la nuque"""
    F=([-1.2,-.8,-.52,-.35,.10,.45,.8,1.2],[.62,.60,.50,.36,.34,.22,-.04,-.14]); L=[]
    for i,p in dirs(330,-.45):
        e=p[2]-ligne(p,F)
        if e<0: continue
        k=float(B.ss1(-.02,.42,e)); C=sur(p,.03+.15*k*rng.uniform(.75,1.25)); Rr=(.060+.085*k)*rng.uniform(.85,1.2); L.append(boucle(C,rng,Rr,.020+.024*k,.10+.12*k,(1.3,2.2),24,.45))
    for i in range(17):                                                            # mèches bouclées du front, longueurs différentes
        x=-.66+1.32*i/16+rng.uniform(-.03,.03); l=rng.uniform(.42,.72)*(1-.25*abs(x)); p=sur([x,-.80+.30*x*x,.86],.19); t=np.linspace(0,1,9); X=p+np.outer(t,[rng.uniform(-.08,.08),-.10,0])+np.outer(t**1.25*l,[0,-.12,-1.]); L.append(anglaise(X,rng.uniform(.055,.080),.034,rng.uniform(1.5,2.3),rng.uniform(0,6)))
    return [B.tubes(L,ch.mhair,n+'curls',I+2,7,(.13,.31,.94))]
@coiffe
def rideau(s,ch,n,I,rng,c):
    """mèches au milieu : raie centrale, deux rideaux qui s'ouvrent sur le front, dessus des oreilles couvert"""
    F=([-1.2,-.80,-.5,-.25,.2,.6,1.2],[.70,.64,.44,.26,.30,-.22,-.42]); L=[]
    for sd in(-1,1):
        for r_,(nb,dl) in enumerate(((30,0.),(26,-.05))):
            for i in range(nb):
                y=-.86+1.72*(i+.5*r_)/(nb-1); q=(y-C0[1])/R[1]; z=C0[2]+R[2]*math.sqrt(max(.02,1-q*q)); p=np.array([sd*(.025+.16*r_),y,z]); av=float(B.ss1(-.45,-.80,y)); ar=float(B.ss1(.35,.85,y)); j=rng.normal(0,.05,3)
                LL=(1.16-.10*av+.12*ar)*rng.uniform(.92,1.04)+dl-.13*r_; h=.055+.10*av+.03*(1-ar); fl=lambda q,t,sd=sd,av=av,ar=ar,j=j:np.array([sd*(1.-.95*ar-.10*av*t)+j[0],(-.62*av*(1-t*1.5)+.55*ar)+j[1]+.10*(1-av),-.25-.55*t]); P=flux(p,fl,LL,lambda t,h=h:.012+h*math.sin(min(1.,t*1.15+.10)*math.pi*.80),20,.34,(.035,4.5,rng.uniform(0,6)))
                w=(.085-.012*r_)*rng.uniform(.9,1.12); L.append((P,effile(20,w*.42,.5,.10,.4),effile(20,w,.5,.12,.4),nor(P[9])))
    for i,p in dirs(300,-.62):                                                     # côtés et nuque : couche courte en dessous
        e=p[2]-ligne(p,F)
        if e<0 or p[1]<-.30 or p[2]>.62: continue
        k=float(B.ss1(0,.3,e)); P=flux(p,lambda q,t:np.array([0,.45 if q[1]<.6 else 0,-1.]),.26+.16*k,lambda t,k=k:.010+.040*k,10); w=.040+.022*k; L.append((P,effile(10,w*.5),effile(10,w),nor(P[5])))
    return [meches(L,ch.mhair,n+'meches',I+2)]
# ================================================================= groupes 2 à 4 : volumes pour les silhouettes (détails faits après validation)
def tombe(s,ch,n,I,rng,F,nb,LL,h,flot,w=.075,zf=.2,nn=16,zmin=-.62,garde=lambda p:True):
    L=[]
    for i,p in dirs(nb,zmin):
        e=p[2]-ligne(p,F)
        if e<0 or not garde(p): continue
        k=float(B.ss1(-.02,.3,e)); j=rng.normal(0,.12,3); P=flux(p,lambda q,t,j=j:np.asarray(flot(q,t))+j,LL(p)*rng.uniform(.85,1.12),lambda t,k=k:.012+h*k*math.sin(min(1,t*1.1+.15)*math.pi*.8),nn,zf,(.04,5,i)); W=w*(.6+.4*k); L.append((P,effile(nn,W*.5),effile(nn,W),nor(P[nn//2])))
    return meches(L,ch.mhair,n+'meches',I+2)
@coiffe
def mulet(s,ch,n,I,rng,c): return [tombe(s,ch,n,I,rng,([-1.2,-.8,-.5,.2,.5,.8,1.2],[.66,.62,.52,.50,.0,-.35,-.45]),420,lambda p:.42 if p[1]<.3 else 1.05,.15,lambda q,t:(0,-1,-.1) if q[1]<.25 else (-.1*q[0],.35,-1.),.08,-.1)]
@coiffe
def frange(s,ch,n,I,rng,c): return [tombe(s,ch,n,I,rng,([-1.2,-.8,-.5,.2,.8,1.2],[.72,.62,.46,.42,.18,.05]),440,lambda p:.62 if p[1]<.35 else .35,.13,lambda q,t:(.05,-1,-.35) if q[1]<.3 else (0,.2,-1.),.08,.62)]
@coiffe
def waves(s,ch,n,I,rng,c):
    F=([-1.2,-.80,-.55,.2,.75,1.2],[.62,.62,.60,.50,.30,.2]); L=[]
    for r in np.linspace(.12,1.45,12):
        a=np.linspace(0,2*math.pi,90); T=unit([0,.35,1.]); u=np.array([1.,0,0]); v=np.cross(T,u); P=np.array([C0+R*1.02*unit(math.cos(r)*T+math.sin(r)*(math.cos(t)*u+math.sin(t)*v)) for t in a]); ok=np.array([p[2]>ligne(p,F) for p in P]); g=np.where(ok,.040,.002); L.append((P,g))
    return [calotte(s,n,I,F,.015),B.tubes(L,ch.mhair,n+'braids',I+2,6,(.1,.2,.95))]
@coiffe
def locks(s,ch,n,I,rng,c):
    L=[]
    for i,p in dirs(120,.42):
        P=flux(p,lambda q,t:(q[0]*1.1+rng.normal(0,.05),(q[1]-.05)*1.0,-.4-t),rng.uniform(1.05,1.45) if p[1]>-.45 else rng.uniform(.55,.8),lambda t:.05+.10*math.sin(min(1,t*1.3+.1)*math.pi*.75),22,.55); t=np.linspace(0,1,22); L.append((P,.062*(1+.10*np.sin(t*40+i))*np.clip((1-t)*9+.3,0,1)))
    return [B.tubes(L,ch.mhair,n+'braids',I+2,7,(.2,.3,.9))]
@coiffe
def boucles_hautes(s,ch,n,I,rng,c):
    F=([-1.2,-.8,-.5,.2,.7,1.2],[.66,.62,.60,.58,.42,.3]); L=[]
    for i,p in dirs(420,0.):
        e=p[2]-ligne(p,F)
        if e<0: continue
        k=float(B.ss1(-.02,.35,e))
        for q in range(2): L.append(boucle(sur(p,.03+k*(.16+.20*q)*rng.uniform(.8,1.2))+np.array([0,0,.10*k*q]),rng,.07+.06*k,.034,.15))
    return [B.tubes(L,ch.mhair,n+'curls',I+2,6,(.13,.31,.94))]
@coiffe
def longues_tresses(s,ch,n,I,rng,c):
    F=([-1.2,-.84,-.62,-.42,-.2,.1,.35,.7,1.2],[.70,.64,.56,.40,.24,.3,.02,-.36,-.48]); L=[]
    for i,p in dirs(210,-.45):
        if p[2]<ligne(p,F): continue
        D=np.array([p[0]*.42,1.06,.05]); l1=np.linalg.norm(D-p); P=flux(p,lambda q,t:D-q,l1,lambda t:.03+.04*t,12); bas=rng.uniform(3.4,4.1); t=np.linspace(0,1,34)[1:]; Q=P[-1]+np.stack([p[0]*.28*np.sin(t*2.2),.26*np.sin(np.clip(t*2,0,1)*math.pi/2),-bas*t],1); X=np.vstack([P,Q]); u=np.linspace(0,1,len(X)); L.append((X,.046*(1+.16*np.sin(u*150))*np.clip((1-u)*12+.3,0,1)))
    return [B.tubes(L,ch.mhair,n+'braids',I+2,6,(.95,.2,.1))]
@coiffe
def boucles_front(s,ch,n,I,rng,c):
    O=boucles_souples(s,ch,n,I,rng,c); L=[]
    for i in range(22): x=-.6+1.2*i/21; X=sur([x,-.85,.75],.20)+np.outer(np.linspace(0,1,8),[0,-.06,-.52*rng.uniform(.7,1.1)]); L.append(anglaise(X,.075,.036,2,i))
    return O+[B.tubes(L,ch.mhair,n+'curls2',I+2,6,(.13,.31,.94))]
@coiffe
def rase(s,ch,n,I,rng,c): return []
@coiffe
def wolf(s,ch,n,I,rng,c): return [tombe(s,ch,n,I,rng,([-1.2,-.84,-.6,-.4,-.2,.1,.35,.7,1.2],[.70,.64,.54,.36,.2,.28,.0,-.36,-.48]),520,lambda p:(.72 if p[1]<-.2 else 1.0) if p[2]>.55 else 1.05,.20,lambda q,t:(q[0]*1.3,-.6 if q[1]<-.2 else .5,-.6),.085,.25)]
def tresse(P,r,n=60):
    """vraie tresse à trois brins le long de P"""
    u=np.linspace(0,1,len(P)); s=np.linspace(0,1,n); Q=np.stack([np.interp(s,u,np.asarray(P)[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a=np.cross(T,[0,-1,.02]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(T,a); O=[]; L=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum(); w=L/(r*7)*2*math.pi; k=np.clip((1-s)*9+.35,0,1)
    for j in range(3): th=s*w+j*2*math.pi/3; O.append((Q+a*(np.sin(th)*r*k)[:,None]+b*(np.sin(2*th)*r*.5*k)[:,None],r*.62*k))
    return O
@coiffe
def deux_tresses(s,ch,n,I,rng,c):
    F=([-1.2,-.84,-.62,-.42,-.2,.1,.35,.7,1.2],[.70,.64,.56,.40,.24,.3,.02,-.36,-.48]); L=[]
    for sd in(-1,1):
        th=np.linspace(-.95,1.75,26); P=[sur([sd*.42*(1+.25*math.cos(t)),C0[1]+math.sin(t),C0[2]+math.cos(t)],.03) for t in th]; l=2.1; t=np.linspace(0,1,22)[1:]; P=np.vstack([P,P[-1]+np.stack([sd*.22*np.sin(t*1.6),.16*np.sin(np.clip(t*2,0,1)*1.57),-l*t],1)]); L+=tresse(P,.090,170)
    return [calotte(s,n,I,F,.03),B.tubes(L,ch.mhair,n+'braids',I+2,8,(.95,.2,.1))]
@coiffe
def afro_puff(s,ch,n,I,rng,c):
    F=([-1.2,-.84,-.62,-.42,-.2,.1,.35,.7,1.2],[.70,.64,.56,.40,.24,.3,.02,-.36,-.48]); C=np.array([0,.62,1.42]); L=[]
    for i,p in dirs(560,-1): q=C+(p-C0)/R*np.array([.72,.66,.60])*rng.uniform(.9,1.04); L.append(boucle(q,rng,.075,.034,.1,(1.1,1.8),14))
    return [calotte(s,n,I,F,.03),B.tubes(L,ch.mhair,n+'curls',I+2,6,(.13,.31,.94))]
@coiffe
def two_block(s,ch,n,I,rng,c): return [tombe(s,ch,n,I,rng,([-1.2,-.8,-.5,.2,.8,1.2],[.72,.62,.50,.46,.38,.30]),420,lambda p:.66,.17,lambda q,t:(.55 if q[0]>-.25 else -.7,-.8 if q[1]<.2 else .5,-.35),.085,.40)]
