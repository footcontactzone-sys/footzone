"""Mathis : 24 ans, traits marqués, nez un peu dévié, yeux gris bleu, crâne ras blond platine, courte barbe châtain clair."""
from commun4 import *
PERSO=dict(cle='mathis',nom='Mathis',age=24,taille=1.81,yeux='mathis',skin='#e3ae8b',lip='#b56a60',hc='#7a5632',blush=.42,hair='ras_platine',levres=.90,cou_z=.0,
    machoire=dict(gw=.850,gz=-.56,cz=-1.265,ov=(2.75,1.80),k=.08,ka=.27,ment=.270,ang=-1.04,ecart=.358,joue=(.99,.92,.06),nez=dict(fond=1,l=.030,w=1.0,p=.022,pt=1.06,b=.020,r=1.02,ar=.042)),tete=(.985,1.0,1.015),
    sourcil=(.92,-.018),sourcil_l=1.0,repos=dict(ba=-.30,bi=-.010,cl=.006,cr=.022),oreille=1.02,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.44,.32,.28,.18,-.06,-.20,-.28]),lf=.50,w=.20,yt=-.50,dt=.14,net=.05,irr=.01,co=-.02,d=.42),barbe=dict(d=.78,vol=.018,h=-.05,fondu=.18,patte=.85,mou=.92),
    type='maillot',top='#ffd23f',topd='#3a2a78',pants='#3a2a78',shoe='#ffffff',sole='#3a2a78',sw='#3a2a78',lacets='#3a2a78',chaussettes='#3a2a78',col='#3a2a78',ep_col=.066,cou=.330,coup=.372,
    carrure=dict(ep=1.04,tx=1.02,ta=.94,br=1.08,cu=1.06),accessoires=[],decals=[],expression='neutre')
@K.coiffe
def ras_platine(s,ch,n,I,rng,c):
    """tondu à quelques millimètres, décoloré platine, racines plus foncées visibles au bord"""
    sourcils(s,'#8a6238',n); F=([-1.2,-.66,-.60,-.53,-.44,-.30,-.16,-.02,.16,.34,.60,.90,1.2],[.475,.470,.42,.25,.13,.02,-.04,.10,.26,.16,-.06,-.22,-.30]); BO=bord(F,.035,.0,.007)
    return [ras_net(s,n,I,BO,lambda y:np.interp(y,[-.66,-.50,-.25,.1,.6,1.2],[.045,.060,.16,.22,.26,.26]),'#94702f','#f4e4a4',.46)]
