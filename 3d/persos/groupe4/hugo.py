"""Hugo, l'ailier : 26 ans, élancé, cheveux châtains mi-longs tirés en petit chignon, barbe courte."""
from commun4 import *
F=([-1.2,-.95,-.80,-.62,-.46,-.32,-.20,-.08,.08,.24,.40,.60,.85,1.2],[.715,.705,.675,.58,.39,.22,.12,.06,.12,.06,-.14,-.34,-.48,-.54]); NOEUD=A(0,.54,1.07); BO=bord(F,.085,-.02,.016,.46,.21)
PERSO=dict(cle='hugo',nom="Hugo, l'ailier",age=26,taille=1.86,yeux='hugo',skin='#e6b692',lip='#b9695c',hc='#5a3c24',blush=.34,hair='petit_chignon',levres=.88,cou_z=.0,
    machoire=dict(gw=.770,gz=-.52,cz=-1.300,ov=(2.2,1.66),k=.08,ka=.27,ment=.205,ang=-1.02,ecart=.360,joue=(.95,.90,.05),nez=dict(fond=1,l=.018,w=.94,p=.036,pt=.88,b=-.012,r=.94,u=.022,ar=.040)),tete=(.950,1.0,1.035),
    sourcil=(.96,-.006),sourcil_l=1.08,repos=dict(ba=-.10,bi=.006,cl=.014,cr=.022,lu=.02),oreille=1.0,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.44,.24,.12,.04,-.30,-.44,-.50]),lf=.690,w=.10,yt=-.50,dt=.12,net=.07,irr=.04,co=-.16),barbe=dict(d=.86,vol=.026,h=-.06,fondu=.15,patte=.95,mou=.95,loin=1.3),
    type='maillot',top='#1f7a5c',topd='#f2e8cf',pants='#f2e8cf',shoe='#f7a21b',sole='#1b2a24',sw='#1b2a24',lacets='#ffffff',chaussettes='#1f7a5c',col='#f2e8cf',ep_col=.064,cou=.295,coup=.335,
    carrure=dict(ep=1.0,tx=.92,ta=.86,ha=.94,ty=.90,br=.90,cu=.92),accessoires=[],decals=[],expression='neutre')
@K.coiffe
def petit_chignon(s,ch,n,I,rng,c):
    """cheveux souples ramenés vers l'arrière, un peu de volume, petit chignon noué haut derrière la tête"""
    sourcils(s,'#5a3b22',n); T=[lin(h) for h in('#573722','#6a452a','#7d5536','#603e26')]; L=[]; W=[]; H=[]
    for i,p in dirs(3400,-.62):
        e=float(BO(*p)); d=np.linalg.norm(p-sur(NOEUD))
        if e<rng.uniform(-.015,.05) or d<.16: continue
        k=float(B.ss1(0,.30,e)); haut=float(B.ss1(.45,1.0,p[2])); g=.05*math.sin(p[0]*8+1.3*math.sin(p[1]*3)+.6); j=rng.normal(0,.045,3); l=min(d*1.04,.95*rng.uniform(.75,1.1))
        P=flux(p,lambda q,t,j=j:unit(sur(NOEUD)-q)+A(.55*(1-t)**2*(p[0]+.22)*haut,0,.30*(1-t)*haut)+j,l,lambda t,k=k,g=g,haut=haut,d=d,l=l:.008+(.020+.062*haut)*(.35+.65*k)*(.55+.45*math.sin(min(1,t*1.4+.2)*math.pi/2))*float(B.ss1(.0,.55,d-l*t+.12))+g*.42*k*math.sin(min(1,t*1.6)*math.pi*.62)+.010*(i%3),16,-9,(.022*rng.uniform(.4,1.2),rng.uniform(3,6),i)); w=(.008+.011*k)*rng.uniform(.75,1.25)
        L.append((P,effile(16,w*.5,.35,.30),effile(16,w,.35,.35),nor(P[8]),T[i%4]*rng.uniform(.85,1.2)*(1+1.5*g*k)))
    N=nor(sur(NOEUD)); C=sur(NOEUD,.02)+N*.27; a=unit(np.cross(N,[1.,0,0])); b=np.cross(N,a)
    for i in range(150):                                                           # chignon : la queue s'enroule autour du noeud, mèches fines qui se croisent
        la=rng.uniform(-1.05,1.15); th0=rng.uniform(0,6.28); t=np.linspace(0,1,18); th=th0+t*rng.uniform(1.6,2.9); ph=la+.45*np.sin(t*3+i)*rng.uniform(.3,1.); r=(.235*(1+.05*np.sin(th*2+1)+.03*rng.normal()))[:,None]; X=C+np.outer(np.cos(th)*np.cos(ph),a)*r*1.12+np.outer(np.sin(th)*np.cos(ph),b)*r*1.02+np.outer(np.sin(ph),N)*r*.86; w=.021*rng.uniform(.8,1.3); W.append((X,effile(18,w*.55,.3,.3),effile(18,w,.3,.3),unit(X[9]-C),T[i%4]*rng.uniform(.8,1.35)))
    for i in range(12): q=rng.uniform(0,6.28); o=np.cos(q)*a+np.sin(q)*b; t=np.linspace(0,1,9); X=C+o*.17+N*.05+np.outer(t,o*.17*rng.uniform(.6,1.2)+N*rng.uniform(-.02,.12))+np.outer(t**2,A(0,.02,-.10)); W.append((X,effile(9,.007,.6,.15),effile(9,.011,.6,.15),N,T[i%4]))          # pointes qui dépassent
    boule=B.grid(tuple(C-.32),tuple(C+.32),.02); bo=B.obj(n+'cap',*B.mesh(B.ell(boule[0],tuple(C),(.225,.215,.200)),boule[1],.02),B.mat(n+'racines','#3b2514',rough=.7,spec=.2),I+2)
    th=np.linspace(0,2*np.pi,33); E_=sur(NOEUD,.02)+N*.075; el=B.tubes([(E_+np.outer(np.cos(th),a)*.135+np.outer(np.sin(th),b)*.135,.036)],B.mat(n+'elast','#1b2a24',rough=.7),n+'elast',I+7,9)
    for i in range(44):                                                            # petits cheveux du bord, tempes et nuque
        sd=1 if i%2 else -1; y=-rng.uniform(.38,.95) if i<30 else rng.uniform(.6,.95); x=sd*math.sqrt(max(.02,1-((y-.06)/1.02)**2))*.95*(1 if i<30 else rng.uniform(.2,1)); p=sur([x,y,ligne([0,y],F)+.15*math.exp(-((abs(x)-.56)/.17)**2)*(y<-.4)+rng.uniform(-.02,.03)]); cr=rng.uniform(-.8,.8); P=flux(p,lambda q,t,cr=cr:A(cr*.4,.9,.35-1.0*t),rng.uniform(.12,.26),lambda t:.012+.035*math.sin(t*2.6),10); L.append((P,effile(10,.005,.6,.2),effile(10,.008,.6,.2),nor(P[4]),T[1]))
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.02,'#54361f',.012,.30),teintees(L,n+'meches',I+2,rough=.40,spec=.5,M=5,fin=True),bo,teintees(W,n+'noeud',I+2,rough=.40,spec=.5,M=5,fin=True),el,teintees(barbe_fine(s,c,rng,[lin(h) for h in('#4a2f1b','#6b4629','#7d5535')],1000,(.040,.070),(.004,.007)),n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True)]
