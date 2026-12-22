"""Enzo, le blessé imaginaire : mulet moderne décoloré, genouillère, n° 3."""
from commun import *
PERSO=dict(cle='enzo',nom='Enzo, le blessé imaginaire',age=21,taille=1.77,yeux='enzo',
    skin='#dfa883',lip='#bd6a60',hc='#4a3020',blush=.42,hair='mulet_moderne',levres=1.08,
    machoire=dict(gw=.775,gz=-.46,cz=-1.275,ov=(1.9,1.62),k=.09,ka=.30,ment=.165,ang=-.95,ecart=.355,joue=(.96,.94,.05),nez=dict(l=.035,w=.88,p=.030,pt=.84,b=.0,r=.90,u=.030)),tete=(.965,1.0,1.025),
    sourcil=(.92,.005),sourcil_l=1.02,repos=dict(bi=.030,bo=-.012,cl=-.006),oreille=.98,
    fondu=dict(ligne=([-1.2,-.52,-.30,.05,.30,.50,.70,1.2],[.58,.50,.42,.40,.30,.02,-.30,-.40]),lf=.62,w=.50,yt=-.50,dt=.15,net=.07),
    type='maillot',top='#12b5a5',topd='#0b3b46',pants='#0b3b46',shoe='#ff7a59',sole='#1f2937',sw='#0b3b46',lacets='#ffffff',chaussettes='#12b5a5',col='#0b3b46',ep_col=.060,cou=.288,coup=.335,
    carrure=dict(ep=.97,tx=.95,ta=.92,ty=.94,br=.92,cu=.96),accessoires=[('sous_manche',),('numero',3),('attelle',),('strap',),('boucle_oreille','#e5e7eb',1)],decals=[],expression='douleur')
@K.coiffe
def mulet_moderne(s,ch,n,I,rng,c):
    """dessus court et texturé vers l'avant, tempes dégradées, longueurs souples dans la nuque ; racines foncées, longueurs décolorées"""
    sourcils(s,'#4a3020',n); L=[]; F=([-1.2,-.85,-.55,-.25,.05,.28,.45,.65,.9,1.2],[.69,.67,.66,.68,.66,.52,.10,-.30,-.48,-.52]); br,bl=lin('#6b4526'),lin('#e6c070')
    for i,p in dirs(560,-.1):                                                      # dessus : mèches larges, en paquets, longueurs inégales
        e=p[2]-ligne(p,F)-.10*float(B.ss1(.55,.9,abs(p[0])))
        if e<0: continue
        y=p[1]; k=float(B.ss1(-.04,.30,e)); pl=float(B.ss1(.98,.50,abs(p[0]))); av=float(B.ss1(.42,-.10,y)); j=rng.normal(0,.20,3); haut=float(B.ss1(.60,1.05,p[2])); sg=np.sign(p[0]+rng.normal(0,.3))
        LL=((.34+.30*k)*av+(.36+.20*k)*(1-av))*rng.uniform(.7,1.25)*(.55+.45*pl); fl=lambda q,t,j=j,av=av,sg=sg:np.array([.30*sg*(1-t),-1.*av+.8*(1-av),-.10*av-.55*(1-av)-.45*t*av])+j*(1-.4*t); h=(.025+(.085+.13*haut)*k*pl)*rng.uniform(.6,1.3); P=flux(p,fl,LL,lambda t,h=h:.014+h*math.sin(min(1,t*1.1+.14)*math.pi*.76),15,-9,(.05*k,rng.uniform(4,7),rng.uniform(0,6))); P[:,2]=np.maximum(P[:,2],np.where(P[:,1]<-.45,rng.uniform(.40,.56),-9)); w=(.030+.056*k)*rng.uniform(.75,1.2)
        L.append((P,effile(15,w*.50,.55,.06,.4),effile(15,w,.55,.07,.4),nor(P[7]),degrade(15,br*rng.uniform(.8,1.3),bl*rng.uniform(.80,1.08),.05,.42)))
    G=[]                                                                           # nuque : paquets souples qui se terminent en pointe, longueurs différentes
    for r_,(nb,z0,l0) in enumerate(((11,.62,1.55),(11,.28,1.40),(9,-.05,1.12))):
        for g in range(nb):
            a=math.radians(-62+124*(g+.5*(r_%2))/(nb-1)); p=sur([math.sin(a)*.95,.06+math.cos(a)*1.0,z0+.10*math.cos(a)]); x0=p[0]; lon=l0*rng.uniform(.80,1.22)*(1-.22*abs(math.sin(a))); on,ph,fr=rng.uniform(.030,.060),rng.uniform(0,6),rng.uniform(5.5,7.5); t=np.linspace(0,1,26)
            C=flux(p,lambda q,t:np.array([.10*q[0],.10+.25*t,-1.]),lon,lambda t,r_=r_:.055+.050*(2-r_)*.6+.03*math.sin(t*3),26,-.05); C[:,1]+=.26*t**2.4; C[:,0]+=.06*np.sign(x0)*t**2+on*np.sin(t*fr+ph)*t; tn=rng.uniform(.84,1.08)
            for m in range(4):                                                     # chaque paquet : 4 mèches qui se rejoignent en bas
                d=(m-1.5)*.050; X=C.copy(); lat=np.array([math.cos(a),-math.sin(a),0]); X+=lat*(d*(1-.82*t**1.4))[:,None]*1.0+np.outer(np.sin(t*5+m*2+ph)*.012,[1,0,0]); c1=int(26*rng.uniform(.84,1.)); w=.050*np.clip(t*7+.35,0,1)*(1-.90*t**2.2)+.004; G.append((X[:c1],w[:c1]*.55,w[:c1],np.array([math.sin(a),math.cos(a),0.]),degrade(26,br*rng.uniform(.9,1.2),bl*tn*rng.uniform(.93,1.06),.02,.30)[:c1]))
    return [dessous(s,n,I,F,'#6b4526',.045,.34,.34),teintees(L,n+'meches',I+2),teintees(G,n+'nuque',I+2)]
