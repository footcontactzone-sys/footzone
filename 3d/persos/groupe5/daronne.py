"""La daronne : 48 ans, cheveux ramenés en chignon bas, tenu par une pince simple, quelques mèches grises, cernes, petites boucles dorées. Regard qui juge."""
from commun5 import *; import tenues5
F=([-1.2,-.90,-.78,-.62,-.46,-.32,-.20,-.10,.06,.22,.34,.50,.75,1.2],[.730,.690,.610,.470,.330,.215,.10,.05,.12,.10,-.06,-.28,-.42,-.50]); NOEUD=A(.46,.90,-.02); BO=bord(F,.07,.03,.034,.54,.15)
PERSO=dict(cle='daronne',nom='La daronne',age=48,taille=1.62,skin='#c18f68',lip='#a3524b',hc='#21130d',blush=.42,hair='pince',cou_z=-.12,seuil=1.,cou=.250,coup=.290,tete=(1.0,.985,.975),
    visage=dict(wx=(.10,.315,.485,.645,.765,.845,.880,.888,.898),joue=(.480,-.585,-.430,.308,.268,.258),menton=(0.,-.755,-1.030,.215,.112,.115),
        ex=.388,el=.392,hu=.084,hb=.070,tilt=.022,ir=.102,irc=('#5a3418','#241208'),nez=dict(p=.055,l=.040,w=1.42,r=1.34,c=-.004,dos=1.42),lz=-.690,lw=.246,lh=.072,lb=.088,lp=1.15,sourire=-.010,teinte=.84,oreille=1.22,bz0=.244,bfin=.232,barc=.070,bep=.019,bx=(.180,.640),encre='#0a0606',trait=1.25,monte=.002,blanc='#ece2d4'),
    type='sweat',zip=1,top='#a84d70',topd='#6d2f49',pants='#6a6484',shoe='#2b2b33',sole='#f4f4f4',sw='#5c2a40',lacets='#ffffff',col='#5c2a40',
    carrure=dict(ep=.92,tx=1.02,ta=1.06,ha=1.14,ty=1.06,br=.92,cu=1.06,buste=.14),main=.92,pied=.92,racines=racines(F,.014,.80),accessoires=[('rides',.40,.85,1.0,.80),('nez_relief',-.330,1.40,.26,1.35,1.2),('boucles',),('col_zip','#6d2f49','#f0c9b8'),('col_ferme','#6d2f49'),('poches','#6d2f49','#f0c9b8'),('claquettes','#7d3a56','#c9527e'),('tel_main',)],decals=[],expression='neutre')
