"""Hugo, l'ailier : 26 ans, élancé, cheveux châtains mi-longs tirés en petit chignon, barbe courte."""
from commun4 import *
F=([-1.2,-.95,-.80,-.62,-.46,-.32,-.20,-.08,.08,.24,.40,.60,.85,1.2],[.715,.705,.675,.58,.39,.22,.12,.06,.12,.06,-.14,-.34,-.48,-.54]); NOEUD=A(0,.93,.56); BO=bord(F,.10,.035,.026,.50,.17)
PERSO=dict(cle='hugo',nom="Hugo, l'ailier",age=26,taille=1.86,yeux='hugo',skin='#e6b692',lip='#b9695c',hc='#5a3c24',blush=.34,hair='petit_chignon',levres=.88,cou_z=.0,
    machoire=dict(gw=.770,gz=-.52,cz=-1.300,ov=(2.2,1.66),k=.08,ka=.27,ment=.205,ang=-1.02,ecart=.360,joue=(.95,.90,.05),nez=dict(fond=1,l=.018,w=.94,p=.036,pt=.88,b=-.012,r=.94,u=.022,ar=.040)),tete=(.950,1.0,1.035),
    sourcil=(.96,-.006),sourcil_l=1.08,repos=dict(ba=-.10,bi=.006,cl=.014,cr=.022,lu=.02),oreille=1.0,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.44,.24,.12,.04,-.30,-.44,-.50]),lf=.700,w=.10,yt=-.50,dt=.12,net=.07,irr=.05,co=-.13),barbe=dict(d=.86,vol=.026,h=-.06,fondu=.15,patte=.95,mou=.95,loin=1.3),
    type='maillot',top='#1f7a5c',topd='#f2e8cf',pants='#f2e8cf',shoe='#f7a21b',sole='#1b2a24',sw='#1b2a24',lacets='#ffffff',chaussettes='#1f7a5c',col='#f2e8cf',ep_col=.064,cou=.295,coup=.335,
    carrure=dict(ep=1.0,tx=.92,ta=.86,ha=.94,ty=.90,br=.90,cu=.92),accessoires=[],decals=[],expression='neutre')
