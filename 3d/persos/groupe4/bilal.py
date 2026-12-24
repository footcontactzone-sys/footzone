"""Bilal, le dribbleur : 21 ans, petit et vif, peau mate, cheveux noirs courts et ondulés avec un taper, fine moustache."""
from commun4 import *
PERSO=dict(cle='bilal',nom='Bilal, le dribbleur',age=21,taille=1.67,yeux='bilal',skin='#c0905f',lip='#ab6153',hc='#0f0b0a',blush=.26,hair='ondules_taper',levres=1.10,cou_z=-.08,
    machoire=dict(gw=.765,gz=-.40,cz=-1.225,ov=(1.9,1.60),k=.09,ka=.30,ment=.158,ang=-.92,ecart=.370,joue=(1.04,.98,.06),nez=dict(fond=1,l=.024,w=.90,p=.030,pt=.96,b=.034,r=.90,ar=.050)),tete=(.970,1.0,.985),
    sourcil=(.86,.026),sourcil_l=1.06,repos=dict(ba=.35,bi=-.008,bo=.020,cl=.006,cr=.030),oreille=1.02,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.64,.62,.60,.58,.50,.28,.10,.02]),lf=.64,w=.58,yt=-.50,dt=.12,net=.05,irr=.02,co=-.09),barbe=dict(d=.55,vol=.0,h=-1.2,patte=.0,mou=.70),
    type='maillot',top='#e8552d',topd='#fff3dc',pants='#262b36',shoe='#fff3dc',sole='#262b36',sw='#262b36',lacets='#e8552d',chaussettes='#e8552d',col='#fff3dc',ep_col=.064,cou=.270,coup=.315,
    carrure=dict(ep=.93,tx=.90,ta=.88,ha=.95,ty=.92,br=.90,cu=1.0),accessoires=[],decals=[],expression='neutre')
@K.coiffe
def ondules_taper(s,ch,n,I,rng,c):
    """vagues courtes couchées vers l'avant et sur un côté : les mèches voisines ondulent ensemble ; tempes et nuque en taper ; moustache en poils fins"""
    F=([-1.2,-.85,-.62,-.48,-.25,.05,.30,.55,.80,1.2],[.655,.645,.62,.60,.60,.58,.50,.32,.14,.06]); BO=bord(F,.09,.0,.014); T=[lin(h) for h in('#0e0a09','#1d1613','#2c221d','#151010')]; L=[]
    for i,p in dirs(1700,-.25):
        e=float(BO(*p))
        if e<rng.uniform(-.02,.03): continue
        k=float(B.ss1(-.02,.32,e)); haut=float(B.ss1(.45,1.0,p[2])); av=float(B.ss1(.35,-.40,p[1])); ar=float(B.ss1(.20,.75,p[1])); j=rng.normal(0,.07,3)
        fl=lambda q,t,j=j,av=av,ar=ar:A(.62*av*(1-.3*t)+.10*ar*np.sign(q[0]),-.80*av*(1-.55*t)-.25*(1-av)+.35*ar,.20*av-.55*(1-av)-.35*t)+j
        l=(.12+.26*k+.14*haut*av)*rng.uniform(.8,1.2); h=(.006+(.020+.150*haut)*k)*rng.uniform(.75,1.2); P=flux(p,fl,l,lambda t,h=h:.010+h*math.sin(min(1,t*1.1+.2)*math.pi*.74),18)
        t=np.linspace(0,1,18); lat=unit(np.cross(P[-1]-P[0],nor(p))); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; ph=p[0]*4.6-p[1]*7.5+.6*math.sin(p[0]*5+p[1]*4); am=(.022+.052*k)*rng.uniform(.8,1.2); o=np.sin(s_*15+ph); P=P+np.outer(am*t**.5*o,lat)+np.outer((.010+.044*k*haut)*np.cos(s_*15+ph),nor(p))
        P[:,2]=np.where(P[:,1]<-.55,np.maximum(P[:,2],rng.uniform(.50,.66)),P[:,2]); w=(.010+.017*k)*rng.uniform(.8,1.25); L.append((P,effile(18,w*.55,.45,.10,.4),effile(18,w,.45,.12,.4),nor(P[8]),(T[i%4]*rng.uniform(.75,1.5))[None]*(1+.55*np.clip(np.cos(s_*15+ph),0,1))[:,None]))
    M=[]; v=s.v0                                                                   # moustache fine
    from scipy.spatial import cKDTree; m=np.where((v[:,1]<-.55)&(np.abs(v[:,0])<.34)&(v[:,2]<-.40)&(v[:,2]>-.80))[0]; t_=cKDTree(v[m][:,[0,2]])
    for i in range(230):
        x=rng.uniform(-.235,.235); a=abs(x)
        if a<.018: continue
        z=-.600-.55*a**1.5+rng.normal(0,.011); q=v[m][t_.query([x,z],k=4)[1]].mean(0); D=unit(A(np.sign(x)*(.45+1.6*a),-.05,-1.)); l=rng.uniform(.045,.075); u=np.linspace(0,1,5); X=q+A(0,-.004,0)+np.outer(u*l,D)+np.outer(np.sin(u*2.4)*.008,A(0,-1,0)); w=rng.uniform(.0045,.0075); M.append((X,w*.6*(1.05-u),w*(1.05-u),A(0,-1,0),T[i%3]))
    return [dessous4(s,n,I,BO,'#0b0807',.030,.40),teintees(L,n+'meches',I+2,rough=.38,spec=.55,M=5,fin=True),teintees(M,n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True)]
