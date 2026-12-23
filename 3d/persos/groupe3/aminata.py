"""Aminata, la buteuse : pommettes hautes, lèvres pleines, longues tresses fines tirées en arrière, quelques anneaux dorés."""
from commun3 import *
F=([-1.2,-.90,-.78,-.62,-.46,-.32,-.20,-.10,.06,.22,.34,.50,.75,1.2],[.725,.690,.640,.520,.380,.255,.13,.06,.14,.12,-.04,-.26,-.42,-.50])
PERSO=dict(cle='aminata',longueurs=('tresses',),nom='Aminata, la buteuse',age=24,taille=1.72,skin='#5b3420',lip='#8a3f3d',hc='#110b09',blush=.10,hair='tresses_fines',cou_z=-.12,seuil=1.,cou=.235,coup=.275,tete=(.945,.975,.99),
    visage=dict(wx=(.07,.250,.405,.560,.712,.838,.882,.892,.902),joue=(.485,-.60,-.300,.292,.252,.225),menton=(0.,-.760,-1.025,.205,.108,.108),
        ex=.394,el=.412,hu=.110,hb=.076,tilt=.074,ir=.108,nez=dict(p=-.006,l=-.010,w=1.52,r=1.16,c=.020,dos=1.14),lz=-.662,lw=.204,lh=.070,lb=.088,lp=.85,py=(-.60,-.752,-.858,-.838,-.876,-.888,-.894,-.888,-.900,-.950,-.940),sourire=.016,teinte=.55,bz0=.246,bfin=.280,barc=.066,bep=.023,bx=(.190,.672),encre='#050308',trait=1.42,monte=.004,blanc='#efe6da'),
    type='maillot',top='#a9efcb',topd='#0f4a3c',pants='#0f4a3c',shoe='#ff8f70',sole='#0f4a3c',sw='#0f4a3c',lacets='#ffffff',chaussettes='#a9efcb',col='#0f4a3c',ep_col=.070,
    carrure=dict(ep=.83,tx=.87,ta=.80,ha=1.02,ty=.91,br=.78,cu=.99,buste=.10),main=.90,pied=.94,racines=racines(F,.006,.62),accessoires=[('sous_manche',),('sous_short',),('doublure',),('numero',19,'#0f4a3c')],decals=[],expression='determinee')
