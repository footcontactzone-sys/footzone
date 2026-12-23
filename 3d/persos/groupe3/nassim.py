"""Nassim, le petit : 17 ans, visage encore rond, boucles souples qui tombent sur le front, taper bas."""
from commun3 import *
PERSO=dict(cle='nassim',nom='Nassim',age=17,taille=1.64,yeux='nassim',
    skin='#d8a87f',lip='#bd7468',hc='#2c1a10',blush=.50,hair='boucles_tombantes',levres=1.02,cou_z=-.10,
    machoire=dict(gw=.800,gz=-.40,cz=-1.175,ov=(2.05,1.70),k=.12,ka=.34,ment=.200,ang=-.88,ecart=.366,joue=(1.02,1.10,-.03),nez=dict(fond=1,l=-.030,w=1.0,p=-.012,pt=.84,b=-.010,r=.98,u=.035)),tete=(.985,1.0,.965),
    sourcil=(.84,.020),sourcil_l=.96,repos=dict(bi=.018,ba=.2,cl=.010,cr=.014),oreille=1.10,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.56,.42,.32,.30,.22,.0,-.18,-.26]),lf=.63,w=.42,yt=-.50,dt=.14,net=.07),
    type='sweat',top='#d9b98a',topd='#6b3f24',pants='#4b3a30',shoe='#f3ede2',sole='#6b3f24',sw='#6b3f24',lacets='#6b3f24',cou=.255,coup=.305,
    carrure=dict(ep=.86,tx=.86,ta=.88,ha=.92,ty=.90,br=.82,cu=.88),accessoires=[],decals=[],expression='content')
@K.coiffe
def boucles_tombantes(s,ch,n,I,rng,c):
    """boucles larges et légères vers l'avant, frange bouclée irrégulière au-dessus des sourcils"""
    F=([-1.2,-.80,-.55,-.30,.10,.40,.70,.95,1.2],[.66,.60,.52,.44,.42,.32,.08,-.08,-.14]); L=[]; T=[lin(h) for h in('#2a190f','#3d2516','#553420','#331f12')]
    for i,p in dirs(300,-.30):
        e=p[2]-ligne(p,F)
        if e<0: continue
        k=float(B.ss1(-.03,.48,e))*(1-.30*float(B.ss1(.1,.7,p[1]))); av=float(B.ss1(.35,-.35,p[1])); haut=float(B.ss1(.50,1.0,p[2])); j=rng.normal(0,.30,3); sg=1. if p[0]>.15 else -1.
        LL=(.20+.30*k+.20*haut*av)*rng.uniform(.8,1.2); h=(.030+.15*k+.08*haut)*rng.uniform(.75,1.2); P=flux(p,lambda q,t,j=j,av=av,sg=sg:A(.30*sg*av+.5*np.sign(q[0])*(1-av)*.3,-1.*av+.35*(1-av),-.12*av-.9*(1-av)-.3*t)+j,LL,lambda t,h=h:.015+h*math.sin(min(1,t*1.0+.16)*math.pi*.68),12,-9)
        boucle_fine(L,P,(.034+.040*k)*rng.uniform(.85,1.2),LL*rng.uniform(2.6,3.6)+.4,rng.uniform(0,6),6,.0165+.005*k,T,rng,.30)
    for g in range(15):                                                            # frange
        x=-.62+1.24*g/14+rng.uniform(-.03,.03); y0=-math.sqrt(max(.05,1-(x/.97)**2)); bas=(.34,.44,.36,.50,.40,.33,.47,.38,.52,.36,.45,.34,.48,.39,.42)[g]; p=A(x*.85-.05,y0*.66,1.0); q=sur([x+.03,y0*.98,bas],.045); t=np.linspace(0,1,12); X=np.array([sur(p*(1-u)+q*u,.05+.17*math.sin(min(1,u*1.02+.14)*math.pi*.86)) for u in t])
        for m in range(2): boucle_fine(L,X+A((m-.5)*.055,-.02*m,.03*m),rng.uniform(.040,.058),rng.uniform(1.7,2.5),rng.uniform(0,6),6,.0185,T,rng,.30,.35)
    for i,p in dirs(900,-.35):                                                     # bord des tempes et de la nuque : petites mèches fines qui se fondent dans le dégradé
        e=p[2]-ligne(p,F)
        if not -.02<e<.16 or p[1]<-.45: continue
        P=flux(p,lambda q,t:A(rng.normal(0,.25),.25,-1.),rng.uniform(.06,.13),lambda t:.008+.022*math.sin(t*2.4),7); w=rng.uniform(.008,.013); L.append((P,effile(7,w*.6),effile(7,w),nor(P[3]),T[i%4]))
    return [dessous(s,n,I,(F[0],[.80,.76,.66]+F[1][3:]),'#1c110a',.050,.45),teintees(L,n+'meches',I+2,rough=.42,M=5,fin=True)]
