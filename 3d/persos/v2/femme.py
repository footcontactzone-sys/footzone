# REFUSÉ par Kilyan le 22/12 (18 h 50) : ne plus utiliser. Remplacé par ../filles/visage.py
"""Base de visage féminin FootZone, construite à part (elle ne part pas du visage des hommes).
Le visage est défini par trois courbes selon la hauteur z : PF profil du milieu (front -> menton), PB arrière de la mâchoire, PW demi-largeur vue de face.
traits(...) renvoie les réglages d'un perso ; TRAITS contient un point de départ différent pour chacune (visages à faire après validation d'Inès).
Mesures en repère de tête : -y devant, z haut, yeux à z=-.02, bouche à z=-.755, menton vers z=-1.19."""
import numpy as np
from scipy.interpolate import PchipInterpolator
B=None
def init(b):
    global B; B=b; vieux=B.Face.pose
    def pose(s,E):
        vieux(s,E)
        if 'femme' in s.HM: yeux(s)
    B.Face.pose=pose
Z=np.array([-1.19,-1.12,-1.04,-.93,-.84,-.66,-.50,-.35,-.15,.05,.25])
PF=np.array([-.62,-.700,-.742,-.742,-.820,-.855,-.860,-.862,-.872,-.900,-.930])
PB=np.array([-.56,-.42,-.28,-.12,.00,.20,.36,.48,.58,.66,.70])
PW=np.array([0.09, 0.251, 0.387, 0.506, 0.626, 0.767, 0.771, 0.773, 0.821, 0.935, 0.925])
def lisse(z,Y): f=PchipInterpolator(Z,Y); return f(np.clip(z,Z[0],Z[-1])).astype(np.float32)
def tete(p,M):
    """front bombé sans arcade, joue pleine, mâchoire courte, petit menton rond"""
    ell,su,ss=B.ell,B.su,B.ss; F=M['femme']; q=dict(dict(menton=0.,lm=1.,lj=1.,front=0.,joue=0.,lev=0.,cz=0.),**F); x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.sqrt(x*x+1e-4)
    d=ell(p,(0,.06,.12),(.95,1.02,1.03)); d=su(d,ell(p,(0,-.445-q['front'],.36),(.52,.495,.36)),.30)
    bas=B.ss1(-.45,-1.05,z); zz=z-q['cz']*bas; w=lisse(zz,PW)*(1+(q['lj']-1)*B.ss1(-.2,-.75,z)+(q['lm']-1)*bas); yf=lisse(zz,PF)-q['menton']*np.exp(-((zz+1.05)/.10)**2); yb=lisse(zz,PB); yc=(yf+yb)/2; ry=(yb-yf)/2; n=2.25; arc=np.minimum(1.3*ax**2,.10)*np.exp(-((z+.79)/.30)**2); y_=y-arc                      # arrondi de la bouche : les lèvres tournent, on les voit de profil
    k=((ax/w)**n+(np.abs(y_-yc)/ry)**n)**(1/n); f=(k-1)*np.minimum(w,ry)*.92; f=B.smax(f,(Z[0]+q['cz']-z)*.9,.05); f=B.smax(f,z-.22,.20); d=su(d,f,.13)
    for s in(-1,1): d=su(d,ell(p,(s*.46,-.50,-.40),(.30+q['joue']*.4,.285+q['joue'],.25)),.20)
    ec=M.get('ecart',.36)
    for s in(-1,1): d=ss(d,ell(p,(s*(ec+.03),-1.035,-.02),(.27,.21,.20)),.14)                      # orbite douce, sans bord d'arcade
    d=su(d,ell(p,(0,-.668-q['menton'],-1.075+q['cz']),(.140*q['lm'],.108,.095)),.10)
    l=q['lev']                                                                                     # lèvres en relief, creux doux dessous
    d=su(d,ell(p,(0,-.830,-.692),(.195,.078+l,.056)),.045); return su(d,ell(p,(0,-.812,-.832),(.175,.083+l,.062)),.045)
