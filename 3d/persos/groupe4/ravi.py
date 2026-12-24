"""Ravi, le milieu : 27 ans, d'origine indienne, cheveux noirs épais coiffés en arrière, barbe bien taillée, sourire franc."""
from commun4 import *
PERSO=dict(cle='ravi',nom='Ravi, le milieu',age=27,taille=1.78,yeux='ravi',skin='#a06c45',lip='#94534a',hc='#100b0a',blush=.18,hair='coiffe_arriere',levres=1.08,cou_z=.0,
    machoire=dict(gw=.850,gz=-.54,cz=-1.262,ov=(2.55,1.85),k=.09,ka=.29,ment=.262,ang=-1.05,ecart=.372,joue=(1.0,1.02,.02),nez=dict(fond=1,l=.040,w=1.10,p=.026,pt=1.06,b=.016,r=1.10,ar=.046,az=.036)),tete=(.990,1.0,1.010),
    sourcil=(1.16,.018),sourcil_l=1.05,repos=dict(ba=.30,cl=.016,cr=.016),oreille=1.04,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.50,.42,.38,.16,-.15,-.34,-.40]),lf=.665,w=.40,yt=-.52,dt=.12,net=.05,irr=.03,co=-.13),barbe=dict(d=.92,vol=.040,h=-.08,fondu=.10,patte=.92,mou=.95,loin=1.5),
    type='maillot',top='#56611d',topd='#23290f',pants='#e6d9b4',shoe='#7a3f1d',sole='#e6d9b4',sw='#23290f',lacets='#e6d9b4',chaussettes='#56611d',col='#e6d9b4',ep_col=.064,cou=.318,coup=.355,
    carrure=dict(ep=1.03,tx=1.0,ta=.95,br=1.02,cu=1.02),accessoires=[('sous_manche',),('sous_short',),('doublure',),('numero',6,'#f3e8c8'),('poignets',('#ffab1f',),(-1,1))],decals=[],expression='content')
@K.coiffe
def coiffe_arriere(s,ch,n,I,rng,c):
    """cheveux épais relevés au front puis couchés vers l'arrière, en grandes mèches qui se suivent ; côtés plus courts, peignés vers l'arrière ; barbe aux bords nets en poils fins"""
    F=([-1.2,-.90,-.70,-.52,-.30,.05,.30,.60,.90,1.2],[.69,.675,.64,.54,.46,.42,.34,.14,-.04,-.12]); BO=bord(F,.13,.03,.012); T=[lin(h) for h in('#0d0909','#1b1514','#2a211f','#130e0d')]; L=[]
    for i,p in dirs(1900,-.38):
        e=float(BO(*p))
        if e<rng.uniform(-.01,.04): continue
        k=float(B.ss1(-.02,.28,e)); haut=float(B.ss1(.50,.98,p[2])); av=float(B.ss1(-.05,-.72,p[1])); ar=float(B.ss1(.35,.85,p[1])); vo=math.sin((p[0]-.35*p[1])*9+.8*math.sin(p[1]*4)); j=rng.normal(0,.055,3)
        fl=lambda q,t,ar=ar,haut=haut,j=j,x0=p[0]:A((.10*x0+.42*(1-.5*t))*haut,1.,.55*haut*(1-1.7*t)-.42*(1-haut)-.95*ar)+j
        l=((.42+.58*haut)*(1-.45*ar))*rng.uniform(.82,1.12); h0=.010+.060*k*haut; h=(.008+(.018+.215*haut*(1-.55*ar))*k+.034*vo*haut)*rng.uniform(.88,1.10); P=flux(p,fl,l,lambda t,h=h,h0=h0,av=av:h0*(1-t)+h*math.sin(min(1,t*(1.0+.6*av)+.16)*math.pi*.80)+.006,20,-9,((.012+.020*haut)*rng.uniform(.4,1.1),rng.uniform(2.5,4.5),p[0]*3+rng.uniform(0,1.5)))
        w=(.013+.022*k*(.45+.55*haut))*rng.uniform(.8,1.25); L.append((P,effile(20,w*.5,.45,.10,.4),effile(20,w,.45,.12,.4),nor(P[9]),T[i%4]*rng.uniform(.75,1.5)*(1+.35*max(0,vo))))
    return [dessous4(s,n,I,BO,'#0b0808',.030,.40),teintees(L,n+'meches',I+2,rough=.32,spec=.7,M=5,fin=True)]

SITU=dict(yaw=-.20,hipr=(0,-.03,-.04),chest=(.04,.06,.05),head=(-.03,-.08,.16),handr=(.62,-1.55,.20),elbr=(1,.2,-.9),mainr='ouverte',handdr=(.12,-.40,.92),handxr=(-.1,-1,-.35),handl=(-.95,-1.15,-1.75),elbl=(-1,.45,-.35),mainl='ouverte',handdl=(-.55,-.80,.05),handxl=(.3,-.1,.9),footl=(-.55,-.35,0,-.02,-.20),footr=(.55,.55,.10,.30,.25))
BALLON=(-1.50,-.75)
def haut(x,y,z):
    """vert olive, facettes crème et olive noir qui se resserrent vers le bas, un trait safran en biais qui passe d'une manche à l'autre, dans le tissu"""
    m=TE.manche(x,y,z); t=1-m; a=((x/.40).frac()-.5).abs(); n=((z/.40).frac()); lo=((6.45-z)/1.35).max(0.).min(1.); f=(a*2-n).abs()*0+(n-(a*2)).sup(.0,.03); d=z+x*.30
    return [(t*f*z.inf(6.40),'#66722a'),(t*(n-(a*2)*1.0).sup(.62,.03)*z.inf(6.40),'#e6d9b4'),(t*(n+(1-lo)*1.1-(a*2)).inf(.55,.03)*z.inf(6.0),'#23290f'),((d-7.70).abs().inf(.055),'#ffab1f'),(ourlet(x,y,z)*(TE.bout(x,y,z)-.62).sup(0.),'#23290f'),(ourlet(x,y,z)*(TE.bout(x,y,z)-.60).abs().inf(.028),'#ffab1f'),(z.inf(5.12),'#ffab1f')]
def bas(x,y,z):
    """trois cerceaux crème fins sous un revers safran"""
    return [(z.sup(1.82),'#ffab1f'),(((z/.13).frac()-.5).abs().inf(.18,.03)*z.sup(1.30)*z.inf(1.69),'#e6d9b4')]
TE.T['ravi']=dict(haut=haut,short=TE.short('#56611d','#56611d','#ffab1f'),ch=bas)
