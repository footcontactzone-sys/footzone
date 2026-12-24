"""Ravi, le milieu : 27 ans, d'origine indienne, cheveux noirs épais coiffés en arrière, barbe bien taillée, sourire franc."""
from commun4 import *
PERSO=dict(cle='ravi',nom='Ravi, le milieu',age=27,taille=1.78,yeux='ravi',skin='#a06c45',lip='#94534a',hc='#100b0a',blush=.18,hair='coiffe_arriere',levres=1.08,cou_z=.0,
    machoire=dict(gw=.850,gz=-.54,cz=-1.262,ov=(2.55,1.85),k=.09,ka=.29,ment=.262,ang=-1.05,ecart=.372,joue=(1.0,1.02,.02),nez=dict(fond=1,l=.040,w=1.10,p=.026,pt=1.06,b=.016,r=1.10,ar=.046,az=.036)),tete=(.990,1.0,1.010),
    sourcil=(1.16,.018),sourcil_l=1.05,repos=dict(ba=.30,cl=.016,cr=.016),oreille=1.04,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.50,.42,.40,.32,.10,-.08,-.16]),lf=.665,w=.40,yt=-.52,dt=.12,net=.05,irr=.03,co=-.13),barbe=dict(d=.92,vol=.040,h=-.08,fondu=.10,patte=.92,mou=.95,loin=1.5),
    type='maillot',top='#2b3f9e',topd='#f6c445',pants='#2b3f9e',shoe='#f6c445',sole='#141b3d',sw='#141b3d',lacets='#ffffff',chaussettes='#f6c445',col='#f6c445',ep_col=.064,cou=.318,coup=.355,
    carrure=dict(ep=1.03,tx=1.0,ta=.95,br=1.02,cu=1.02),accessoires=[],decals=[],expression='content')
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
    M=barbe_fine(s,c,rng,T[:3],1000)
    return [dessous4(s,n,I,BO,'#0b0808',.030,.40),teintees(L,n+'meches',I+2,rough=.32,spec=.7,M=5,fin=True),teintees(M,n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True)]