def nez(p,q):
    """petit nez : arête douce légèrement creusée, bout rond un peu relevé. l longueur, w ailes, p avancée, c creux, r bout, u relevé"""
    cone,ell,su=B.cone,B.ell,B.su; q=dict(dict(l=0.,w=1.,p=0.,c=.018,r=1.,u=0.,dos=1.),**q); z1=-.335-q['l']+q['u']; y1=-.985-q['p']; P=[(-.838,.14,.060),(-.862+q['c']*.4,.0,.056),(-.892+q['c']-q['p']*.35,-.14,.055),(-.932+q['c']*.6-q['p']*.7,-.245-q['l']*.6+q['u']*.5,.062)]
    P=[(a,b,c*q['dos']) for a,b,c in P]; no=None
    for (a,b,c),(a2,b2,c2) in zip(P[:-1],P[1:]): t=cone(p,(0,a,b),(0,a2,b2),c,c2); no=t if no is None else su(no,t,.05)
    no=su(no,cone(p,(0,P[-1][0],P[-1][1]),(0,y1,z1),P[-1][2],.071*q['r']),.05)
    for s in(-1,1): no=su(no,ell(p,(s*.074*q['w'],y1+.068,z1-.036),(.060*(.5+.5*q['w']),.080,.056)),.045)
    return no
ANG=np.radians(20)
def _tourne(o,c,sd,pl=1.):
    v=(B.getv(o)-c)*np.array([1,pl,1]); a=ANG*sd; w=v.copy(); w[:,0]=v[:,0]*np.cos(a)-v[:,1]*np.sin(a); w[:,1]=v[:,0]*np.sin(a)+v[:,1]*np.cos(a); B.setv(o,w+c); return w+c
def prepare(s,ch,n,I):
    """cils et relief de l'oreille"""
    s.lash={sd:B.obj(n+'cil',np.zeros((7*7*5,3)),[tuple(i+k*35 for i in f) for k in range(7) for f in B.tube_faces(7,5)],B.mat(n+'cilm',vcol=True,rough=.5),I,np.c_[np.tile(B.lin('#140c0a'),(245,1)),np.zeros(245)]) for sd in(-1,1)}; s.lash_n=7
    O=list(s.lash.values()); oq=ch.c.get('oreille',1.); V=[];F=[];k=0
    y=np.linspace(-1,1,40); g=np.stack(np.meshgrid(np.linspace(.70,1.25,140,dtype=np.float32),np.linspace(-.35,.50,70,dtype=np.float32),np.linspace(-.5,.4,70,dtype=np.float32),indexing='ij'),-1); d=B.head_sdf(g,s.HM); d=OREILLE(g,1,oq,d); X=1.25-np.argmax((d<0)[::-1],0)*(.55/139)
    sx=lambda a,b:B.map_coordinates(X,[(np.asarray(a)+.35)/.85*69,(np.asarray(b)+.5)/.9*69],order=1)
    for sd in(-1,1):
        t=np.linspace(-.55,3.9,26); L=[(np.stack([.08+.150*oq*np.cos(t)*np.linspace(1,.92,26),-.02+.205*oq*np.sin(t)],1),.0105)]           # hélix
        t=np.linspace(0,1,14); L.append((np.stack([.08+oq*(.055+.05*np.sin(t*3.0)),-.05+oq*(.13-.27*t)],1),.0085)); t=np.linspace(0,1,9); L.append((np.stack([.08-oq*(.115-.045*np.sin(t*np.pi)),-.05+oq*(.05-.15*t)],1),.0085))
        for Q,r in L: P=np.c_[sd*(sx(Q[:,0],Q[:,1])+.002),Q]; u=np.linspace(0,1,len(P)); v=B.sweep(P,r*np.clip(np.sin(u*np.pi)*2.2,.15,1),None,6,(sd,0,0)); V.append(v); F+=[tuple(i+k for i in f) for f in B.tube_faces(len(P),6)]; k+=len(v)
    V=np.vstack(V); O.append(B.obj(n+'oreille',V,F,B.mat(n+'orm',vcol=True,rough=.7),I,np.c_[np.tile(s.sk*np.array([.42,.36,.40]),(len(V),1)),np.zeros(len(V))])); return O
def OREILLE(p,sd,oq,d):
    """petite oreille : ourlet, conque creusée, lobe"""
    e=B.ell(p,(sd*(.945+.02*oq),.08,-.02),(.115*oq,.215*oq,.270*oq)); e=B.su(e,B.ell(p,(sd*.955,.035,-.02-.235*oq),(.075*oq,.095*oq,.085*oq)),.06); e=B.ss(e,B.ell(p,(sd*(.955+.125*oq),.075,.0),(.075*oq,.140*oq,.185*oq)),.045); return B.su(d,e,.055)
