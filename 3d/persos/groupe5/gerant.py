"""Le gérant du snack : 38 ans, large, barbe noire fournie et bien taillée, cheveux courts épais, regard tranquille de celui qui a tout vu."""
from commun5 import *
F=([-1.2,-.85,-.62,-.48,-.25,.05,.30,.55,.80,1.2],[.600,.590,.54,.42,.34,.32,.24,.04,-.12,-.18]); BO=bord(F,.05,.0,.014)
PERSO=dict(cle='gerant',nom='Le gérant du snack',age=38,taille=1.78,yeux=dict(ex=.366,el=.372,hu=.082,hb=.064,tilt=-.012,ir=.104,irz=.000,irc=('#4a2d18','#1a0d06')),skin='#c69066',lip='#a55f52',hc='#120d0b',blush=.42,hair='epais_barbe',levres=1.02,cou_z=-.04,
    machoire=dict(gw=.895,gz=-.60,cz=-1.265,ov=(2.9,1.9),k=.10,ka=.32,ment=.270,ang=-1.04,ecart=.358,joue=(1.05,1.08,-.02),nez=dict(fond=1,l=.024,w=1.14,p=.034,pt=1.10,b=.036,r=1.10,ar=.046)),tete=(1.015,1.0,.995),
    sourcil=(.98,.000),sourcil_l=1.06,repos=dict(lu=.04,cl=.008,cr=.014),oreille=1.02,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.58,.46,.34,.30,.20,-.02,-.16,-.22]),lf=.60,w=.46,yt=-.50,dt=.12,net=.05,co=-.05),barbe=dict(d=.96,vol=.080,h=-.030,fondu=.14,patte=.95,mou=.96,loin=2.2),beard='pleine',
    type='maillot',top='#f2efe8',topd='#c0392b',pants='#2b2f3a',shoe='#2b2f3a',sole='#f4f4f4',sw='#2b2f3a',lacets='#ffffff',col='#f2efe8',cou=.375,coup=.405,
    carrure=dict(ep=1.12,tx=1.14,ta=1.16,ty=1.12,br=1.20,cu=1.08),accessoires=[('rides',.20,.45,.35,.30)],decals=[],expression='neutre')
TRANQUILLE=dict(bi=.012,bo=-.004,ba=.2,lu=.30,ll=.20,mw=.225,cl=.034,cr=.058,grin=.25,gx=.15)
@K.coiffe
def epais_barbe(s,ch,n,I,rng,c):
    """cheveux courts, drus, coiffés vers le haut et l'avant, côtés fondus ; barbe pleine en poils courts"""
    T=[lin(h) for h in('#0f0a08','#1c1411','#2b201b')]
    fl=lambda q,t,p:A(.35*math.sin(p[0]*5+p[1]*3),-.75+.9*float(B.ss1(-.2,.7,p[1])),.55-.9*t)
    L=peigne(BO,fl,T,rng,2600,(.09,.24),(.010,.150),(.009,.014),-.3,.02,[lin('#8d8781')],(.012,4.),.16); M=barbe_fine(s,c,rng,T+[lin('#3a2d26')],2600,(.075,.125),(.0055,.0095),.62,-.80)
    return [dessous4(s,n,I,BO,'#0b0705',.030,.40),teintees(L,n+'meches',I+2,rough=.42,spec=.45,M=5,fin=True),teintees(M,n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True),moustache(s,rng,T,520,.26,-.590,.60,(.06,.10),(.006,.0095),.018,.010)]