@AC.acc
def attelle(s,sd=1):
    """genouillère : manchon côtelé, anneau de rotule, deux sangles et leurs attaches"""
    K_=s.J['k',sd]; m=B.mat(s.n+'gen','#1f2937',rough=.8,tissu='cotes'); m2=B.mat(s.n+'gen2','#ff7a59',rough=.6); m3=B.mat(s.n+'gen3','#e5e7eb',rough=.4)
    N,M=26,56; th=np.arange(M)/M*2*np.pi; V=[];R=[]; o=objet(s,'jambes'); X=o['v']; X=X[(X[:,0]*sd>0)&(abs(X[:,2]-K_[2])<.8)]
    for i,z in enumerate(np.linspace(K_[2]+.62,K_[2]-.60,N)):                      # suit la vraie forme de la jambe
        q=X[abs(X[:,2]-z)<.05]; c=q.mean(0); a=np.arctan2(q[:,1]-c[1],q[:,0]-c[0]); r=np.hypot(q[:,0]-c[0],q[:,1]-c[1]); ix=np.argsort(a); rr=np.interp(th,np.r_[a[ix]-2*np.pi,a[ix],a[ix]+2*np.pi],np.tile(r[ix],3)); rr=np.convolve(np.r_[rr[-4:],rr,rr[:4]],np.ones(9)/9,'valid')+.060+.012*(1 if i in(0,1,N-2,N-1) else 0); V.append(np.c_[c[0]+np.cos(th)*rr,c[1]+np.sin(th)*rr,np.full(M,z)]); R.append(np.c_[np.cos(th),np.sin(th),np.full(M,z)])
    V=np.array(V); s.lie(B.obj(s.n+'gen',V.reshape(-1,3),B.tube_faces(N,M)[:-2],m,s.I+5,rest=np.vstack(R)),'legs')
    surf=lambda ang,z:np.array([np.interp(z,V[::-1,0,2],V[::-1,int(round(ang/(2*np.pi)*M))%M,k]) for k in(0,1,2)])
    T=np.linspace(0,2*np.pi,40); P=np.array([surf(-np.pi/2-sd*.14+.62*np.cos(t),K_[2]+.02+.235*np.sin(t)) for t in T]); P[:,1]-=.018; s.lie(B.tubes([(P,.034)],m2,s.n+'rotule',s.I+5),'legs')
    for z0 in(.44,-.42):
        W=[]
        for a in np.linspace(0,2*np.pi,49)[:-1]:
            for dz in(-.062,.062): c=V[:, :,:2].mean((0,1)); p=surf(a,K_[2]+z0+dz+.03*np.sin(a)); d=B.unit(np.r_[p[:2]-c,0]); W.append(p+d*.030)
        F=[(2*i,2*((i+1)%48),2*((i+1)%48)+1,2*i+1) for i in range(48)]; s.lie(B.obj(s.n+'sangle',W,F,m2,s.I+7),'legs')
        P=[]; a0=-np.pi/2+sd*.95
        for a in np.linspace(a0-.17,a0+.17,5):
            for dz in(-.085,.085): p=surf(a,K_[2]+z0+dz+.03*np.sin(a)); d=B.unit(np.r_[p[:2]-V[:,:,:2].mean((0,1)),0]); P.append(p+d*.045)
        s.lie(B.obj(s.n+'attache',P,B.grid_faces(5,2),m3,s.I+8),'legs')
@AC.acc
def strap(s,sd=-1):
    """bande de strap au poignet"""
    E,W=s.J['e',sd],s.J['w',sd]; u=B.unit(W-E); s.bague(W-u*.40,W-u*.02,(.178,.178),B.mat(s.n+'strap','#f1f5f9',rough=.9),'strap',s.I+7,('fore',sd),.028)
def haut(x,y,z):
    m=TE.manche(x,y,z); t=1-m; d=(x*.5+z*.86); zig=((x*1.0+z*.45)/.34).frac(); a=((d/.62).frac()-.5).abs(); bas=z.inf(6.25,.35)
    ecl=(z+((x/.36).frac()-.5).abs()*1.05); return [(t*ecl.inf(6.20),'#0fa294'),(t*ecl.inf(5.92),'#0e6f70'),(t*ecl.inf(5.62),'#0b3b46'),(m*TE.bout(x,y,z).sup(.96),'#0b3b46'),(m*(TE.bout(x,y,z)-.90).abs().inf(.020),'#ff7a59')]
TE.T['enzo']=dict(haut=haut,short=TE.short('#12b5a5','#12b5a5','#ff7a59'),ch=TE.chausse('#0b3b46','#ff7a59'))
# image « en situation » : à cloche-pied, les mains sur la genouillère (rien d'animé, une pose fixe)
SITU=dict(yaw=-.50,hip=(-.35,.25,-.25),hipr=(.22,.0,-.04),chest=(.50,.02,-.12),head=(-.50,.16,.12),vers=dict(r=(('k',1),(.42,-.02,.10)),l=(('k',1),(-.46,-.08,-.25))),elbr=(1,.5,-.2),mainr='relax',elbl=(-1,.4,-.3),mainl='relax',handxr=(-1,-.2,0),handxl=(1,-.2,0),footr=(.40,-.55,1.55,.55,.10),footl=(-.35,.10,0,0,-.20))
