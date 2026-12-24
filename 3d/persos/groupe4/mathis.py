"""Mathis : 24 ans, traits marqués, nez un peu dévié, yeux gris bleu, crâne ras blond platine, courte barbe châtain clair."""
from commun4 import *
PERSO=dict(cle='mathis',nom='Mathis',age=24,taille=1.81,yeux='mathis',skin='#e3ae8b',lip='#b56a60',hc='#7a5632',blush=.42,hair='ras_platine',levres=.90,cou_z=.0,
    machoire=dict(gw=.850,gz=-.56,cz=-1.265,ov=(2.75,1.80),k=.08,ka=.27,ment=.270,ang=-1.04,ecart=.358,joue=(.99,.92,.06),nez=dict(fond=1,l=.030,w=1.0,p=.022,pt=1.06,b=.020,r=1.02,ar=.042)),tete=(.985,1.0,1.015),
    sourcil=(.92,-.018),sourcil_l=1.0,repos=dict(ba=-.30,bi=-.010,cl=.006,cr=.022),oreille=1.02,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.44,.32,.28,.18,-.06,-.20,-.28]),lf=.50,w=.20,yt=-.50,dt=.14,net=.05,irr=.01,co=-.02,d=.42),barbe=dict(d=.78,vol=.018,h=-.05,fondu=.18,patte=.85,mou=.92),
    type='maillot',top='#111a3f',topd='#ff7f6b',pants='#111a3f',shoe='#f4f6fb',sole='#ff7f6b',sw='#111a3f',lacets='#ff7f6b',chaussettes='#ff7f6b',col='#ff7f6b',ep_col=.066,cou=.330,coup=.372,
    carrure=dict(ep=1.04,tx=1.02,ta=.94,br=1.08,cu=1.06),accessoires=[('sous_manche',),('sous_short',),('doublure',),('numero',4,'#ffffff')],decals=[],expression='neutre')
@K.coiffe
def ras_platine(s,ch,n,I,rng,c):
    """tondu à quelques millimètres, décoloré platine, racines plus foncées visibles au bord"""
    sourcils(s,'#8a6238',n); F=([-1.2,-.66,-.60,-.53,-.44,-.30,-.16,-.02,.16,.34,.60,.90,1.2],[.475,.470,.42,.25,.13,.02,-.04,.10,.26,.16,-.06,-.22,-.30]); BO=bord(F,.035,.0,.007)
    return [ras_net(s,n,I,BO,lambda y:np.interp(y,[-.66,-.50,-.25,.1,.6,1.2],[.045,.060,.16,.22,.26,.26]),'#94702f','#f4e4a4',.46)]

SITU=dict(yaw=.18,hipr=(0,.06,.05),chest=(-.03,-.04,-.05),head=(.02,.06,-.10),handl=(-.26,-.10,-2.12),elbl=(-1,.30,-.05),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3),handr=(.26,-.10,-2.12),elbr=(1,.30,-.05),mainr='poing',handdr=(-.75,-.30,-.45),handxr=(-.2,-.9,.3),footl=(-.55,.15,0,0,-.22),footr=(.62,-.40,0,0,.32))
BALLON=(1.55,-.70)
def haut(x,y,z):
    """bleu nuit ; grands traits de pinceau corail et blanc cassé qui montent en biais depuis le bas"""
    m=TE.manche(x,y,z); t=1-m; d=z-x*.75; lim=6.55-x*.55; k=(z-lim); g=((d/.46).frac()-.5).abs(); g2=((d/.46+.5).frac()-.5).abs(); mont=((6.9-z)/1.9).max(0.).min(1.); return [(t*(g-mont*.26).inf(0.,.03)*k.inf(0.,.03),'#ff7f6b'),(t*(g2-mont*.075).inf(0.,.03)*k.inf(-.12,.03),'#fbeee6'),(t*g.inf(.05,.02)*k.inf(.28,.03)*k.sup(0.),'#2b3f85'),((x.abs()+z*.07-1.594).abs().inf(.022)*z.sup(6.4),'#ff7f6b'),(ourlet(x,y,z)*TE.bout(x,y,z).sup(.90),'#ff7f6b'),(z.inf(5.12),'#111a3f')]
def bas(x,y,z):
    """chaussettes corail, revers bleu nuit, chevron bleu nuit sur le tibia"""
    return [(z.sup(1.80),'#111a3f'),((z-1.55-x*0).abs().inf(.045),'#111a3f'),((z-1.38).abs().inf(.022),'#fbeee6')]
TE.T['mathis']=dict(haut=haut,short=TE.short('#ff7f6b','#ff7f6b','#fbeee6'),ch=bas)
