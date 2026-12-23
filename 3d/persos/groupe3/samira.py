"""Samira, la capitaine : visage ovale et doux, voile de sport près de la tête, brassard."""
from commun3 import *
PERSO=dict(cle='samira',nom='Samira, la capitaine',age=26,taille=1.66,skin='#d7a57c',lip='#b25a55',hc='#24160f',blush=.42,hair='voile_sport',cou_z=-.14,seuil=1.,cou=.232,coup=.268,tete=(.935,.97,1.015),
    visage=dict(wx=(.08,.270,.430,.580,.712,.815,.860,.885,.900),pz=(-1.15,-1.10,-.97,-.83,-.70,-.55,-.42,-.20,.03,.22,.45),py=(-.60,-.745,-.852,-.850,-.900,-.910,-.905,-.892,-.902,-.952,-.940),joue=(.470,-.60,-.40,.300,.262,.250),menton=(0.,-.760,-1.010,.200,.110,.105),
        ex=.384,el=.402,hu=.086,hb=.070,tilt=.066,ir=.105,nez=dict(p=.030,l=.046,w=1.12,r=1.0,c=-.008,dos=1.18),lz=-.672,lw=.196,lh=.060,lb=.086,lp=1.3,sourire=.020,bz0=.238,bfin=.236,barc=.050,bep=.037,bx=(.170,.670),grain_b=1,encre='#07040c',trait=1.32,monte=.004),
    type='maillot',top='#7d1733',topd='#f3e4cf',pants='#f3e4cf',shoe='#f0b23c',sole='#4d0c1f',sw='#4d0c1f',lacets='#ffffff',chaussettes='#7d1733',col='#f3e4cf',ep_col=.075,
    carrure=dict(ep=.84,tx=.89,ta=.86,ha=1.02,ty=.92,br=.80,cu=.97,buste=.09),main=.90,pied=.92,racines=lambda x,y,z:0*x,accessoires=[('numero',8,'#f3e4cf')],decals=[],expression='determinee')
@K.coiffe
def voile_sport(s,ch,n,I,rng,c):
    """voile de sport : tissu lisse sur le crâne, bande cousue autour du visage, plis souples sous le menton, rentré dans le col"""
    import visage as VI; q=dict(s.q); ell,su,sst=B.ell,B.su,B.ss
    def corps(p):
        x,y,z=p[...,0],p[...,1],p[...,2]; d=VI.tete(p,q)-.055; d=su(d,ell(p,(0,.10,.14),(1.02,1.10,1.10)),.10); d=su(d,ell(p,(0,.08,-.10),(1.045,.46,.52)),.16)                       # épouse la tête, passe sur les oreilles
        d=su(d,ell(p,(0,.98,-.02),(.46,.40,.46)),.30)                                  # chignon sous le tissu
        g=B.cone(p,(0,.0,-.70),(0,.10,-1.45),.70,.54); d=su(d,g,.26); d=su(d,B.cone(p,(0,.10,-1.4),(0,.10,-2.4),.53,.52),.18); rr=np.interp(z,[-2.4,-2.0,-1.72,-1.50,-1.28,-1.1],[1.03,1.00,.92,.76,.60,.50]).astype(np.float32); d=su(d,np.maximum(np.maximum((np.hypot(x,(y-.05)/.93)-rr)*.78,z+1.15),-2.4-z),.12); a=np.arctan2(x,-(y-.1));                 # tombé souple par-dessus le col
        k=B.ss1(-.85,-1.30,z)
        pl=.030*np.sin(3.*(z*2.2+1.15*np.abs(a)**1.3)*2.1+.9*np.sin(2*a+.5))+.016*np.sin(8*a+z*3.); zy=.42*np.clip(y+.75,-.3,1.3); rid=sum(np.exp(-((z-h_-zy*f_)/.040)**2) for h_,f_ in((-1.31,.30),(-1.45,.55),(-1.60,.80))); d=d-.040*rid*B.ss1(.75,.35,np.abs(x))*B.ss1(-1.18,-1.30,z)*B.ss1(.75,.1,y)-.018*np.exp(-((z+.95-1.25*(y+.1))/.05)**2)*B.ss1(-.45,-.1,y)*B.ss1(.55,.2,y)*(np.abs(x)>.4); pl=pl*B.ss1(-1.75,-1.45,z)+.026*np.cos(8*a)*B.ss1(-1.35,-1.75,z); return d+pl*k*B.ss1(2.9,1.7,np.abs(a))-.010*np.sin(4*z+5*a)*(1-k)*B.ss1(.35,.8,y)
    CE,RE=A(0,-1.05,-.275),A(1.14,.93,.945); ouv=lambda p:ell(p,CE,RE)                 # ouverture : front, tempes, joues, sous le menton, en une seule courbe douce
    G=B.grid((-1.35,-1.35,-2.45),(1.35,1.55,1.40),.030); p=G[0]; d=corps(p); vis=ouv(p); d2=B.ss(d,vis,.035); d2=np.maximum(np.maximum(d2,-(corps(p)+.095)),-1.93-.12*B.ss1(.1,-.7,p[...,1])+.012*np.sin(6*p[...,0]+1)-p[...,2])           # coque creuse : le visage reste libre dedans
    m=B.mat(n+'voile','#4a0b20',rough=.75,spec=.2,tissu='molleton',k=1.4); O=[B.obj(n+'voile',*B.mesh(d2,G[1],.030),m,I+5)]
    # bande cousue le long de l'ouverture + deux coutures
    P=[]; f=np.linspace(.15,1.45,500)
    for a in np.linspace(0,2*math.pi,121):
        X=CE+RE*np.stack([np.sin(f)*math.cos(a),np.cos(f),np.sin(f)*math.sin(a)],1); h=corps(X.astype(np.float32))>0; P.append(X[np.argmax(h)])
    P=np.array(P); P[-1]=P[0]
    for _ in range(6): P[:-1]=(np.roll(P[:-1],1,0)+2*P[:-1]+np.roll(P[:-1],-1,0))/4
    P[-1]=P[0]; M=[P]
    O.append(B.tubes([(M[0]+A(0,.004,0),.042)],B.mat(n+'bande','#8f2442',rough=.8),n+'bande',I+6,10,(0,-1,.1)))
    return O
