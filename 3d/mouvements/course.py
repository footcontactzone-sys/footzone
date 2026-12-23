"""COURSE balle au pied : appui, poussée, phase en l'air. Validée le 22/12.
clip(n) : n appuis enchaînés. style='leger' (Mehdi) ou 'lourd' (Rayan : foulée plus longue, corps plus lourd)."""
from . import ap
LEGER=dict(pas=4.,long=6.16,dur=2.4,avant=1.5,ecart=.36,buste=.80,poids=1.,H0=-.30,menton=.04,yeux=(0,-.5),premier=1)
def clip(n=3,expression='concentration',balle=True,**k):
    s=dict(LEGER,**k); P,L,v=s['pas'],s['long'],s['long']/s['pas']; A={-1:[],1:[]}; T=[]
    for i in range(-1,n+1):                                                                  # appui i : pose à 4i - 0,4 ; touche de balle 0,6 image avant la pose
        sd=s['premier'] if i%2==0 else -s['premier']; on=round(P*i-.4,4); A[sd].append(ap(on,on+s['dur'],round(v*on+s['avant']-(.0 if i>=0 else .008),4),sd*s['ecart']))
        if balle and i>0: T.append(dict(t=P*i-1,pied=sd,dir=(1,0),g=0.,frein=.25 if i==n else .12))
    pf=[(-6.,-6*v),(-3.,-3*v)]+[(P*i,L*i) for i in range(n)]+[(P*n-.4,v*(P*n-.4))]
    return dict(appuis=A,pistes=dict(pf=pf,pg=[(-6.,0)],cap=[(0,0)],dz=[(P*n,0)],buste=[(0,s['buste']),(P*n-.5,s['buste'])],menton=[(0,s['menton']),(P*n,s['menton'])],yeux=[(0,s['yeux'])]),visage=[(-9,expression)],mains=[(-9,'poing')],touches=T,sortie=(P*n,L*n,0.),poids=s['poids'],H0=s['H0'])

def sprint(n=3,buste=.38,**k):
    """la même course pour les sprints, torse penché de 25° au maximum (demande de Kilyan, 23/12). clip() reste tel quel pour les vidéos terminées."""
    return clip(n,buste=min(buste,.38),**k)
