"""Le petit frère : 10 ans, vraies proportions d'enfant (grand front, petit menton, joues rondes, grands yeux bas), boucles courtes en bataille. Il défie tout le monde."""
from commun5 import *; import tenues5
F=([-1.2,-.85,-.62,-.48,-.25,.05,.30,.55,.80,1.2],[.640,.625,.56,.40,.18,.16,.10,-.10,-.24,-.30]); BO=bord(F,.03,.0,.030)
PERSO=dict(cle='petit_frere',nom='Le petit frère',age=10,taille=1.38,yeux=dict(ex=.392,el=.446,hu=.142,hb=.108,tilt=.016,ir=.142,irz=.006,ez=-.050,irc=('#5a3216','#1f0f06'),trait=1.45),skin='#b5805a',lip='#a86a52',hc='#1b110c',blush=.62,hair='boucles_bataille',levres=.72,cou_z=-.16,
    machoire=dict(gw=.845,gz=-.34,cz=-1.130,ov=(2.1,1.95),k=.17,ka=.46,ment=.150,ang=-.84,ecart=.388,joue=(1.00,1.18,-.12),nez=dict(fond=1,l=-.040,w=1.02,p=.015,pt=.80,b=-.050,r=1.16,u=.040,ar=.010,az=.026)),tete=(1.273,1.26,1.159),cadre=1.24,
    sourcil=(.50,.030),sourcil_l=.80,repos=dict(ba=.30,bi=.004,cl=.010,cr=.014),oreille=1.14,fondu=dict(ligne=(F[0],[q+.02 for q in F[1]]),lf=.62,w=.22,yt=-.50,dt=.12,net=.05,co=-.05,d=.80),
    type='maillot',top='#ff7a3d',topd='#17324f',pants='#17324f',shoe='#ffd84a',sole='#17324f',sw='#17324f',lacets='#ffffff',col='#17324f',cou=.205,coup=.235,
    carrure=dict(ep=.70,tx=.76,ta=.80,ha=.84,ty=.80,br=.68,cu=.76),accessoires=[('nez_relief',-.300,1.12,.20,1.2,1.6),('oreille_propre',),('oreille_douce',),('sous_short',),('numero',10,'#ffe9b8'),('trop_grand',)],decals=[],expression='neutre')
BALLON=(0.,-1.62,5.75,.64)          # vrai ballon : x, y, z (repère du corps), rayon
CORPS=dict(yaw=.0,chest=(-.04,.0,.0),head=(.02,.06,.05),mains=1,footl=(-.62,.05,0,0,-.30),footr=(.62,-.05,0,0,.30))
SITU=dict(yaw=.20,hip=(-.16,.10,-.03),hipr=(0,-.03,-.03),chest=(-.05,.03,.05),head=(.02,.05,-.16),handl=(-.62,-.22,-1.98),elbl=(-1,.45,-.1),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3),handr=(.72,-.22,-1.98),elbr=(1,.45,-.1),mainr='poing',handdr=(-.75,-.30,-.45),handxr=(-.2,-.9,.3),footl=(-.40,.12,0,0,-.22),footr=(.52,-1.10,1.72,.12,.08)); BALLON_SITU=(.52,-1.22)          # le pied sur le ballon, mains sur les hanches
DEFI=dict(bi=-.040,bo=.030,ba=.1,br=.065,lu=.10,ls=.10,ll=.14,mw=.225,mo=.085,ol=1.4,teeth=1,cl=.045,cr=.100,grin=.15,jaw=.10)
@K.coiffe
def boucles_bataille(s,ch,n,I,rng,c):
    """boucles brunes souples, plus longues dessus, qui partent dans tous les sens"""
    T=[lin(h) for h in('#1a100b','#2a1a12','#3b261a','#4a3022')]; L=[]
    for i,p in dirs(560,-.45):
        e=float(BO(*p))
        if e<rng.uniform(-.02,.04): continue
        k=float(B.ss1(-.02,.35,e)); hau=float(B.ss1(.10,.90,p[2])); av=float(B.ss1(-.2,-.75,p[1])); N=nor(p); D=unit(N*(.55+.35*hau)+A(.30*np.sign(p[0]+.1),-.65*av,-.35+.45*hau)+rng.normal(0,.45,3)); l=(.10+.26*hau+.05*k)*rng.uniform(.8,1.25); u=np.linspace(0,1,10); X=sur(p,.012)+np.outer(u*l,D)+np.outer(u**2*l*.55,A(0,0,-1.)+rng.normal(0,.25,3))
        boucle_fine(L,X,(.030+.020*hau)*rng.uniform(.8,1.2),rng.uniform(1.0,1.9)*(.5+.6*hau),rng.uniform(0,6.28),5,.0125,T,rng,.42,.18)
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.02,'#140c08',.05,.35),teintees(L,n+'boucles',I+2,rough=.42,spec=.5,M=5,fin=True)]
