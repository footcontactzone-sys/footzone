"""Sofiane, le gardien : long, boucles hautes et fines, taper aux tempes, barbe de quelques jours."""
from commun3 import *
PERSO=dict(cle='sofiane',nom='Sofiane, le gardien',age=23,taille=1.90,yeux='sofiane',
    skin='#d2946c',lip='#ad6255',hc='#1c120c',blush=.22,hair='boucles_en_hauteur',levres=.96,
    machoire=dict(gw=.790,gz=-.47,cz=-1.315,ov=(2.1,1.62),k=.09,ka=.29,ment=.215,ang=-.99,ecart=.356,joue=(.97,.96,.05),nez=dict(fond=1,l=.050,w=.94,p=.030,pt=.98,b=.028,r=.96,ar=.045)),tete=(.955,1.0,1.045),
    sourcil=(1.16,-.012),sourcil_l=1.06,repos=dict(ba=-.25,bi=-.012,lu=.02),oreille=1.03,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.62,.52,.46,.44,.34,.10,-.06,-.12]),lf=.63,w=.56,yt=-.50,dt=.12,net=.05),barbe=dict(d=.62,vol=.006,h=-.06,patte=.75,mou=.85,fondu=.26),
    type='maillot',top='#c8f135',topd='#10151c',pants='#10151c',shoe='#ff5a4d',sole='#10151c',sw='#10151c',lacets='#ffffff',chaussettes='#c8f135',col='#10151c',ep_col=.064,cou=.315,coup=.355,
    carrure=dict(ep=1.06,tx=1.0,ta=.94,br=1.0),accessoires=[('sous_manche',),('sous_short',),('doublure',),('sous_maillot','#10151c'),('gants_gardien',),('numero',16,'#10151c')],decals=[],expression='neutre')
@K.coiffe
def boucles_en_hauteur(s,ch,n,I,rng,c):
    """boucles serrées et fines, montées en hauteur, qui partent dans tous les sens ; côtés fondus"""
    F=([-1.2,-.80,-.55,-.25,.10,.40,.70,1.2],[.66,.63,.61,.60,.58,.50,.36,.24]); L=[]; T=[lin(h) for h in('#21150d','#33200f','#46301c','#2a1a10')]
    for i,p in dirs(300,.02):
        e=p[2]-ligne(p,F)
        if e<0: continue
        k=float(B.ss1(-.03,.34,e)); d=nor(p); haut=float(B.ss1(.55,1.05,p[2])); av=float(B.ss1(-.35,-.80,p[1])); lon=(.10+.30*k+.16*haut)*rng.uniform(.75,1.2); j=rng.normal(0,.22,3); t=np.linspace(0,1,9); D=unit(d*A(.75,.75-.45*av,1.)+A(0,0,.30*k+.25*av)+j); C=sur(p,.0)+np.outer(t,D*lon)+np.outer(t**2.2,A(D[0]*.16,-.06*av+D[1]*.10,-.20*lon))
        boucle_fine(L,C,(.036+.046*k)*rng.uniform(.85,1.2),lon*rng.uniform(3.2,4.4)+.5,rng.uniform(0,6),6,.0175+.005*k,T,rng,.34)
    for g in range(34):                                                            # bord du front : petites boucles de longueurs inégales, aucune ligne droite
        x=-.66+1.32*g/33+rng.uniform(-.02,.02); y0=-math.sqrt(max(.05,1-(x/.96)**2)); p=sur([x,y0*.97,.60+.10*abs(x)*0+rng.uniform(-.015,.05)],.0); l=rng.uniform(.10,.26); t=np.linspace(0,1,8); X=p+np.outer(t,A(x*.10+rng.uniform(-.05,.05),-.055-.02*rng.uniform(),l*.9))+np.outer(t**2,A(0,-.05,-l*rng.uniform(.5,1.35)))
        boucle_fine(L,X,rng.uniform(.030,.050),rng.uniform(1.2,2.0),rng.uniform(0,6),6,.0155,T,rng,.32,.35)
    return [dessous(s,n,I,(F[0],[.80,.76,.70]+F[1][3:]),'#120b07',.045,.40),teintees(L,n+'meches',I+2,rough=.42,M=5,fin=True)]

SITU=dict(yaw=.0,hip=(0,.30,-.62),hipr=(.16,0,0),chest=(.22,0,0),head=(-.26,0,0),handl=(-1.25,-1.45,-.55),elbl=(-.8,.5,-1),mainl='ouverte',handdl=(-.30,-.35,.90),handxl=(.10,-1,-.30),handr=(1.25,-1.45,-.55),elbr=(.8,.5,-1),mainr='ouverte',handdr=(.30,-.35,.90),handxr=(-.10,-1,-.30),footl=(-1.10,-.10,0,0,-.42),footr=(1.10,-.10,0,0,.42))
def haut(x,y,z):
    """éclats noirs qui montent en biais, vert anis"""
    m=TE.manche(x,y,z); t=1-m; a=((x*.9+z*.55)/.62).frac(); b=((x*-.75+z*.62)/.50).frac(); bas=((6.9-z)/1.7).max(0.).min(1.); return [(t*(a-.5).abs().inf(.20,.02)*z.inf(6.45,.02),'#a3cf1c'),(t*(a-.86).abs().inf(.045,.012)*z.inf(6.42,.02),'#10151c'),(t*(z+x.abs()*.55).inf(5.55,.015),'#10151c'),(t*((z+x.abs()*.55)-5.63).abs().inf(.022),'#ff5a4d'),(ourlet(x,y,z)*TE.bout(x,y,z).sup(.98),'#10151c'),(ourlet(x,y,z)*(TE.bout(x,y,z)-.90).abs().inf(.022),'#ff5a4d')]
TE.T['sofiane']=dict(haut=haut,short=TE.short('#10151c','#1b232e','#c8f135'),ch=TE.chausse('#10151c','#ff5a4d'))
