"""Samira, la capitaine : visage ovale et doux, voile de sport près de la tête, brassard."""
from commun3 import *
PERSO=dict(cle='samira',nom='Samira, la capitaine',age=26,taille=1.66,skin='#d7a57c',lip='#b25a55',hc='#24160f',blush=.42,hair='voile_sport',cou_z=-.14,seuil=1.,cou=.232,coup=.268,tete=(.935,.97,1.015),
    visage=dict(wx=(.08,.270,.430,.580,.712,.815,.860,.885,.900),pz=(-1.15,-1.10,-.97,-.83,-.70,-.55,-.42,-.20,.03,.22,.45),py=(-.60,-.745,-.852,-.850,-.900,-.910,-.905,-.892,-.902,-.952,-.940),joue=(.470,-.60,-.40,.300,.262,.250),menton=(0.,-.760,-1.010,.200,.110,.105),
        ex=.384,el=.402,hu=.086,hb=.070,tilt=.066,ir=.105,nez=dict(p=.030,l=.046,w=1.12,r=1.0,c=-.008,dos=1.18),lz=-.672,lw=.196,lh=.060,lb=.086,lp=1.3,sourire=.020,bz0=.238,bfin=.236,barc=.050,bep=.037,bx=(.170,.670),grain_b=1,oreille=.20,encre='#07040c',trait=1.32,monte=.004),
    type='maillot',top='#7d1733',topd='#f3e4cf',pants='#f3e4cf',shoe='#f0b23c',sole='#4d0c1f',sw='#4d0c1f',lacets='#ffffff',chaussettes='#7d1733',col='#f3e4cf',ep_col=.075,
    carrure=dict(ep=.84,tx=.89,ta=.86,ha=1.02,ty=.92,br=.80,cu=.97,buste=.09),main=.90,pied=.92,racines=lambda x,y,z:0*x,accessoires=[('sous_manche',),('sous_short',),('doublure',),('brassard_cap',),('numero',8,'#f3e4cf')],decals=[],expression='determinee')
