"""Wei, le tireur : 29 ans, visage calme et régulier, cheveux noirs en volume avec une raie sur le côté, lunettes de sport."""
from commun4 import *
PERSO=dict(cle='wei',nom='Wei, le tireur',age=29,taille=1.76,yeux='wei',skin='#e6b88f',lip='#b56a5c',hc='#100d0d',blush=.24,hair='raie_volume',levres=1.0,cou_z=.0,
    machoire=dict(gw=.815,gz=-.45,cz=-1.225,ov=(2.35,1.75),k=.10,ka=.31,ment=.225,ang=-.96,ecart=.368,joue=(1.02,1.04,.03),nez=dict(fond=1,l=.012,w=1.08,p=-.008,pt=.92,b=-.012,r=1.02,ar=.024)),tete=(.975,1.0,1.0),
    sourcil=(.98,.012),sourcil_l=1.02,repos=dict(ba=-.35,bi=.004,cl=.012,cr=.012),oreille=1.0,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.54,.50,.48,.40,.20,.02,-.06]),lf=.61,w=.75,yt=-.52,dt=.12,net=.06),
    type='maillot',top='#78828f',topd='#d9343a',pants='#22262e',shoe='#d9343a',sole='#22262e',sw='#22262e',lacets='#ffffff',chaussettes='#78828f',col='#22262e',ep_col=.066,cou=.295,coup=.340,
    carrure=dict(ep=.98,tx=.96,ta=.92,br=.96),accessoires=[('lunettes','#e0413f','sport',.026),('sous_manche',),('sous_short',),('doublure',),('numero',20,'#ffffff'),('poignets',('#22262e',),(-1,))],decals=[],expression='concentration')
@K.coiffe
def raie_volume(s,ch,n,I,rng,c):
    """raie à gauche de l'image, dessus relevé puis couché sur le côté, une mèche qui retombe au front ; côtés courts en dégradé"""
    F=([-1.2,-.85,-.55,-.30,.05,.30,.60,.90,1.2],[.70,.66,.60,.62,.62,.58,.48,.38,.34]); BAS=([-1.2,-.66,-.56,-.46,-.30,.05,.30,.60,.90,1.2],[.70,.64,.42,.22,.02,.06,.0,-.20,-.36,-.42]); BR=bord(BAS,.0,.0,.006); L=[]; T=[lin(h) for h in('#0f0c0d','#1b1719','#282227','#131012')]; XR=-.34
    for i,p in dirs(1500,-.35):
        e=p[2]-ligne(p,F)
        if e<0: continue
        k=float(B.ss1(-.03,.36,e)); haut=float(B.ss1(.42,.98,p[2])); av=float(B.ss1(.30,-.45,p[1])); ar=float(B.ss1(.25,.75,p[1])); dr=p[0]>XR; j=rng.normal(0,.10,3); cote=float(B.ss1(.52,.85,abs(p[0])))
        if dr: fl=lambda q,t,j=j,av=av,ar=ar,cote=cote:A(1.0*(1-.5*ar)*(1-.4*cote),-.62*av*(1-1.9*t)+.35*ar,-.25-.8*t*cote-.9*cote-.5*ar)+j; LL=(.10+.76*haut*(1-.50*ar)+.10*av)*rng.uniform(.8,1.15); h=(.010+(.015+.215*haut**1.2*(1-.80*ar))*k)*rng.uniform(.75,1.2)
        else:
            fl=lambda q,t,j=j,ar=ar:A(-.55*(1-ar),.30,-1.-.2*t)+j; LL=(.09+.27*haut)*rng.uniform(.8,1.2); h=(.005+.026*k)*rng.uniform(.7,1.2)
        P=flux(p,fl,LL,lambda t,h=h:.010+h*math.sin(min(1,t*1.05+.14)*math.pi*.80),16,-9,((.012+.022*k)*rng.uniform(.5,1.1),rng.uniform(3,6),rng.uniform(0,6))); P[:,2]=np.where(P[:,1]<-.55,np.maximum(P[:,2],rng.uniform(.565,.65)),P[:,2]); w=(.009+.028*k*(.5+.5*haut))*rng.uniform(.8,1.25); L.append((P,effile(16,w*.50,.5,.07,.4),effile(16,w,.5,.08,.4),nor(P[7]),T[i%4]*rng.uniform(.8,1.5)))
    for g in range(9):                                                            # mèche en virgule sur le front
        t=np.linspace(0,1,18); a=g/8; X=np.array([sur([-.22+.10*a+(.46+.06*a)*math.sin(u*1.7)+.02*g*u*.3,-.88+.10*abs(u-.5),.92-.30*u-(.06+.04*a)*u*u],.035+.075*math.sin(min(1,u+.12)*math.pi*.86)) for u in t]); w=.022*rng.uniform(.8,1.2); L.append((X,effile(18,w*.5,.45,.05,.45),effile(18,w,.45,.05,.45),nor(X[8]),T[g%4]*rng.uniform(.9,1.6)))
    return [ras_net(s,n,I,BR,lambda y:np.interp(y,[-.7,-.45,-.1,.4,1.2],[.06,.20,.42,.55,.60]),'#0d0a0a','#2a2422',.85,.016),dessous4(s,n,I,lambda x,y,z:z-np.interp(y,F[0],F[1]),'#0c090a',.034,.50),teintees(L,n+'meches',I+2,rough=.36,spec=.6,M=5,fin=True)]

SITU=dict(yaw=.14,hipr=(0,-.03,-.04),chest=(-.02,.04,.05),head=(.04,.02,-.06),handr=(-.36,-1.18,1.02),elbr=(1,-.2,-.9),mainr='demi',handdr=(-.45,.35,.80),handxr=(.2,-1,.1),handl=(-.62,-.10,-3.00),elbl=(-1,.3,0),mainl='demi',footl=(-.50,-.45,0,0,-.10),footr=(.62,.50,.06,.18,.30))
BALLON=(-.95,-2.1)
def haut(x,y,z):
    """gris acier, fines rayures rouges penchées, empiècement anthracite sur les épaules et les manches"""
    m=TE.manche(x,y,z); t=1-m; e=z-7.62+x.abs()*.22; r=((x+z*.16)/.27).frac()-.5; return [(t*r.abs().inf(.055,.02)*e.inf(-.09),'#d9343a'),(t*(r.abs()-.13).abs().inf(.022,.02)*e.inf(-.09),'#5f6875'),(t*e.sup(0.),'#22262e'),(t*e.abs().inf(.040),'#d9343a'),(m,'#22262e'),(ourlet(x,y,z)*TE.bout(x,y,z).sup(.90),'#d9343a'),(z.inf(5.12),'#22262e')]
def bas(x,y,z):
    """revers anthracite, deux filets rouges"""
    return [(z.sup(1.80),'#22262e'),((z-1.70).abs().inf(.022),'#d9343a'),((z-1.60).abs().inf(.022),'#d9343a'),(z.inf(.80),'#22262e')]
TE.T['wei']=dict(haut=haut,short=TE.short('#d9343a','#78828f','#d9343a'),ch=bas)
