"""Le faux recruteur : 40 ans, lunettes noires, cheveux plaqués en arrière au gel, petit bouc trop bien taillé, sourire louche d'un seul côté."""
from commun5 import *; import tenues5
F=([-1.2,-.85,-.62,-.48,-.30,.05,.30,.55,.80,1.2],[.72,.70,.56,.32,.12,.10,.04,-.16,-.34,-.42]); BO=bord(F,.13,.05,.012,.48,.16)
PERSO=dict(cle='recruteur',nom='Le faux recruteur',age=40,taille=1.76,yeux=dict(ex=.362,el=.362,hu=.080,hb=.062,tilt=.030,ir=.100,irz=.002),skin='#d29a72',lip='#a85c50',hc='#120c0a',blush=.30,hair='gomine',levres=.90,cou_z=.0,
    machoire=dict(gw=.785,gz=-.48,cz=-1.320,ov=(2.1,1.62),k=.08,ka=.26,ment=.185,ang=-1.04,ecart=.360,joue=(.98,.86,.08),nez=dict(fond=1,l=.040,w=.92,p=.060,pt=.92,b=.030,r=.92,ar=.050)),tete=(.960,1.0,1.030),
    sourcil=(.70,.022),sourcil_l=1.10,repos=dict(ba=.35),oreille=1.02,fondu=dict(ligne=(F[0],F[1]),lf=.70,w=.12,yt=-.50,dt=.12,net=.05,co=-.12),barbe=dict(d=0.,vol=.0),
    cadre=1.05,type='sweat',top='#6b6f86',topd='#4c5066',pants='#6b6f86',shoe='#ffffff',sole='#d8412f',sw='#4c5066',lacets='#d8412f',cou=.300,coup=.340,
    carrure=dict(ep=1.16,tx=1.12,ta=1.10,br=1.02,cu=1.06),accessoires=[('rides',.35,.45,.0,.70),('noires',),('dessin_oreille',),('costume',),('carnet',),('stylo',)],decals=[],expression='neutre')
CORPS=dict(yaw=-.10,hipr=(0,.03,0),chest=(.03,-.03,-.05),head=(.0,.07,.12),handl=(.10,-1.35,-1.30),elbl=(-.7,.30,-1.),mainl='demi',handdl=(.42,-.62,.62),handxl=(.10,.72,.62),handr=(-.02,-1.50,-1.00),elbr=(.8,.35,-.9),mainr='poing',handdr=(-.52,-.42,-.30),handxr=(-.45,.35,-.75),footl=(-.55,.05,0,0,-.30),footr=(.60,-.25,0,0,.36))
SITU=dict(yaw=.80,hipr=(0,.03,0),chest=(.20,-.02,.02),head=(-.10,.07,-.45),handl=(.10,-1.35,-1.30),elbl=(-.7,.30,-1.),mainl='demi',handdl=(.42,-.62,.62),handxl=(.10,.72,.62),handr=(.30,-2.05,-1.00),elbr=(.45,.5,-1),mainr='ouverte',handdr=(-.05,-1,.05),handxr=(-1,.05,.12),footl=(-.55,.20,0,0,-.26),footr=(.55,-.55,0,0,.16))          # il tend la main : « signe là, petit »
LOUCHE=dict(bi=.010,bo=.035,ba=.4,br=.075,bl=-.010,lu=.2,ll=.2,mw=.255,mx=.030,mo=.050,ol=1.1,teeth=1,cl=.004,cr=.130,grin=.65,nas=.25)
@AC.acc
def noires(s,col='#0c0d12'):
    """lunettes noires rectangulaires, verres pleins ; reflet clair en biais ; aucun signe de marque"""
    f=s.face; ec=f.ec; rx,rz=.300,.205; AC.lunettes(s,'#17181f','carre',.024); th=np.linspace(0,2*np.pi,49)[:-1]; cs=lambda t,g:np.sign(g(t))*np.abs(g(t))**(2/3.4); yb=float(f.S(ec,.0)[0])-.105; I=s.I
    for sd in(-1,1):
        V=[];C=[]
        for r in np.linspace(0,1,9): x=sd*(ec+.012)+cs(th,np.cos)*rx*r; z=-.03+cs(th,np.sin)*rz*r; V.append(np.c_[x,yb+.30*np.maximum(np.abs(x)-.18,0)**2-.004-.030*(1-r*r),z]); d=(x-sd*(ec+.012))*.62+z+.03; k=np.exp(-((d-.10)/.040)**4)+.55*np.exp(-((d-.010)/.016)**4); C.append(lin('#07080c')[None]*(1-k[:,None]*.55)+lin('#7d8bb0')[None]*k[:,None]*.55)
        Fa=[(i*48+j,i*48+(j+1)%48,(i+1)*48+(j+1)%48,(i+1)*48+j) for i in range(8) for j in range(48)]; f.parts.append(B.obj(s.n+'verre%d'%sd,np.vstack(V),Fa,B.mat(s.n+'verre',vcol=True,rough=.25,spec=.6),I+3,np.vstack(C)))
@K.coiffe
def gomine(s,ch,n,I,rng,c):
    """plaqués en arrière, sillons de peigne brillants, pointe nette au milieu du front ; bouc fin"""
    T=[lin(h) for h in('#0c0807','#17100d','#231a16')]; L=[]
    fl=lambda q,t,p:A(-.10*p[0],1.,.10-.75*float(B.ss1(.3,.9,q[1]))-.35*float(B.ss1(.75,.95,abs(q[0]))))
    L=peigne(BO,fl,T,rng,2900,(.42,.62),(.008,.052),(.011,.018),-.6,0,(),(.006,3.),.030); L=[(P,a,b,N,co*(1+1.6*max(0,math.sin(P[0][0]*34))**6)) for P,a,b,N,co in L]
    from scipy.spatial import cKDTree; v=s.v0; m=np.where((v[:,1]<-.45)&(np.abs(v[:,0])<.36)&(v[:,2]<-.55)&(v[:,2]>-1.36))[0]; t_=cKDTree(v[m][:,[0,2]]); M=[]          # bouc : menton et trait sous la lèvre
    for i in range(1000):
        z=rng.uniform(-1.27,-1.04); x=rng.uniform(-1,1)*float(np.interp(z,[-1.27,-1.18,-1.04],[.055,.115,.040]))
        q=v[m][t_.query([x,z],k=4)[1]].mean(0); D=unit(A(-.5*x,-.12,-1.)+rng.normal(0,.10,3)); u=np.linspace(0,1,5); l=rng.uniform(.045,.075); r=rng.uniform(.006,.010); M.append((q+A(0,-.008,0)+np.outer(u*l,D)+np.outer(np.sin(u*2.4)*.012,A(0,-1,0)),r*.6*(1.05-u),r*(1.05-u),A(0,-1,0),T[i%3]))
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.02,'#090605',.018,.22),teintees(L,n+'meches',I+2,rough=.22,spec=.9,M=5,fin=True),sans_encre(teintees(M,n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True)),moustache(s,rng,T,620,.235,-.598,.55,(.035,.055),(.0045,.0065),.005,.014,encre=False,bande=.40)]