def natte(P,r,n,rng,col):
    """tresse à trois brins ronds, bien lisible"""
    u=np.linspace(0,1,len(P)); s=np.linspace(0,1,n); Q=np.stack([np.interp(s,u,np.asarray(P)[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; a=np.cross(T,[.15,-1,.12]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(T,a); lon=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum(); w=lon/(r*6.2)*2*math.pi; k=np.clip(s*12+.45,0,1)*np.clip((1-s)*10+.35,0,1); O=[]; ph=rng.uniform(0,6)
    for j in range(3): th=s*w+ph+j*2*math.pi/3; O.append((Q+a*(np.sin(th)*r*.78*k)[:,None]+b*(np.sin(2*th)*r*.40*k)[:,None],r*.56*k,r*.60*k,b,col[None]*(.95+.70*np.cos(2*th))[:,None]))
    return O,Q
@K.coiffe
def tresses_fines(s,ch,n,I,rng,c):
    """tresses plaquées : rangées bien droites qui partent de la ligne du front et se rejoignent à la nuque, raies nettes entre elles, puis longues tresses dans le dos ; deux tresses libres de chaque côté du visage"""
    L=[]; AN=[]; T=[lin(h) for h in('#3a261a','#46301f','#302016')]; NR=17; PA=unit(A(0,-1.,.02)); HA=A(0,0,1.); HA=unit(HA-PA*(HA@PA)); X_=A(1,0,0)
    for g in range(NR):
        chi=(-1+2*g/(NR-1))*math.radians(80); lat=HA*math.cos(chi)+X_*math.sin(chi); psi=np.linspace(.15,math.radians(166),260); D=np.outer(np.cos(psi),PA)+np.outer(np.sin(psi),lat); P=np.array([sur(K.C0+K.R*d,.0) for d in D]); e=np.array([p[2]-ligne(p,F) for p in P]); k0=int(np.argmax(e>.012)); P=P[k0:]; u=np.linspace(0,1,len(P)); h=.004+.020*np.clip(u*9,0,1); P=np.array([sur(p,q) for p,q in zip(P,h)])
        for m in range(2):                                                         # la rangée, puis deux longues tresses qui en partent
            t=np.linspace(0,1,46)[1:]; bas=rng.uniform(2.35,2.85); fin=P[-1]; x1=math.sin(chi)*.50+(m-.5)*.07; Q=np.stack([fin[0]+(x1-fin[0])*B.ss1(0,.45,t)+.02*np.sin(t*6+g),fin[1]+.20*np.sin(np.clip(t*2.0,0,1)*math.pi/2)+.05*((g*5+m*3)%4-1.5)*np.clip(t*3,0,1)+.02*np.cos(t*5+g),fin[2]-bas*t],1)
            if m==0: X=np.vstack([P[::4],Q])
            else: X=np.vstack([P[-24::4]+A(0,-.02,-.01),Q])
            for _ in range(3): X[1:-1]=(X[:-2]+2*X[1:-1]+X[2:])/4
            nb=230 if m==0 else 150; q0=np.linspace(0,1,nb); r=.052; o,q=natte(X,r,nb,rng,T[g%3])
            if m==0: o=[(a_,w1*np.clip(.62+q0*3.2,0,1),w2*np.clip(.62+q0*3.2,0,1),b_,c_) for a_,w1,w2,b_,c_ in o]                                     # fine au départ du front, puis pleine
            if m==0:
                n0=len(P[::4])/len(X); plat=1-B.ss1(n0*.80,n0*1.02,q0)
                def colle(X_):                                                     # plaquée : presque plate sur le crâne, aucune bosse sur le contour
                    r_=np.array([K.rayon(p) for p in X_]); return K.C0+(X_-K.C0)*((1-plat)+plat*(1.006+.34*(r_-1))/r_)[:,None]
                o=[(colle(a_),w1*(1-.45*plat),w2,np.array([nor(p) for p in a_])*plat[:,None]+np.asarray(b_)*(1-plat)[:,None],c_) for a_,w1,w2,b_,c_ in o]
            L+=o
            if (g+m)%5==2: k=int(nb*rng.uniform(.72,.86)); AN.append(q[k:k+7])
    for sd in(-1,1):
        for g,(y0,l0) in enumerate(((-.60,1.55),(-.44,1.95))):
            z0=ligne([0,y0],F)+.02; p=sur([sd*.80,y0,z0+.01],.015); t=np.linspace(0,1,40); X=np.stack([p[0]+sd*(.13*np.sin(np.clip(t*2.4,0,1)*math.pi/2)-.04*t+.02*np.sin(t*5+g)),p[1]+.05*t+.05*g*np.sin(t*2)+.02*np.cos(t*6),p[2]+.02*np.sin(np.clip(t*5,0,1)*math.pi)-l0*t],1); o,q=natte(X,.042,120,rng,T[g]); L+=o; AN.append(q[86:91])
    O=[teintees(L,n+'tresses',I+2,rough=.5,spec=.35,M=6)]; O.append(B.tubes([(a,.062) for a in AN],B.mat(n+'anneaux','#e8b23a',rough=.25,spec=.9),n+'anneaux',I+7,9,(.3,.2,.9)))
    G=[]
    for i in range(46):                                                            # petits cheveux du bord, couchés
        sd=1 if i%2 else -1; y=-rng.uniform(.45,.90); x=sd*math.sqrt(max(.02,1-((y-.06)/1.02)**2))*.95; p=sur([x,y,ligne([0,y],F)+rng.uniform(-.02,.02)]); cr=rng.uniform(-.5,1.0); P=flux(p,lambda q,t,sd=sd,cr=cr:A(sd*.6,.5,-.45+cr*t),rng.uniform(.06,.12),lambda t:.004+.006*math.sin(t*3),9); w=.0055; G.append((P,effile(9,w*.7,.6,.2),effile(9,w,.6,.2),nor(P[4]),T[0]))
    O.append(teintees(G,n+'fins',I+2,M=4,fin=True)); return O

SITU=dict(yaw=-.16,hipr=(-.03,.03,.02),chest=(-.12,.03,-.03),head=(-.10,-.06,.08),handl=(-1.15,-.75,1.05),elbl=(-1,.3,-.6),mainl='ouverte',handdl=(-.35,-.15,1),handxl=(.1,-1,0),handr=(1.15,-.75,1.05),elbr=(1,.3,-.6),mainr='ouverte',handdr=(.35,-.15,1),handxr=(-.1,-1,0),footl=(-.55,.45,.05,.25,-.18),footr=(.52,-.55,0,-.02,.16))
def haut(x,y,z):
    """grande écharpe vert sapin en biais, coups de pinceau et trait corail"""
    m=TE.manche(x,y,z); t=1-m; d=x*.62+z*.78; o=(x*5.1-z*3.7).op('SINE')*.030+(x*11.+z*8.3).op('SINE')*.014; q=d+o; return [(t*(q-4.72).abs().inf(.30,.012),'#0f4a3c'),(t*(q-4.30).abs().inf(.050,.012),'#0f4a3c'),(t*(q-5.09).abs().inf(.026,.010),'#ff8f70'),(ourlet(x,y,z)*TE.bout(x,y,z).sup(.95),'#0f4a3c'),(ourlet(x,y,z)*(TE.bout(x,y,z)-.88).abs().inf(.018),'#ff8f70'),(z.inf(5.11),'#0f4a3c')]
TE.T['aminata']=dict(haut=haut,short=TE.short('#a9efcb','#a9efcb','#ff8f70'),ch=TE.chausse('#0f4a3c','#ff8f70'))
