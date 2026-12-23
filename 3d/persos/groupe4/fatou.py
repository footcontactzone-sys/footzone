"""Fatou, la défenseuse : 19 ans, joues pleines, grands yeux ronds, afro puff haut, cheveux tirés avec un bandeau élastique."""
from commun3 import *
F=([-1.2,-.90,-.78,-.62,-.46,-.32,-.20,-.10,.06,.22,.34,.50,.75,1.2],[.70,.670,.630,.530,.400,.270,.15,.07,.13,.11,-.05,-.27,-.42,-.50]); TOP=A(0,.30,1.12)
PERSO=dict(cle='fatou',nom='Fatou, la défenseuse',age=19,taille=1.70,skin='#472718',lip='#8b3f3f',hc='#0d0807',blush=.12,hair='afro_puff_haut',cou_z=-.12,seuil=1.,cou=.245,coup=.290,tete=(.965,.98,.965),
    visage=dict(wx=(.11,.320,.485,.630,.750,.838,.868,.888,.900),joue=(.450,-.62,-.420,.315,.272,.255),menton=(0.,-.750,-.995,.225,.118,.108),
        ex=.392,el=.402,hu=.122,hb=.086,tilt=.036,ir=.114,nez=dict(p=-.018,l=-.022,w=1.66,r=1.20,c=.026,dos=1.10),lz=-.652,lw=.190,lh=.074,lb=.096,lp=.95,sourire=.024,teinte=.55,bz0=.262,bfin=.262,barc=.058,bep=.026,bx=(.185,.650),encre='#050308',trait=1.42,monte=.004,blanc='#efe6da'),
    type='maillot',top='#5b6cff',topd='#1b1f4a',pants='#1b1f4a',shoe='#f4d35e',sole='#1b1f4a',sw='#1b1f4a',lacets='#ffffff',chaussettes='#5b6cff',col='#1b1f4a',ep_col=.070,
    carrure=dict(ep=.92,tx=.93,ta=.86,ha=1.06,ty=.96,br=.92,cu=1.12,buste=.10),main=.92,pied=.95,racines=racines(F,.010,.90),accessoires=[],decals=[],expression='determinee')
@K.coiffe
def afro_puff_haut(s,ch,n,I,rng,c):
    """cheveux lissés vers le haut, bandeau, gros puff rond de boucles serrées ; petits cheveux du bord coiffés"""
    L=[]; T=[lin(h) for h in('#1a110d','#241812','#120b08')]
    for i,p in dirs(1500,-.62):
        e=p[2]-ligne(p,F)
        d=np.linalg.norm(p-sur(TOP))
        if e<.01+abs(rng.normal(0,.03)) or d<.22: continue
        k=float(B.ss1(0,.30,e)); j=rng.normal(0,.05,3); P=flux(p,lambda q,t,j=j:unit(TOP-q)+j,min(d,.62*rng.uniform(.8,1.1)),lambda t,k=k,i=i:.006+(.016+.016*(i%3)/2)*(k+.3*t),12,-9,(.018,9,i)); w=(.014+.022*k)*rng.uniform(.8,1.2); L.append((P,effile(12,w*.6,.08,.35),effile(12,w,.10,.40),nor(P[6]),T[i%3]*rng.uniform(.8,1.6)))
    C=A(0,.36,1.50); W=[]
    for i in range(620):                                                           # puff : boucles serrées sur une boule un peu irrégulière
        z=1-(i+.5)/620*1.86; r=math.sqrt(max(0,1-z*z)); a=i*2.39996; d=A(r*math.cos(a),r*math.sin(a),z); R_=(.50+.05*math.sin(3*a+z*4)+.03*rng.normal())*(1.+.10*(1-abs(z))); p=C+d*A(R_*1.12,R_,R_*.92)*rng.uniform(.80,1.); X=p+np.outer(np.linspace(0,1,6),d*.16+rng.normal(0,.055,3)); boucle_fine(W,X,.034*rng.uniform(.8,1.25),rng.uniform(1.3,2.1),rng.uniform(0,6),4,.0150,T,rng,.36,.1)
    q=B.grid((-.75,-.45,.85),(.75,1.05,2.15),.04); boule=B.obj(n+'cap',*B.mesh(B.ell(q[0],tuple(C),(.50,.45,.41)),q[1],.04),B.mat(n+'racines','#0d0806',rough=.8,spec=.1),I+2)
    t=np.linspace(0,2*math.pi,49); el=[(np.stack([.245*np.cos(t),C[1]-.045+.235*np.sin(t),1.125-.10*np.sin(t)+0*t],1),.050)]
    G=[]
    for i in range(80):                                                            # bord : petits cheveux coiffés en virgule
        sd=1 if i%2 else -1; y=-rng.uniform(.30,.93); x=sd*math.sqrt(max(.02,1-((y-.06)/1.02)**2))*.95; p=sur([x,y,ligne([0,y],F)+rng.uniform(-.025,.02)]); cr=rng.uniform(1.0,2.6); P=flux(p,lambda q,t,sd=sd,cr=cr:A(sd*.8,.4,-.9+cr*t),rng.uniform(.10,.20),lambda t:.004+.007*math.sin(t*3),10); w=.0065; G.append((P,effile(10,w*.7,.6,.2),effile(10,w,.6,.2),nor(P[4]),T[0]*.7))
    return [dessous(s,n,I,(F[0],[h+.035 for h in F[1]]),'#0f0907',.010,.12),boule,teintees(L,n+'meches',I+2,rough=.42,spec=.45,M=5,fin=True),teintees(W,n+'curls',I+2,rough=.6,spec=.25,M=4,fin=True),B.tubes(el,B.mat(n+'elastique','#f4d35e',rough=.7),n+'elastique',I+7,9),teintees(G,n+'fins',I+2,M=4,fin=True)]
