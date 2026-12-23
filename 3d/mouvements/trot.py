"""TROT : la course normale (demande de Kilyan, 23/12 à 16 h 51). Torse penché d'environ 13°, tête droite, épaules relâchées, mains à moitié ouvertes, visage calme.
clip(n) : n appuis enchaînés, mêmes réglages que course.clip. Pour un sprint : course.sprint (25° maximum)."""
from . import ap,A
TROT=dict(pas=4.,long=4.7,dur=2.5,avant=1.02,ecart=.34,buste=.19,poids=.80,H0=-.22,menton=-.03,yeux=(0,-.05),premier=1)
# coudes pliés à angle droit, mains entre la hanche et la poitrine : (derrière, milieu, devant)
BRAS=dict(main=((.52,-.10,-2.26),(.50,-1.18,-1.90),(.30,-1.74,-1.16)),coude=((.50,1,-.10),(.62,1,-.25),(.95,.9,-.45)),sens=((.05,-1,-.55),(-.10,-1,-.10),(-.18,-1,.30)))
def clip(n=3,expression='neutre',**k):
    s=dict(TROT,**k); P,L,v=s['pas'],s['long'],s['long']/s['pas']; Q={-1:[],1:[]}
    for i in range(-1,n+1): sd=s['premier'] if i%2==0 else -s['premier']; on=round(P*i-.4,4); Q[sd].append(ap(on,on+s['dur'],round(v*on+s['avant'],4),sd*s['ecart'],ampl=.74,hz=.62,att=.20))
    pf=[(-6.,-6*v),(-3.,-3*v)]+[(P*i,L*i) for i in range(n)]+[(P*n-.4,v*(P*n-.4))]
    return dict(appuis=Q,pistes=dict(pf=pf,pg=[(-6.,0)],cap=[(0,0)],dz=[(P*n,0)],buste=[(0,s['buste'])],menton=[(0,s['menton'])],yeux=[(0,s['yeux'])],course=[(0,.72)],bras=[(0,.80)]),visage=[(-9,expression)],mains=[(-9,'demi')],touches=[],sortie=(P*n,L*n,0.),poids=s['poids'],H0=s['H0'],bras=BRAS)