@K.coiffe
def voile_sport(s,ch,n,I,rng,c):
    """voile de sport : tissu souple tendu sur la tête, bord fin autour du visage, plis fins sous le menton et dans le cou"""
    import visage as VI; q=dict(s.q); ell,su,sst=B.ell,B.su,B.ss
    def plis(p):
        """creux des plis (0 à 1) : en U sous le menton, en éventail du menton vers la nuque ; pas pareils des deux côtés"""
        x,y,z=p[...,0],p[...,1],p[...,2]; a=np.arctan2(x,-(y-.1)); b=np.abs(a); g=x>0; creux=lambda t:(1-np.abs(np.sin(t)))**2.2
        U=creux(11.5*(z-.30*a*a+.05*np.sin(2.3*a+.7))+.12*np.sin(5*a)+.9); phi=np.arctan2(z+1.02,b*.95+.12); V=creux(np.where(g,9.5,8.2)*phi+np.where(g,.5,1.7)+.5*np.sin(1.7*b)); k=B.ss1(.50,1.05,b); r=np.hypot(b*.9,z+1.1)
        return U*(1-k)*B.ss1(-1.16,-1.30,z)*(1-.45*np.exp(-((a-.25)/.3)**2))+V*k*1.25*B.ss1(.30,.65,r)*B.ss1(.10,-.45,z)*(.35+.65*B.ss1(2.9,1.6,b))
    CE,RE=A(0,-1.05,-.275),A(1.14,.93,.945); ouv=lambda p:ell(p,CE,RE)                 # ouverture : front, tempes, joues, sous le menton, en une seule courbe douce
    def corps(p,pl=True):
        x,y,z=p[...,0],p[...,1],p[...,2]; d=VI.tete(p,q)-.026; d=su(d,ell(p,(0,.20,.13),(.955,.945,1.045)),.10); d=su(d,ell(p,(0,.10,-.12),(.975,.36,.42)),.16)       # tendu sur la tête, juste l'épaisseur du tissu et des cheveux attachés
        d=su(d,B.cone(p,(0,.0,-.72),(0,.10,-1.45),.64,.52),.24); d=su(d,B.cone(p,(0,.10,-1.4),(0,.10,-2.4),.53,.52),.16); d=su(d,B.cone(p,(0,.36,-.98),(0,.44,-2.1),.42,.47),.22); rr=np.interp(z,[-2.4,-2.0,-1.72,-1.50,-1.28,-1.1],[1.02,.98,.89,.73,.58,.48]).astype(np.float32); d=su(d,np.maximum(np.maximum((np.hypot(x,(y-.05)/.93)-rr)*.78,z+1.15),-2.4-z),.14)                                       # tombé souple par-dessus le col
        return np.minimum(d-.012*B.ss1(-1.1,-1.4,z)+.050*plis(p)*B.ss1(.03,.22,ouv(p)),VI.tete(p,q)-.016) if pl else d          # un pli ne descend jamais jusqu'à la peau
    H_=.024; G=B.grid((-1.2,-1.30,-2.40),(1.2,1.35,1.30),H_); p=G[0]; d=corps(p); d2=B.ss(d,ouv(p),.030); d2=np.maximum(np.maximum(d2,-(corps(p,False)+.090)),-1.93-.12*B.ss1(.1,-.7,p[...,1])+.02*np.sin(3*p[...,0]+1)-p[...,2])           # coque creuse : le visage reste libre dedans
    v,f=B.mesh(d2,G[1],H_); v=v.astype(np.float32); cr=(plis(v)*B.ss1(.03,.22,ouv(v)))[:,None]; tis=lin('#5a1029')*(1-.62*cr)*(1+.10*np.sin(23*v[:,2:3]+17*v[:,:1]))
    O=[B.obj(n+'voile',v,f,B.mat(n+'voile',vcol=True,rough=.85,spec=.12),I+5,tis)]
    # ourlet : un simple bord de tissu replié, fin, posé sur la peau
    P=[]; f_=np.linspace(.15,1.45,500)
    for a in np.linspace(0,2*math.pi,121):
        X=CE+RE*np.stack([np.sin(f_)*math.cos(a),np.cos(f_),np.sin(f_)*math.sin(a)],1); h=corps(X.astype(np.float32),False)>0; P.append(X[np.argmax(h)])
    P=np.array(P); P[-1]=P[0]
    for _ in range(6): P[:-1]=(np.roll(P[:-1],1,0)+2*P[:-1]+np.roll(P[:-1],-1,0))/4
    P[-1]=P[0]; O.append(B.tubes([(P+A(0,.012,0),.017)],B.mat(n+'ourlet','#74183a',rough=.85),n+'ourlet',I+5,8,(0,-1,.1))); return O

SITU=dict(yaw=.12,hipr=(0,.03,.04),chest=(-.03,-.03,.04),head=(-.02,.05,-.30),handr=(1.35,-2.05,-.35),elbr=(.8,.5,-1),mainr='ouverte',handdr=(.50,-.85,.06),handxr=(-.3,.1,-1),handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4),footl=(-.62,.10,0,0,-.26),footr=(.60,-.28,0,0,.30))
def haut(x,y,z):
    """fines rayures ton sur ton, chevron crème sur la poitrine"""
    m=TE.manche(x,y,z); t=1-m; v=z-x.abs()*.32; return [(t*((x/.17).frac()-.5).abs().inf(.09,.03),'#6a1029'),(t*(v-6.42).abs().inf(.085),'#f3e4cf'),(t*(v-6.24).abs().inf(.026),'#d98a9a'),(ourlet(x,y,z)*TE.bout(x,y,z).sup(.96),'#f3e4cf'),(ourlet(x,y,z)*(TE.bout(x,y,z)-.89).abs().inf(.018),'#d98a9a'),(z.inf(5.12),'#f3e4cf')]
TE.T['samira']=dict(haut=haut,short=TE.short('#f3e4cf','#7d1733','#7d1733'),ch=TE.chausse('#f3e4cf','#f3e4cf'))
