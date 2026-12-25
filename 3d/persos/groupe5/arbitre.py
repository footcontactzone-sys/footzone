"""L'arbitre : 45 ans, visage long et osseux, rasé de près, raie sur le côté impeccable, tempes grises, sourcils froncés. Beaucoup trop sérieux."""
from commun5 import *; import tenues5
F=([-1.2,-.85,-.62,-.48,-.30,.05,.30,.55,.80,1.2],[.70,.685,.55,.34,.14,.12,.08,-.10,-.26,-.32]); BO=bord(F,.10,.0,.010,.54,.16); RAIE=.34
PERSO=dict(cle='arbitre',nom="L'arbitre",age=45,taille=1.83,yeux=dict(ex=.352,el=.340,hu=.072,hb=.060,tilt=.012,ir=.094,irz=.002,irc=('#5c7480','#26343c')),skin='#e0a98a',lip='#b06c60',hc='#4a3222',blush=.55,hair='raie_stricte',levres=.80,cou_z=.05,
    machoire=dict(gw=.800,gz=-.70,cz=-1.375,ov=(3.0,1.75),k=.06,ka=.22,ment=.255,ang=-1.10,ecart=.350,joue=(.92,.74,.12),nez=dict(fond=1,pont=1,l=.050,w=.94,p=.055,pt=.98,b=.050,r=.92,u=-.012,ar=.052)),tete=(.945,1.0,1.050),
    sourcil=(.84,-.014),sourcil_l=1.02,repos=dict(ba=-.35,bi=-.012),oreille=1.10,fondu=dict(ligne=(F[0],F[1]),lf=.68,w=.24,yt=-.50,dt=.12,net=.05,co=-.09,d=.75),barbe=dict(d=0.,vol=.0),
    type='maillot',top='#ffd21f',topd='#17171c',pants='#17171c',shoe='#17171c',sole='#f4f4f4',sw='#17171c',lacets='#ffffff',chaussettes='#17171c',col='#17171c',cou=.300,coup=.330,
    carrure=dict(ep=.98,tx=.94,ta=.94,br=.92,cu=.96),accessoires=[('rides',.60,.35,.45,.50),('sous_manche',),('sous_short',),('doublure',),('sifflet',),('carton',)],decals=[],expression='neutre')
CORPS=dict(yaw=.0,chest=(-.06,0,0),head=(.0,0,.0),handl=(-.62,-.05,-3.10),elbl=(-1,.6,0),mainl='poing',handr=(.36,-1.15,-.15),elbr=(.6,.2,-1.),mainr='poing',handdr=(.05,-.25,1.),handxr=(-.15,-1,-.1),footl=(-.55,.05,0,0,-.22),footr=(.55,.05,0,0,.22))
SITU=dict(yaw=-.20,hip=(0,.0,0),hipr=(0,.0,0),chest=(-.08,.03,-.04),head=(-.06,-.02,.06),handr=(.62,-.55,2.55),elbr=(1,.1,-.2),mainr='poing',handdr=(.02,-.10,1.),handxr=(-.15,-1,0),handl=(-1.02,-1.15,-1.40),elbl=(-.5,.6,-1.),mainl='ouverte',handdl=(-1,-.35,-.25),handxl=(.1,.15,-1),footl=(-.45,-.30,0,0,-.10),footr=(.48,.25,0,0,.26))          # carton rouge levé bien haut, l'autre main montre la sortie
SERIEUX=dict(bi=-.130,bo=.045,ba=-.45,lu=.24,ls=.34,ll=.18,fur=1.,nas=.35,mw=.205,cl=-.050,cr=-.044)
@K.coiffe
def raie_stricte(s,ch,n,I,rng,c):
    """raie nette, dessus couché sur le côté, chaque cheveu à sa place ; tempes grises"""
    T=[lin(h) for h in('#3a2618','#523723','#6b4a30')]; G=[lin(h) for h in('#a39b92','#c2bab0','#857b70')]; sourcils(s,'#4d3525',n)
    def fl(q,t,p):
        g=1. if p[0]>RAIE else -1.; c_=float(B.ss1(.45,.85,p[2])); return A(g*(.95*c_+.05),-.25*c_*(p[1]<0)+.45*(1-c_)+.35*c_*(p[1]>.2),-.10*c_-.75*(1-c_))
    gr=lambda p:.75*float(B.ss1(.50,.80,abs(p[0])))*float(B.ss1(.75,.35,p[2]))+.06
    L=peigne(BO,fl,T,rng,3000,(.16,.46),(.008,.085),(.009,.014),-.5,gr,G,(.008,3.),.045,lambda p:abs(p[0]-RAIE)<.012 and p[2]>.5 and p[1]<.45)
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.02,'#2f1f14',.018,.25),teintees(L,n+'meches',I+2,rough=.36,spec=.6,M=5,fin=True)]