CORPS=dict(yaw=.10,chest=(-.03,.0,.06),head=(-.02,-.05,-.16),handl=(-.44,-.26,-2.12),elbl=(-1,.45,-.1),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3),handr=(.50,-1.42,-.95),elbr=(1,.35,-.6),mainr='demi',handdr=(-.22,-.40,.95),handxr=(-.25,.85,.35),footl=(-.42,.05,0,0,-.20),footr=(.52,-.10,0,0,.34))
SITU=dict(yaw=.75,hipr=(0,.03,.0),chest=(.12,.0,-.05),head=(-.06,-.04,-.38),handl=(-.62,-.24,-2.10),elbl=(-1,.45,-.1),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3),handr=(.30,-2.30,-.45),elbr=(.5,.4,-1),mainr='ouverte',handdr=(-.12,-1,.12),handxr=(-.75,.10,-.65),footl=(-.44,.10,0,0,-.22),footr=(.50,-.40,0,0,.20))          # elle engueule : le bras tendu vers toi, l'autre poing sur la hanche
JUGE=dict(bi=-.030,bo=-.012,ba=-.3,bl=-.030,br=.105,lu=.42,ll=.16,fur=.35,mw=.165,cl=-.040,cr=-.022,gx=.80,gz=-.10)
@K.coiffe
def pince(s,ch,n,I,rng,c):
    """cheveux ondulés ramenés vers l'arrière, chignon bas tenu par une pince ; mèches échappées aux tempes, fils gris"""
    T=[lin(h) for h in('#1d110c','#2c1b13','#3a251a','#241610')]; G=[lin(h) for h in('#857c74','#a09890','#6a625a')]; gr=lambda p:.025+.30*math.exp(-((abs(p[0])-.42)/.20)**2)*float(B.ss1(-.2,-.75,p[1]))
    fl=lambda q,t,p:unit(sur(NOEUD)-q)+A(math.tanh(p[0]*6)*.55*float(B.ss1(.4,.9,q[2])),.35*float(B.ss1(.2,.8,q[2])),0)
    L=peigne(BO,fl,T,rng,3000,(.60,1.00),(.014,.120),(.009,.0145),-.62,gr,G,(.055,4.5),.095,lambda p:np.linalg.norm(p-sur(NOEUD))<.20); N=nor(sur(NOEUD)); C=sur(NOEUD,.03); a=A(1,0,0); b=unit(np.cross(N,a)); W=[]
    for i in range(170):                                                           # torsade tenue par la pince
        x=rng.uniform(-.22,.22); t=np.linspace(0,1,14); th=-1.9+t*rng.uniform(2.4,3.3); r=.215*(1+.10*rng.normal()); X=C+N*.10+np.outer(np.full(14,x)*(1-.2*t)+.02*np.sin(t*5+i),a)+np.outer(np.sin(th)*r*1.25,b)+np.outer(np.cos(th)*r*.95,N); W.append((X,effile(14,.011,.4,.3),effile(14,.017,.4,.3),unit(X[7]-C),(G if rng.uniform()<.12 else T)[i%3]*rng.uniform(.8,1.3)))
    P=[]; mp=B.mat(n+'pince','#a8485e',rough=.30,spec=.7)                            # pince : deux mâchoires dentées et leur charnière
    for sd in(-1,1):
        t=np.linspace(-1,1,13); dos=C+N*.29+np.outer(t*.20,a)+b*sd*.05; P.append((dos,.030))
        for q in np.linspace(-1,1,6): u=np.linspace(0,1,9); P.append((C+N*.29+a*q*.20+b*sd*.05+np.outer(np.sin(u*1.7)*.23*sd,b)-np.outer((1-np.cos(u*1.9))*.20,N),effile(9,.026,1.,.35)))
    pi=B.obj(n+'pince',*_tub(P),mp,I+7); E=[]
    from scipy.interpolate import CubicSpline as CS                               # mèches échappées aux tempes, posées devant l'oreille (x, z, distance au crâne)
    for sd,Q in((-1,((.50,.72,.99),(.70,.60,1.05),(.80,.40,1.085),(.815,.16,1.08),(.775,-.08,1.07),(.745,-.30,1.09),(.79,-.48,1.12))),(1,((.54,.70,.99),(.73,.57,1.05),(.815,.38,1.085),(.81,.18,1.08),(.775,.00,1.07),(.80,-.16,1.09),(.83,-.28,1.11)))):
        u=np.linspace(0,6,54); x_,z_,r_=CS(np.arange(7),A(*Q).reshape(7,3))(u).T; t=u/6
        for m in range(17):
            a_=(m-8)/8; x=x_+.02+a_*(.045*(1-t)**.7+.010)+.014*np.sin(t*6+m*.4)*t; z=z_+a_*.014; y=K.C0[1]-K.R[1]*np.sqrt(np.maximum(r_**2-((x-K.C0[0])/K.R[0])**2-((z-K.C0[2])/K.R[2])**2,.02)); f=54-int(rng.integers(0,14)); E.append((np.stack([sd*x,y,z],1)[:f],effile(f,.0070,.9,.08),effile(f,.0100,.9,.08),nor(A(sd*x[12],y[12],z[12])),(G if m%6==0 else T)[m%3]*rng.uniform(1.1,1.6)))
    ec_=[teintees([q for q in E if q[0][0,0]*sd>0],n+'echappees%d'%sd,I+1,rough=.42,spec=.4,M=4,fin=True) for sd in(-1,1)]
    for sd,o in zip((-1,1),ec_): o['cote']=sd
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.03,'#170d09',.022,.35),teintees(L,n+'meches',I+2,rough=.42,spec=.45,M=5,fin=True),teintees(W,n+'torsade',I+2,rough=.42,spec=.45,M=5,fin=True),pi,*ec_]
def _tub(L):
    V=[];Fa=[];k=0
    for P,r in L: v=B.sweep(np.asarray(P),r,None,8,(.3,.2,.9)); V.append(v); Fa+=[tuple(i+k for i in g) for g in B.tube_faces(len(P),8)]; k+=len(v)
    return np.vstack(V),Fa
