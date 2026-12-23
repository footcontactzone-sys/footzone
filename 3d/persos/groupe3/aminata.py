"""Aminata, la buteuse : pommettes hautes, lèvres pleines, longues tresses fines tirées en arrière, quelques anneaux dorés."""
from commun3 import *
F=([-1.2,-.90,-.78,-.62,-.46,-.32,-.20,-.10,.06,.22,.34,.50,.75,1.2],[.725,.690,.640,.520,.380,.255,.13,.06,.14,.12,-.04,-.26,-.42,-.50])
PERSO=dict(cle='aminata',longueurs=('tresses',),nom='Aminata, la buteuse',age=24,taille=1.72,skin='#5b3420',lip='#8a3f3d',hc='#110b09',blush=.10,hair='tresses_fines',cou_z=-.12,seuil=1.,cou=.235,coup=.275,tete=(.945,.975,.99),
    visage=dict(wx=(.07,.250,.405,.560,.712,.838,.882,.892,.902),joue=(.485,-.60,-.300,.292,.252,.225),menton=(0.,-.760,-1.025,.205,.108,.108),
        ex=.394,el=.412,hu=.110,hb=.076,tilt=.074,ir=.108,nez=dict(p=-.006,l=-.010,w=1.52,r=1.16,c=.020,dos=1.14),lz=-.662,lw=.204,lh=.070,lb=.088,lp=1.7,sourire=.016,teinte=.55,bz0=.246,bfin=.280,barc=.066,bep=.023,bx=(.190,.672),encre='#050308',trait=1.42,monte=.004,blanc='#efe6da'),
    type='maillot',top='#a9efcb',topd='#0f4a3c',pants='#0f4a3c',shoe='#ff8f70',sole='#0f4a3c',sw='#0f4a3c',lacets='#ffffff',chaussettes='#a9efcb',col='#0f4a3c',ep_col=.070,
    carrure=dict(ep=.83,tx=.87,ta=.80,ha=1.02,ty=.91,br=.78,cu=.99,buste=.10),main=.90,pied=.94,racines=racines(F,.012,.80),accessoires=[('numero',19,'#0f4a3c')],decals=[],expression='determinee')
def natte(P,r,n,rng,col):
    """tresse à trois brins ronds, bien lisible"""
    u=np.linspace(0,1,len(P)); s=np.linspace(0,1,n); Q=np.stack([np.interp(s,u,np.asarray(P)[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; a=np.cross(T,[.15,-1,.12]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(T,a); lon=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum(); w=lon/(r*6.2)*2*math.pi; k=np.clip(s*12+.45,0,1)*np.clip((1-s)*10+.35,0,1); O=[]; ph=rng.uniform(0,6)
    for j in range(3): th=s*w+ph+j*2*math.pi/3; O.append((Q+a*(np.sin(th)*r*.78*k)[:,None]+b*(np.sin(2*th)*r*.40*k)[:,None],r*.56*k,r*.60*k,b,col[None]*(.95+.70*np.cos(2*th))[:,None]))
    return O,Q
@K.coiffe
def tresses_fines(s,ch,n,I,rng,c):
    """tresses fines sans noeud : raies visibles sur le crâne, passées derrière les oreilles, jusqu'au milieu du dos ; deux tresses libres de chaque côté du visage"""
    L=[]; O=[]; AN=[]; T=[lin(h) for h in('#3a261a','#46301f','#302016')]; D0=A(0,.95,.30); R_=[]
    for i,p in dirs(118,-.72):
        e=p[2]-ligne(p,F)
        if e>.035: R_.append(p)
    for g in range(15):                                                            # rangée du bord : suit la ligne du front et des tempes
        a=(-1+2*g/14)*2.0; y=-math.cos(a)*1.0+.05; p=sur([math.sin(a)*.96,y,ligne([0,y],F)+.05]); R_.append(p)
    for i,p in enumerate(R_):
        x0=p[0]; bas=rng.uniform(2.3,2.9); cible=A(x0*.62+.05*np.sign(x0),1.02,.05-.25*abs(x0)); l=np.linalg.norm(cible-p)*1.12
        P=flux(p,lambda q,t,cible=cible:unit(cible-q)+A(0,.15,.10*(1-t)),l,lambda t,i=i:.012+(.050+.030*(i%3))*math.sin(min(1,t*1.4+.05)*math.pi/2),22); t=np.linspace(0,1,40)[1:]; fin=P[-1]; Q=fin+np.stack([x0*.16*np.sin(t*1.7)+.035*np.sin(t*7+i),.20*np.sin(np.clip(t*1.6,0,1)*math.pi/2)+.03*np.cos(t*6+i*2)+.05*((i*7)%5-2)*t,-bas*t],1); X=np.vstack([P,Q])
        for _ in range(3): X[1:-1]=(X[:-2]+2*X[1:-1]+X[2:])/4
        o,q=natte(X,.054*rng.uniform(.92,1.1),170,rng,T[i%3]); L+=o
        if i%7==2: AN.append(q[int(170*rng.uniform(.62,.82))-3:][:7])
    for sd in(-1,1):
        for g,(y0,l0) in enumerate(((-.60,1.55),(-.44,1.95))):
            z0=ligne([0,y0],F)+.03; p=sur([sd*.80,y0,z0+.02],.02); t=np.linspace(0,1,40); X=np.stack([p[0]+sd*(.14*np.sin(np.clip(t*2.4,0,1)*math.pi/2)-.04*t+.02*np.sin(t*5+g)),p[1]+.05*t+.05*g*np.sin(t*2)+.02*np.cos(t*6),p[2]+.05*np.sin(np.clip(t*5,0,1)*math.pi)-l0*t],1); o,q=natte(X,.044,120,rng,T[g]); L+=o; AN.append(q[86:91])
    O=[dessous(s,n,I,(F[0],[h+.03 for h in F[1]]),'#150d09',.010,.10),teintees(L,n+'tresses',I+2,rough=.5,spec=.35,M=6)]
    O.append(B.tubes([(a,.068) for a in AN],B.mat(n+'anneaux','#e8b23a',rough=.25,spec=.9),n+'anneaux',I+7,9,(.3,.2,.9)))
    G=[]
    for i in range(70):                                                            # petits cheveux du bord, couchés
        sd=1 if i%2 else -1; y=-rng.uniform(.45,.92); x=sd*math.sqrt(max(.02,1-((y-.06)/1.02)**2))*.95; p=sur([x,y,ligne([0,y],F)+rng.uniform(-.03,.03)]); cr=rng.uniform(-.5,1.2); P=flux(p,lambda q,t,sd=sd,cr=cr:A(sd*.6,.5,-.55+cr*t),rng.uniform(.08,.17),lambda t:.005+.010*math.sin(t*3),9); w=.0065; G.append((P,effile(9,w*.7,.6,.2),effile(9,w,.6,.2),nor(P[4]),T[0]))
    O.append(teintees(G,n+'fins',I+2,M=4,fin=True)); return O
