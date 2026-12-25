"""Hugo, l'ailier : 26 ans, élancé, cheveux châtains mi-longs tirés en petit chignon, barbe courte."""
from commun4 import *
F=([-1.2,-.95,-.80,-.62,-.46,-.32,-.20,-.08,.08,.24,.40,.60,.85,1.2],[.715,.705,.675,.58,.39,.22,.12,.06,.12,.06,-.14,-.34,-.48,-.54]); NOEUD=A(0,.93,.56); BO=bord(F,.10,.035,.026,.50,.17)
PERSO=dict(cle='hugo',nom="Hugo, l'ailier",age=26,taille=1.86,yeux='hugo',skin='#e6b692',lip='#b9695c',hc='#5a3c24',blush=.34,hair='petit_chignon',levres=.88,cou_z=.0,
    machoire=dict(gw=.770,gz=-.52,cz=-1.300,ov=(2.2,1.66),k=.08,ka=.27,ment=.205,ang=-1.02,ecart=.360,joue=(.95,.90,.05),nez=dict(fond=1,l=.018,w=.94,p=.036,pt=.88,b=-.012,r=.94,u=.022,ar=.040)),tete=(.950,1.0,1.035),
    sourcil=(.96,-.006),sourcil_l=1.08,repos=dict(ba=-.10,bi=.006,cl=.014,cr=.022,lu=.02),oreille=1.0,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.44,.24,.12,.04,-.30,-.44,-.50]),lf=.700,w=.10,yt=-.50,dt=.12,net=.07,irr=.05,co=-.13),barbe=dict(d=.86,vol=.026,h=-.06,fondu=.15,patte=.95,mou=.95,loin=1.3),
    type='maillot',top='#5a3524',topd='#a9def0',pants='#a9def0',shoe='#ffd9a0',sole='#5a3524',sw='#5a3524',lacets='#5a3524',chaussettes='#5a3524',col='#a9def0',ep_col=.064,cou=.295,coup=.335,
    carrure=dict(ep=1.0,tx=.92,ta=.86,ha=.94,ty=.90,br=.90,cu=.92),accessoires=[('sous_manche',),('sous_short',),('doublure',),('numero',14,'#e9f8ff'),('poignets',('#a9def0','#5a3524'),(1,))],decals=[],expression='neutre')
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
    Z=[]                                                                           # une petite mèche fine et souple à chaque tempe : elle sort des cheveux, s'arrondit, revient vers la joue et rebique ; aucun trait noir autour
    from scipy.interpolate import CubicSpline as CS
    for sd,Q in((-1,((.56,.62,.99),(.68,.50,1.05),(.755,.32,1.075),(.765,.12,1.07),(.725,-.05,1.055),(.755,-.21,1.07))),(1,((.60,.60,.99),(.71,.47,1.05),(.775,.32,1.075),(.77,.17,1.07),(.735,.04,1.055),(.77,-.07,1.07)))):          # x, z, distance au crâne (1 = posé dessus)
        u=np.linspace(0,5,48); x_,z_,r_=CS(np.arange(6),A(*Q).reshape(6,3))(u).T; t=u/5
        for m in range(11):
            a=(m-5)/5; x=x_+.030+a*(.034*(1-t)**.8+.006)+.012*np.sin(t*6+m*.5)*t; z=z_+a*.012; y=K.C0[1]-K.R[1]*np.sqrt(np.maximum(r_**2-((x-K.C0[0])/K.R[0])**2-((z-K.C0[2])/K.R[2])**2,.02)); f=48-int(rng.integers(0,11)); X=np.stack([sd*x,y,z],1)[:f]; Z.append((X,effile(f,.0070,.9,.08),effile(f,.0095,.9,.08),nor(X[12]),T[(m+1)%4]*rng.uniform(1.1,1.5)))
    meches_=[teintees([z for z in Z if z[0][0,0]*sd>0],n+'echappees%d'%sd,I+1,rough=.40,spec=.4,M=5,fin=True) for sd in(-1,1)]
    for sd,o in zip((-1,1),meches_): o['cote']=sd                                  # cachée quand elle passe derrière le visage
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.03,'#4b2f1a',.020,.35),teintees(L,n+'meches',I+2,rough=.40,spec=.5,M=5,fin=True),bo,teintees(W,n+'noeud',I+2,rough=.40,spec=.5,M=5,fin=True),el,*meches_,teintees(barbe_fine(s,c,rng,[lin(h) for h in('#4a2f1b','#6b4629','#7d5535')],1000,(.040,.070),(.004,.007)),n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True)]

SITU=dict(yaw=-.62,hip=(0,0,-.10),hipr=(.10,-.04,.10),chest=(.20,.02,-.24),head=(-.16,.02,.16),handl=(-.62,-1.45,-.75),elbl=(-1,.6,-.5),mainl='demi',handdl=(.15,-.75,.62),handxl=(.6,-.2,.3),handr=(.66,.62,-1.70),elbr=(.8,1,.25),mainr='demi',handdr=(-.10,-.75,-.60),handxr=(-.6,.1,-.2),footl=(-.34,1.55,.95,1.15,-.05),footr=(.34,-.85,.06,-.18,.05))
BALLON=(.15,-3.0)
def haut(x,y,z):
    """chocolat, larges bandes bleu glacier qui s'affinent vers le haut, fins filets crème ; manches unies à revers glacier"""
    m=TE.manche(x,y,z); t=1-m; q=((z-5.05)/.62).frac(); ep=((6.75-z)/1.7).max(0.).min(1.)*.20+.03; f=(q-.5).abs(); return [(t*f.inf(0.)*0+t*(f-ep).inf(0.,.02)*z.inf(6.62),'#a9def0'),(t*(f-ep-.075).abs().inf(.022,.02)*z.inf(6.62),'#f6e9d2'),((x.abs()+z*.07-1.594).abs().inf(.022)*z.sup(6.4),'#a9def0'),(ourlet(x,y,z)*TE.bout(x,y,z).sup(.86),'#a9def0'),(ourlet(x,y,z)*(TE.bout(x,y,z)-.80).abs().inf(.020),'#f6e9d2'),(z.inf(5.12),'#a9def0')]
def bas(x,y,z):
    """revers glacier, un cerceau crème"""
    return [(z.sup(1.80),'#a9def0'),((z-1.68).abs().inf(.030),'#f6e9d2'),(z.inf(.85),'#a9def0')]
TE.T['hugo']=dict(haut=haut,short=TE.short('#5a3524','#5a3524','#f6e9d2'),ch=bas)
