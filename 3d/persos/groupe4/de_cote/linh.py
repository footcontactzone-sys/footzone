"""Linh, l'ailière : 20 ans, visage doux et fin, coupe loup noire (dégradé long, frange rideau), regard vif."""
from commun3 import *
F=([-1.2,-.80,-.62,-.46,-.32,-.20,-.10,.06,.22,.34,.50,.75,1.2],[.70,.640,.530,.400,.270,.15,.07,.13,.11,-.05,-.30,-.50,-.60])
PERSO=dict(cle='linh',nom="Linh, l'ailière",age=20,taille=1.60,skin='#ecc3a0',lip='#c0625f',hc='#0f0c0d',blush=.55,hair='coupe_loup',cou_z=-.12,seuil=1.,cou=.220,coup=.258,tete=(.930,.965,.975),
    visage=dict(wx=(.07,.255,.420,.585,.722,.822,.862,.888,.900),joue=(.462,-.62,-.360,.300,.262,.245),menton=(0.,-.765,-1.005,.190,.108,.105),
        ex=.390,el=.386,hu=.082,hb=.072,tilt=.052,ir=.106,irz=.004,nez=dict(p=-.022,l=-.018,w=1.12,r=.92,c=.020,dos=.86),lz=-.655,lw=.166,lh=.054,lb=.076,lp=.9,sourire=.022,bz0=.246,bfin=.232,barc=.040,bep=.027,bx=(.185,.655),encre='#07040c',trait=1.22,monte=.004,irc=('#3a2013','#140a06')),
    type='maillot',top='#f2f4f8',topd='#e0457b',pants='#e0457b',shoe='#5ad1e6',sole='#2a1430',sw='#2a1430',lacets='#ffffff',chaussettes='#f2f4f8',col='#e0457b',ep_col=.070,
    carrure=dict(ep=.78,tx=.83,ta=.78,ha=.93,ty=.88,br=.72,cu=.88,buste=.07),main=.88,pied=.90,racines=racines(F,.012,.70),longueurs=('meches',),souplesse=.45,accessoires=[],decals=[],expression='contente')
@K.coiffe
def coupe_loup(s,ch,n,I,rng,c):
    """couches courtes sur le dessus, frange rideau ouverte au milieu, pointes légères qui rebiquent, nuque plus longue ; mèches fines"""
    L=[]; T=[lin(h) for h in('#0e0b0d','#1a1518','#241c22','#120e11')]
    for i,p in dirs(1500,-.62):
        e=p[2]-ligne(p,F)
        if e<0: continue
        x,y,z=p; sg=1. if x>.03*math.sin(i) else -1.; av=float(B.ss1(-.10,-.62,y)); ar=float(B.ss1(.15,.70,y)); ho=float(B.ss1(.35,1.0,z)); lon=rng.uniform(.80,1.15)*(.92*av*(1-ar)+1.10*(1-av)*(1-ar)+1.55*ar)*(.80+.30*ho); j=rng.normal(0,.12,3)
        fl=lambda q,t,sg=sg,av=av,ar=ar,j=j:A(sg*(.95*(1-ar)+.25*ar)*(1-.35*t),-.55*av*(1-1.5*t)+.55*ar+.12*(1-av)*(1-ar),-.35-.7*t)+j*(1-t)
        h=(.030+.085*ho)*rng.uniform(.7,1.25); P=flux(p,fl,lon,lambda t,h=h:.012+h*math.sin(min(1,t*1.6+.15)*math.pi/2),18,.05,(.030*rng.uniform(.4,1.2),rng.uniform(3,6),rng.uniform(0,6))); t=np.linspace(0,1,18); d=nor(P[-1])*A(1,1,0); P=P+np.outer(np.clip(t-.70,0,1)**1.6*rng.uniform(.25,1.1),unit(d+A(0,0,.35)))
        dev=(P[:,1]<-.62)&(np.abs(P[:,0])<.50)&(P[:,2]<.36); P[:,0]=np.where(dev,np.sign(sg)*np.maximum(np.abs(P[:,0]),.50),P[:,0])          # le visage reste dégagé
        for _ in range(2): P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
        w=(.016+.022*ho)*rng.uniform(.8,1.3); L.append((P,effile(18,w*.45,.5,.05,.4),effile(18,w,.5,.06,.4),nor(P[8]),T[i%4]*rng.uniform(.8,1.5)))
    for sd in(-1,1):                                                               # frange rideau : part du milieu, balaie le front, finit à la pommette
        for g in range(26):
            u=np.linspace(0,1,20); k=g/25; x=sd*(.02+.05*k+(.50+.22*k)*np.sin(u*1.5)**1.1+.05*u*rng.normal(0,.5)); z=.94-.10*k*0-(.10+.55*k+.25*rng.uniform())*u**1.5-.36*u; X=[]
            for a,b in zip(x,z): yy=-math.sqrt(max(.02,1-min(.97,(a/.97)**2)))*.99; X.append(sur([a,yy,b],0))
            X=np.array(X); lift=.030+.075*np.sin(np.clip(u*1.1+.1,0,1)*np.pi*.9); X=np.array([sur(p,h) for p,h in zip(X,lift)]); X[:,1]-=.02*k; w=.024*rng.uniform(.7,1.2); L.append((X,effile(20,w*.45,.5,.05,.4),effile(20,w,.5,.06,.4),nor(X[9]),T[g%4]*rng.uniform(.9,1.6)))
    return [dessous(s,n,I,F,'#0b080a',.040,.36),teintees(L,n+'meches',I+2,rough=.36,spec=.6,M=5,fin=True)]
