"""Figurant : TOUJOURS de dos ou flou, jamais de face. Ce n'est pas un des 22 persos. Sweat gris chiné, jogging noir, cheveux noirs ras en dégradé."""
from commun4 import *
PERSO=dict(cle='figurant',nom='Figurant',age=25,taille=1.79,yeux='figurant',skin='#b07a50',lip='#96584a',hc='#120d0b',blush=.15,hair='ras_figurant',levres=1.0,cou_z=0.,
    machoire=dict(gw=.83,gz=-.48,cz=-1.25,ov=(2.2,1.75),k=.10,ka=.30,ment=.22,ang=-1.0,ecart=.368,joue=(1.,1.,0.),nez=dict(fond=1,l=.02,w=1.0,p=.02,pt=1.,b=0.,r=1.)),tete=(.985,1.0,1.0),
    sourcil=(1.,.0),oreille=1.02,fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.50,.42,.38,.24,.0,-.18,-.24]),lf=.62,w=.45,yt=-.50,dt=.12,net=.05),
    type='sweat',top='#8d95a3',topd='#5b6270',pants='#1a1d26',shoe='#f2f4f8',sole='#8d95a3',sw='#5b6270',lacets='#8d95a3',cou=.300,coup=.345,carrure=dict(ep=1.02,tx=1.,ta=.98),barbe=dict(d=.0,vol=.0,h=-1.2,patte=.0,mou=0.),accessoires=[],decals=[],expression='neutre')
@K.coiffe
def ras_figurant(s,ch,n,I,rng,c):
    F=([-1.2,-.80,-.60,-.48,-.30,.05,.30,.60,.90,1.2],[.62,.61,.52,.36,.28,.26,.14,-.06,-.22,-.28]); return [ras_net(s,n,I,bord(F,.06,.0,.006),lambda y:np.interp(y,[-.7,-.4,.1,.6,1.2],[.05,.20,.34,.40,.42]),'#0c0908','#2a211c',.85,.030)]