def yeux(s):
    """l'oeil suit l'arrondi du visage (il reste visible de profil), cils courbés vers l'avant"""
    for sd in(-1,1):
        ex=sd*s.ec; c=np.array([ex,float(s.S(ex,-.02)[0])+.012,-.02])
        g=B.getv(s.gl[sd]); my=g[:,1].mean(); g[:,1]=(g[:,1]-my)*.30+my+.006; B.setv(s.gl[sd],g)                      # reflet plat : il ne cache plus l'iris de profil
        for o in(s.eye[sd],s.iris[sd],s.gl[sd],s.blanc[sd]): _tourne(o,c,sd,1.)
        _tourne(s.ll[sd],c,sd,.90); v=_tourne(s.cils[sd],c,sd,.90) if hasattr(s,'cils') else 0
        if hasattr(s,'cils'): v[:,1]=np.minimum(v[:,1],s.S(v[:,0],v[:,2])-.010); B.setv(s.cils[sd],v)
        L=_tourne(s.lu[sd],c,sd,.90).reshape(-1,s.NA,3)[-2]; L=L if sd>0 else L[::-1]; V=[]
        for j in range(s.lash_n):
            u=7.6+5.9*j/(s.lash_n-1); i=min(int(u),s.NA-2); b=L[i]*(1-u+i)+L[i+1]*(u-i)+[0,-.010,.004]; f=j/(s.lash_n-1); l=.034+.050*f; dr=np.array([sd*(.25+.75*f),-.95+.35*f,.05+.25*f]); dr/=np.linalg.norm(dr); t=np.linspace(0,1,7); V.append(B.sweep(b+np.outer(t*l,dr)+np.outer(t**2*l*.62,[0,0,1.]),np.linspace(.0105,.0022,7),None,5,(1,.2,.1)))
        B.setv(s.lash[sd],np.vstack(V))
def traits(ec=.375,nez=None,peau='#c98f62',lip='#a8444a',tete=(.965,.98,.985),oeil=(1.16,1.04,.20),sourcil=(.52,.060),levres=2.05,oreille=.80,cou=(.226,.262),repos=None,**f):
    """réglages d'un visage féminin : f = menton, lm (largeur menton), lj (largeur joues-mâchoire), front, joue, lev (relief des lèvres), cz (longueur du bas du visage)"""
    return dict(seuil=float(max(.03,.30*(B.lin(peau)@[.2126,.7152,.0722]))) if B else .1,femme=1,skin=peau,lip=lip,levres=levres,cils=1,tete=tete,oeil=oeil,sourcil=sourcil,oreille=oreille,cou=cou[0],coup=cou[1],repos=dict(dict(ba=.25,mw=.012,cl=.012,cr=.012,lu=.07),**(repos or {})),machoire=dict(femme=f,nezf=nez or {},ecart=ec,cz=-1.19+f.get('cz',0.),ang=-.80,ment=.15))
TRAITS=dict(                                                                   # points de départ, pas encore validés
    aminata=dict(peau='#5b3420',lip='#7d3230',ec=.385,nez=dict(w=1.30,p=-.020,c=.012,r=1.10,dos=1.06),levres=2.55,lev=.022,lj=1.02,lm=.95,joue=.020,tete=(.955,.98,1.02),oeil=(1.14,1.02,.26),sourcil=(.54,.070),front=.02),
    linh=dict(peau='#eec39f',lip='#b5544f',ec=.390,nez=dict(w=1.02,p=-.040,c=.020,r=.90,dos=.95,u=.01),levres=1.80,lev=-.004,lj=1.04,lm=.90,joue=.030,cz=.035,tete=(.985,.98,.955),oeil=(1.14,.86,.22),sourcil=(.50,.050),repos=dict(lu=.10)),
    chloe=dict(peau='#f2c7a8',lip='#c4605f',ec=.365,nez=dict(w=.92,p=.012,c=.004,r=.92,l=.030,dos=.95),levres=1.75,lev=-.006,lj=.96,lm=1.08,menton=.012,cz=-.030,tete=(.935,.98,1.03),oeil=(1.08,1.0,.12),sourcil=(.46,.055)),
    fatou=dict(peau='#4f2d1d',lip='#74302d',ec=.380,nez=dict(w=1.38,p=-.010,c=.008,r=1.18,dos=1.12),levres=2.45,lev=.018,lj=1.09,lm=1.16,joue=.030,tete=(1.0,.99,.985),oeil=(1.12,1.0,.14),sourcil=(.62,.045),cou=(.275,.310)),
    samira=dict(peau='#d7a57c',lip='#a9504c',ec=.370,nez=dict(w=.98,p=.030,c=-.012,r=.94,l=.025),levres=1.95,lev=.004,lj=1.0,lm=1.02,cz=.010,tete=(.955,.98,1.0),oeil=(1.20,1.06,.24),sourcil=(.64,.045)))