@K.coiffe
def petit_chignon(s,ch,n,I,rng,c):
    """cheveux souples ramenés vers l'arrière, un peu de volume, petit chignon bas à l'arrière du crâne ; deux ou trois petites mèches échappées aux tempes"""
    sourcils(s,'#5a3b22',n); T=[lin(h) for h in('#4d301c','#6a452a','#845b39','#5b3a23')]; L=[]; W=[]; H=[]
    for i,p in dirs(3000,-.62):
        e=float(BO(*p)); d=np.linalg.norm(p-sur(NOEUD))
        if e<rng.uniform(-.03,.06) or d<.16: continue
        k=float(B.ss1(0,.26,e)); haut=float(B.ss1(.35,.95,p[2])); vo=math.sin((p[0]-.22*p[1])*8.5+1.1*math.sin(p[1]*3.2+1)); j=rng.normal(0,.075,3); l=min(d*1.02,.90*rng.uniform(.65,1.1)); sg=math.tanh((p[0]+.20)*5)
        fl=lambda q,t,j=j,haut=haut,sg=sg:unit(sur(NOEUD)-q)+A(sg*.55*haut*(1-t)**1.5,0,.55*haut*(1-1.6*t))+j
        li=lambda t,k=k,haut=haut,vo=vo,d=d,l=l,i=i:.008+(.022+.125*haut+.030*vo*(.4+.6*haut))*(.25+.75*k)*math.sin(min(1,t*1.5+.18+.25*k)*math.pi/2)*float(B.ss1(.02,.60,d-l*t+.10))+.012*(i%3)*k
        P=flux(p,fl,li,0) if 0 else flux(p,fl,l,li,18,-9,(.030*rng.uniform(.4,1.3),rng.uniform(3,6),p[0]*4+rng.uniform(0,1.5))); gros=i%7==0; w=(.008+.013*k)*rng.uniform(.75,1.25)*(1.7 if gros else 1)
        L.append((P,effile(18,w*.5,.35,.22),effile(18,w,.35,.26),nor(P[8]),T[i%4]*rng.uniform(.80,1.2)*(1+.30*vo*k)*(1.25 if gros else 1)))
    N=nor(sur(NOEUD)); C=sur(NOEUD,.02)+N*.27; a=unit(np.cross(N,[1.,0,0])); b=np.cross(N,a)
    for i in range(150):                                                           # chignon : la queue s'enroule autour du noeud, mèches fines qui se croisent
        la=rng.uniform(-1.05,1.15); th0=rng.uniform(0,6.28); t=np.linspace(0,1,18); th=th0+t*rng.uniform(1.6,2.9); ph=la+.45*np.sin(t*3+i)*rng.uniform(.3,1.); r=(.235*(1+.05*np.sin(th*2+1)+.03*rng.normal()))[:,None]; X=C+np.outer(np.cos(th)*np.cos(ph),a)*r*1.12+np.outer(np.sin(th)*np.cos(ph),b)*r*1.02+np.outer(np.sin(ph),N)*r*.86; w=.021*rng.uniform(.8,1.3); W.append((X,effile(18,w*.55,.3,.3),effile(18,w,.3,.3),unit(X[9]-C),T[i%4]*rng.uniform(.8,1.35)))
    for i in range(12): q=rng.uniform(0,6.28); o=np.cos(q)*a+np.sin(q)*b; t=np.linspace(0,1,9); X=C+o*.17+N*.05+np.outer(t,o*.17*rng.uniform(.6,1.2)+N*rng.uniform(-.02,.12))+np.outer(t**2,A(0,.02,-.10)); W.append((X,effile(9,.007,.6,.15),effile(9,.011,.6,.15),N,T[i%4]))          # pointes qui dépassent
    boule=B.grid(tuple(C-.32),tuple(C+.32),.02); bo=B.obj(n+'cap',*B.mesh(B.ell(boule[0],tuple(C),(.225,.215,.200)),boule[1],.02),B.mat(n+'racines','#3b2514',rough=.7,spec=.2),I+2)
    th=np.linspace(0,2*np.pi,33); E_=sur(NOEUD,.02)+N*.075; el=B.tubes([(E_+np.outer(np.cos(th),a)*.135+np.outer(np.sin(th),b)*.135,.036)],B.mat(n+'elast','#1b2a24',rough=.7),n+'elast',I+7,9)
    for i in range(44):                                                            # petits cheveux du bord, tempes et nuque
        sd=1 if i%2 else -1; y=-rng.uniform(.38,.95) if i<30 else rng.uniform(.6,.95); x=sd*math.sqrt(max(.02,1-((y-.06)/1.02)**2))*.95*(1 if i<30 else rng.uniform(.2,1)); p=sur([x,y,ligne([0,y],F)+.15*math.exp(-((abs(x)-.56)/.17)**2)*(y<-.4)+rng.uniform(-.02,.03)]); cr=rng.uniform(-.8,.8); P=flux(p,lambda q,t,cr=cr:A(cr*.4,.9,.35-1.0*t),rng.uniform(.12,.26),lambda t:.012+.035*math.sin(t*2.6),10); L.append((P,effile(10,.005,.6,.2),effile(10,.008,.6,.2),nor(P[4]),T[1]))
    for sd,lo,x0,am,av in((-1,.95,.52,.19,.05),(1,.74,.55,.17,.04)):              # une petite mèche souple qui s'échappe à chaque tempe, décollée de la peau
        for m in range(7):
            u=np.linspace(0,1,26); a=(m-3)*.010; f=1+.05*(m%3); X=np.stack([sd*(x0+am*np.sin(u*1.9*f)+.05*u**2+a*(1-.5*u)+(m-3)*.012*u**2.5),-.70-av*np.sin(u*2.6)+.12*u**1.6+(m%3-1)*.014,.86-lo*f*u**1.15+.05*np.sin(u*3)],1); X=np.array([p if np.linalg.norm((p-K.C0)/K.R)>1.05+.05*math.sin(q_*3) else sur(p,.05+.05*math.sin(q_*3)) for p,q_ in zip(X,u)]); L.append((X,effile(26,.0105,.8,.16),effile(26,.0125,.8,.16),nor(X[8]),T[m%4]*rng.uniform(.95,1.3)))
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.03,'#4b2f1a',.020,.35),teintees(L,n+'meches',I+2,rough=.40,spec=.5,M=5,fin=True),bo,teintees(W,n+'noeud',I+2,rough=.40,spec=.5,M=5,fin=True),el,teintees(barbe_fine(s,c,rng,[lin(h) for h in('#4a2f1b','#6b4629','#7d5535')],1000,(.040,.070),(.004,.007)),n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True)]
