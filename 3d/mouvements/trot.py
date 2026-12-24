"""TROT : la course normale (demande de Kilyan, 23/12 à 16 h 51). Torse penché d'environ 13°, tête droite, épaules relâchées, mains à moitié ouvertes, visage calme.
clip(n) = naturel(n), le trot de tous les persos (validé par Kilyan le 24/12 à 14 h 30) : n appuis enchaînés, mêmes réglages que course.clip. Pour un sprint : course.sprint (25° maximum)."""
from . import ap,A
TROT=dict(pas=4.,long=4.7,dur=2.5,avant=1.02,ecart=.34,buste=.19,poids=.80,H0=-.22,menton=-.03,yeux=(0,-.05),premier=1)
# coudes pliés à angle droit, mains entre la hanche et la poitrine : (derrière, milieu, devant)
BRAS=dict(main=((.52,-.10,-2.26),(.50,-1.18,-1.90),(.30,-1.74,-1.16)),coude=((.50,1,-.10),(.62,1,-.25),(.95,.9,-.45)),sens=((.05,-1,-.55),(-.10,-1,-.10),(-.18,-1,.30)))
def ancien(n=3,expression='neutre',**k):
    """trot d'avant le 24/12 : gardé seulement pour les vidéos déjà finies"""
    s=dict(TROT,**k); P,L,v=s['pas'],s['long'],s['long']/s['pas']; Q={-1:[],1:[]}
    for i in range(-1,n+1): sd=s['premier'] if i%2==0 else -s['premier']; on=round(P*i-.4,4); Q[sd].append(ap(on,on+s['dur'],round(v*on+s['avant'],4),sd*s['ecart'],ampl=.74,hz=.62,att=.20))
    pf=[(-6.,-6*v),(-3.,-3*v)]+[(P*i,L*i) for i in range(n)]+[(P*n-.4,v*(P*n-.4))]
    return dict(appuis=Q,pistes=dict(pf=pf,pg=[(-6.,0)],cap=[(0,0)],dz=[(P*n,0)],buste=[(0,s['buste'])],menton=[(0,s['menton'])],yeux=[(0,s['yeux'])],course=[(0,.72)],bras=[(0,.80)]),visage=[(-9,expression)],mains=[(-9,'demi')],touches=[],sortie=(P*n,L*n,0.),poids=s['poids'],H0=s['H0'],bras=BRAS)
# ------------------------------------------------------------------ TROT NATUREL (demande de Kilyan, 24/12 à 14 h)
import math,numpy as np
NATUREL=dict(pas=4.,long=6.1,dur=2.5,avant=1.18,ecart=.30,buste=.187,poids=1.,H0=-.08,menton=-.03,yeux=(0,-.05),premier=1,rebond=.13)
D_=math.radians; L_=lambda a,b,c:(lambda x:float(np.interp(x,[-1.,0.,1.],[a,b,c])))
# x=-1 : bras derrière, 0 : le long des côtes, 1 : devant. epaule : angle du bras (derrière positif) ; coude : pliure ; ecarte : coude loin du corps ; rentre : main vers le milieu
ARTICULE=dict(epaule=L_(D_(62),D_(18),D_(-30)),coude=L_(D_(92),D_(88),D_(107)),ecarte=L_(.24,.21,.20),rentre=L_(.0,.0,.10))
def naturel(n=3,expression='neutre',**k):
    """trot naturel : bras depuis l'épaule, coude à 90°, jambe arrière tendue puis talon vers la fesse, foulée de 1,08 m, deux pieds en l'air un court moment, peu de haut-bas"""
    s=dict(NATUREL,**k); P,L,v=s['pas'],s['long'],s['long']/s['pas']; Q={-1:[],1:[]}
    for i in range(-1,n+1):
        sd=s['premier'] if i%2==0 else -s['premier']; on=round(P*i-.4,4); f=round(v*on+s['avant'],4); t0=on-(2*P-s['dur']); D=on-t0
        vol=[(t0+u*D,v*(t0+u*D)+rf,sd*g,z,pi,0.) for u,rf,g,z,pi in((.13,-2.75,.30,1.28,1.32),(.36,-1.72,.32,2.30,1.55),(.58,-.05,.32,1.72,1.05),(.80,1.45,.31,.78,.30),(.93,1.58,.30,.30,-.10))]
        Q[sd].append(ap(on,on+s['dur'],f,sd*s['ecart'],att=.16,talon=1.02,talon0=.42,vol=vol))
    pf=[(-6.,-6*v),(-3.,-3*v)]+[(P*i,L*i) for i in range(n)]+[(P*n-.4,v*(P*n-.4))]; dz=[]
    for i in range(-2,n+1): on=P*i-.4; dz+=[(on+.42*s['dur'],-s['rebond']),(on+s['dur']+(P-s['dur'])*.5,s['rebond'])]                    # au plus bas en plein appui, au plus haut les deux pieds en l'air
    return dict(appuis=Q,pistes=dict(pf=pf,pg=[(-6.,0)],cap=[(0,0)],dz=[q for q in dz if q[0]<P*n],calme=[(0,1.)],buste=[(0,s['buste'])],menton=[(0,s['menton'])],yeux=[(0,s['yeux'])],course=[(0,.80)],bras=[(0,1.)]),visage=[(-9,expression)],mains=[(-9,'demi')],touches=[],sortie=(P*n,L*n,0.),poids=s['poids'],H0=s['H0'],bras=dict(articule=ARTICULE),ecartement=5.0,tendu=.996,tissus=dict(ourlet=(15.,.95,.6,.08)))

clip=naturel
