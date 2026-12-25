"""Le gérant du snack : 38 ans, large, barbe noire fournie et bien taillée, cheveux courts épais, regard tranquille de celui qui a tout vu."""
from commun5 import *; import tenues5
F=([-1.2,-.85,-.62,-.48,-.25,.05,.30,.55,.80,1.2],[.600,.590,.56,.54,.52,.50,.46,.36,.24,.18]); BO=bord(F,.07,.0,.026)
PERSO=dict(cle='gerant',nom='Le gérant du snack',age=38,taille=1.78,yeux=dict(ex=.366,el=.372,hu=.082,hb=.064,tilt=-.012,ir=.104,irz=.000,irc=('#4a2d18','#1a0d06')),skin='#c69066',lip='#a55f52',hc='#120d0b',blush=.42,hair='epais_barbe',levres=1.02,cou_z=-.04,
    machoire=dict(gw=.895,gz=-.60,cz=-1.265,ov=(2.9,1.9),k=.10,ka=.32,ment=.270,ang=-1.04,ecart=.358,joue=(1.05,1.08,-.02),nez=dict(fond=1,l=.024,w=1.14,p=.034,pt=1.10,b=.036,r=1.10,ar=.046)),tete=(1.015,1.0,.995),
    sourcil=(.98,.000),sourcil_l=1.06,repos=dict(lu=.04,cl=.008,cr=.014),oreille=1.18,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.62,.60,.58,.56,.52,.42,.30,.24]),lf=.60,w=.78,yt=-.46,dt=.10,net=.05,co=-.05),barbe=dict(d=.96,vol=.080,h=-.030,fondu=.14,patte=.95,mou=1.,loin=2.2),beard='pleine',
    type='sweat',top='#e9e5da',topd='#cfc9ba',pants='#2b2f3a',shoe='#2b2f3a',sole='#f4f4f4',sw='#2b2f3a',lacets='#ffffff',col='#f2efe8',cou=.375,coup=.405,
    carrure=dict(ep=1.12,tx=1.14,ta=1.16,ty=1.12,br=1.20,cu=1.08),accessoires=[('rides',.20,.45,.35,.30),('nez_relief',-.385,1.25,.32,1.,1.2),('oreille_propre',),('dessin_oreille',.011),('sans_capuche','#cfc9ba'),('tablier','#a5302a'),('torchon',)],decals=[],expression='neutre')
CORPS=dict(yaw=.06,hipr=(0,.03,.02),chest=(-.02,-.02,.0),head=(-.01,-.05,-.06),handl=(-.50,-.22,-2.16),elbl=(-1,.45,-.1),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3),handr=(.72,-.18,-3.05),elbr=(1,.6,0),mainr='relax',footl=(-.60,.05,0,0,-.26),footr=(.66,-.20,0,0,.34))
SITU=dict(croises=1,yaw=.14,hip=(-.14,.0,-.03),hipr=(0,.04,.02),chest=(-.04,-.03,-.03),head=(-.02,.05,-.12),footl=(-.55,.05,0,0,-.22),footr=(.70,-.25,0,0,.34))          # bras croisés devant son snack (pose validée de l'attente)
CROISE=dict(handl=(1.16,-1.62,-1.34),handr=(-1.227,-1.22,-1.42))          # carrure plus large : les bras passent devant le torse
TRANQUILLE=dict(bi=.012,bo=-.004,ba=.2,lu=.30,ll=.20,mw=.225,cl=.034,cr=.058,grin=.25,gx=.15)
@K.coiffe
def epais_barbe(s,ch,n,I,rng,c):
    """cheveux courts, drus, coiffés vers le haut et l'avant, côtés fondus ; barbe pleine, bord fondu"""
    T=[lin(h) for h in('#0f0a08','#1c1411','#2b201b')]
    fl=lambda q,t,p:A(.35*math.sin(p[0]*5+p[1]*3),-.75+.9*float(B.ss1(-.2,.7,p[1])),.55-.9*t)
    L=peigne(BO,fl,T,rng,2600,(.09,.24),(.010,.150),(.009,.014),-.3,.02,[lin('#8d8781')],(.012,4.),.16)
    return [dessous4(s,n,I,BO,'#0b0705',.030,.30),teintees(L,n+'meches',I+2,rough=.42,spec=.45,M=5,fin=True)]
