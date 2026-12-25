"""LE JEU DE MEHDI au premier plan (25/12, demande de Kilyan) : 12 vrais dessins par seconde, jamais de boucle courte ni de saut entre deux poses.
Principe : une piste par partie du corps (points clés [(dessin, valeur)], courbes douces), le bassin mène, les épaules puis la tête suivent avec un ressort (léger retard),
les yeux partent avant la tête. Ce qui pend (maillot) est un vrai pendule : il bouge parce que la main bouge, puis il se calme.
    J=Jeu(M,P_accroche(z0)) ; J.prepare(43) ; J.poser(d)        d = numéro du dessin (0, 1, 2 … à 12 par seconde)"""
import math,numpy as np
from mouvements.geste import piste,DEBOUT
A=lambda *a:np.array(a,float); unit=lambda v:v/(np.linalg.norm(v)+1e-9); G_=9.81/.1765; HZ=20      # G_ : pesanteur en unités ; HZ : pas de calcul par dessin
def ressort(f,w,z,t0=-6.,t1=60.):
    """la valeur f(t), suivie par un ressort : w = nervosité (rad/s), z = amorti. Le retard vaut environ 2z/w seconde"""
    T=np.arange(int((t1-t0)*HZ)+1)/HZ+t0; F=np.array([np.atleast_1d(f(t)) for t in T]); x=F[0].copy(); v=np.zeros_like(x); dt=1/(12*HZ); X=[]
    for a in F: v=v+(w*w*(a-x)-2*z*w*v)*dt; x=x+v*dt; X.append(x.copy())
    X=np.array(X); un=X.shape[1]==1
    def g(t): q=np.array([np.interp(t,T,X[:,i]) for i in range(X.shape[1])]); return float(q[0]) if un else q
    return g
def mele(P):
    """expressions : [(dessin, réglages)], une expression met 3 à 4 dessins à s'installer"""
    from persos import melange
    def g(t):
        e=P[0][1]
        for b,y,*d in P[1:]: u=float(np.clip((t-b)/(d[0] if d else 3.5),0,1)); e=melange(e,y,u*u*(3-2*u)) if u>0 else e
        return dict(e)
    return g
class Jeu:
    """pistes : bx,by,bz bassin (déport, recul, hauteur) ; tz,tx tête (tourne, baisse) ; cz,cx buste (tourne, penche) ; gx,gz regard ; md,mg mains (droite et gauche de l'IMAGE)"""
    def __init__(s,M,c): s.M,s.c=M,c; s.p={k:piste(v) for k,v in c['pistes'].items()}; s.f=mele(c['visage']); p=s.v; s.haut=ressort(lambda t:A(-p('bx',t),p('cz',t),p('cx',t)),15.,.62); s.tete=ressort(lambda t:A(p('bx',t),p('cz',t)*.5,p('cx',t)),11.,.60); s.lag={}
    def v(s,k,t,d=0.): return s.p[k](t) if k in s.p else d
    def monde(s,W):
        """point du monde -> repère de la main (gérer la taille du perso)"""
        M=s.M; g=M.c.get('gabarit',(1,1)); k=getattr(M,'k',1.)*A(g[0],g[0],g[1]); l=A(*s.loc); return l+(A(*W)-l)/k
    def P(s,t):
        c,v=s.c,s.v; bx,by,bz=v('bx',t),v('by',t),v('bz',t); h=s.haut(t); e=s.tete(t); x,y,z=c['loc']; s.loc=(x,y,z+v('saut',t)); r=.42*bx                                          # bassin : la hanche libre descend
        q=dict(DEBOUT,loc=s.loc,yaw=c.get('yaw',0.),hip=(bx,by,bz),hipr=(v('rx',t),-r,.35*h[1]+v('rz',t)),chest=(h[2]-.7*v('rx',t),-.62*h[0]+v('cy',t),.65*h[1]),head=(v('tx',t)-.45*e[2],-.30*e[0]+v('ty',t),v('tz',t)))
        # une tête qui tourne passe un peu par le bas
        dz=abs(v('tz',t+.5)-v('tz',t-.5)); q['head']=(q['head'][0]+.45*dz,)+q['head'][1:]
        f=s.f(t); f.update(gx=v('gx',t),gz=v('gz',t),clin=max([max(0.,1-abs(t-a)/1.05) for a in c.get('clins',())]+[0.])); q['face']=f
        for k in('footl','footr','toel','toer','kneel','kneer'):
            if k in s.p: q[k]=s.p[k](t)
        c['regle'](s,t,q); return q
    def prepare(s,n):
        """tissus, cordons et capuche qui suivent ; puis ce qui pend"""
        from mouvement import Acteur
        class X(Acteur):
            def __init__(z): z.ch=s.M; z.P=lambda t:s.P(max(0.,t))
        s.lag=X().simule(-4,n+.2,[float(i) for i in range(n)]); s.pend=s.c['pendule'](s,n) if 'pendule' in s.c else None; return s
    def poser(s,d):
        t=float(d); s.M.toe={-1:1.,1:1.}; L=dict(s.lag.get(t,{}))
        if 'cord' in L: s.M.pose(s.P(t),False); C=np.array(s.M.B['chest'])[:3,:3]; w=C.T@np.asarray(L['cord'],float); w[1]=min(w[1],0.); L['cord']=C@w; s.M.toe={-1:1.,1:1.}      # les cordons restent devant le tissu
        s.M.pose(dict(s.P(t),lag=L))
def main_monde(s,t,q,m,W):
    """met la main m (l, r) sur un point du monde"""
    M=s.M; M.pose(dict(q,face={}),False); q['hand'+m]=tuple((np.linalg.inv(np.array(M.B['chest']))@np.r_[s.monde(W),1])[:3]-M.J['s',-1 if m=='l' else 1])
# --------------------------------------------------------------- P : le maillot à la main. 43 dessins, « zéro » au dessin 26
def P_accroche(z0,EX):
    C=dict(EX['content'],br=.04); REG=dict(EX['sourire'],bl=.03,br=.06); CL=dict(EX['malin'],gx=0.); SU=dict(EX['surprise'],es=1.17); OUV=dict(CL,es=1.16,lu=0.,bi=.10,bo=.05,ba=.25); RIRE=dict(EX.get('joie',EX['content']),es=1.06)
    K=dict(
     bx=[(0,-.18),(6.5,.24),(9.5,.24),(16,-.22),(20,-.19),(25,.04),(27.5,-.03),(33,-.20),(42,.17)],                     # poids : jambe droite, gauche, puis il recule, et repart
     by=[(0,.05),(6.5,-.10),(12,-.02),(20,-.06),(25.2,-.10),(28,.38),(31.5,.14),(35,.10),(42,.08)],
     bz=[(0,-.10),(3,-.17),(7,-.05),(12.5,-.15),(17,-.05),(21,-.08),(24.8,-.05),(27.3,-.24),(31,-.07),(37,-.13),(42,-.06)],
     cx=[(0,.02),(5.5,.09),(12,.02),(20,.05),(25,.05),(27.8,-.20),(32,-.11),(42,-.05)],
     cz=[(0,-.02),(6,.16),(13,.27),(18,.08),(25,.04),(28,.16),(34,.10),(42,.02)],
     tz=[(0,.05),(6.6,.06),(10.6,.58),(14.2,.60),(18.2,.02),(25,.03),(27.5,.10),(34,.16),(37.5,.02),(42,-.05)],
     tx=[(0,.02),(5,-.03),(10.6,.13),(13,.17),(18,-.02),(21,-.05),(23,.03),(25.3,.05),(27.6,-.17),(32,-.05),(35.5,.00),(37.5,-.09),(42,-.03)],
     ty=[(0,-.02),(6.5,.05),(12,-.03),(20,.07),(25,.03),(28,-.02),(36,.05),(42,-.04)],
     gx=[(0,.05),(5.2,.05),(7.0,.95),(14.0,.80),(15.6,-.30),(18.2,0.),(25.6,0.),(28.5,.10),(30.5,.65),(33.5,.60),(35.2,0.),(42,.05)],
     gz=[(0,0),(5.2,0),(7.0,-.35),(14,-.45),(15.6,0),(25,0),(28.5,0.),(30.5,-.45),(33.5,-.45),(35.2,.05),(42,0)],
     md=[(0,(1.22,-1.30,9.16)),(6.2,(1.64,-1.68,9.70)),(8.6,(1.54,-1.58,9.54)),(13,(1.47,-1.46,9.76)),(17.5,(1.55,-1.52,9.58)),(21.6,(1.62,-1.64,9.67)),(25.2,(1.58,-1.60,9.52)),(27.6,(1.50,-1.46,9.86)),(31.5,(1.52,-1.58,9.80)),(36,(1.58,-1.56,9.68)),(42,(1.56,-1.54,9.63))],
     hanche=[(27.6,1.),(29.4,0.)],                                                                                       # la main gauche quitte la hanche, puis monte en 5 dessins
     mg=[(27.6,(-2.62,-.52,6.95)),(29,(-2.78,-1.00,7.35)),(30.2,(-2.80,-1.42,8.05)),(31.4,(-2.58,-1.62,8.72)),(32.6,(-2.46,-1.70,9.02)),(35,(-2.49,-1.62,8.78)),(38,(-2.54,-1.66,8.87)),(42,(-2.46,-1.58,8.74))],
     sg=[(27.6,(.75,-.30,-.45)),(29.4,(-.35,-.55,.10)),(31.2,(-.42,-.35,.8)),(33,(-.16,-.12,1)),(42,(-.26,-.15,1))],og=[(27.6,(.2,-.9,.3)),(29.4,(.1,-.9,.6)),(31.5,(.35,-1,0)),(42,(.32,-1,0))],eg=[(27.6,(-1,.45,0)),(31.5,(-1,.3,-.7)),(42,(-1,.3,-.7))])
    def regle(s,t,q):
        v=s.v; M=s.M; M.pose(dict(q,face={}),False); B=np.array(M.B['belly']); h=(B@np.r_[A(-1.56,-.36,5.84),1])[:3]; k=M.c.get('gabarit',(1,1)); 
        # main gauche : le poing reste posé sur la hanche (il suit le bassin), puis part
        inv=np.linalg.inv(np.array(M.B['chest'])); J=M.J; u=v('hanche',t); W=s.monde(v('mg',t)); X=h*u+W*(1-u); q['handl']=tuple((inv@np.r_[X,1])[:3]-J['s',-1]); q.update(handdl=v('sg',t),handxl=v('og',t),elbl=v('eg',t),mainl='poing' if t<28.5 else 'demi' if t<30.5 else 'ouverte')
        W=s.monde(A(*v('md',t))+A(.35*v('bx',t),0,-.05)); q['handr']=tuple((inv@np.r_[W,1])[:3]-J['s',1]); q.update(mainr='poing',handdr=(0,-.1,1),handxr=(-.2,-1,0),elbr=(.55,1.,-.75))
    return dict(loc=(-1.55,.2,z0),yaw=.08,pistes=K,clins=(9.0,16.6),regle=regle,visage=[(0,C),(6.8,REG),(15.5,CL),(26.0,OUV,2.),(27.6,SU,2.6),(37.6,RIRE,4.5)])
class Pendule:
    """le maillot au bout de la main : pendule amorti dans les deux sens, plus une torsion ; le bas du tissu traîne un peu"""
    def __init__(s,J,n,crochet,L=1.85,z=.15,rz0=-.10):
        K=4; T=np.arange((n+4)*K+1)/K-4; C=[]; R=[]
        for t in T: J.M.pose(J.P(max(0.,float(t))),False); C.append(crochet(J.M)); m=np.array(J.M.B['chest'])[:3,:3]; R.append(math.atan2(m[1,0],m[0,0]))
        from scipy.interpolate import CubicSpline; f=CubicSpline(T,np.array(C)); g=CubicSpline(T,np.array(R)); w=math.sqrt(G_/L); dt=1/240; th=A(0,0); om=A(0,0); tz=0.; oz=0.; wz=6.5; D={}; g0=float(g(T[0]))
        for i in range(int((n+4)*20)):
            t=-4+i/20; ac=f(t,2)*144.                                             # accélération de la main, en unités par seconde²
            a=-(w*w)*th-2*z*w*om-A(ac[0],ac[1]*.65)/L; om=om+a*dt; th=th+om*dt; az=-wz*wz*(tz-(float(g(t))-g0)*.55)-2*.20*wz*oz; oz+=az*dt; tz+=oz*dt
            if abs(t-round(t))<1e-6 and t>=0: D[int(round(t))]=dict(C=f(t),x=th[0],y=th[1],vx=om[0],vy=om[1],rz=rz0+tz)
        s.D=D
    def __call__(s,d):
        q=dict(s.D[int(d)]); q['y']=.03*math.tanh(q['y']/.03) if q['y']>0 else q['y']; return q                          # le bras est derrière : le maillot vient s'y poser, il ne le traverse pas
# --------------------------------------------------------------- L : « Footzone lance un concours ». 18 dessins : il plie, saute, lève les bras, amortit
TAKE,LAND=5.2,11.2; HAUT=.5*G_*((LAND-TAKE)/24)**2
def saut(t): u=(t-TAKE)/12; D=(LAND-TAKE)/12; return max(0.,.5*G_*u*(D-u)) if TAKE<t<LAND else 0.
def L_saut(z0,EX):
    JO=dict(EX.get('joie',EX['content'])); PR=dict(EX['content'],ll=.30,lu=.20,bi=-.05); 
    K=dict(bx=[(0,.05),(3,-.05),(5.2,0),(11,.03),(13.4,.09),(17.5,-.06)],by=[(0,0),(3.0,.32),(5.0,.02),(8,0),(11.2,.06),(13.3,.34),(17,.03)],
     bz=[(0,-.12),(1.2,-.34),(3.0,-1.12),(4.2,-.55),(5.2,.0),(8,-.05),(10.4,-.02),(11.2,-.16),(13.2,-1.02),(15.0,-.42),(16.6,-.05),(17.5,-.08)],
     rx=[(0,.02),(3.0,.34),(5.0,.02),(8,-.08),(11.2,.05),(13.2,.32),(16.5,.0)],
     cx=[(0,.03),(2.6,.30),(4.6,.02),(6.5,-.16),(9,-.10),(11.4,.08),(13.4,.26),(16.2,-.06),(17.5,-.04)],cz=[(0,.04),(3,-.04),(7,.07),(12,-.03),(17.5,.05)],
     tx=[(0,0),(2.8,-.20),(4.8,-.02),(7,-.14),(10.5,-.05),(12.2,.02),(13.6,-.18),(17,-.05)],tz=[(0,.02),(5,-.03),(9,.07),(14,-.04),(17.5,.03)],ty=[(0,0),(4,.03),(9,-.05),(14,.04),(17.5,-.02)],
     gx=[(0,0),(17,0)],gz=[(0,0),(4,.15),(8,.1),(11,0),(17,0)],
     # mains, depuis l'épaule : en arrière pendant l'élan, devant, en haut, puis elles redescendent après le corps
     hl=[(0,(-.62,-.72,-2.35)),(1.4,(-.66,.10,-2.95)),(3.2,(-.86,1.25,-2.42)),(4.3,(-.98,-1.05,-2.45)),(5.2,(-1.02,-2.00,-.90)),(6.3,(-1.02,-1.15,1.75)),(7.6,(-1.02,-.42,2.62)),(9.5,(-1.12,-.38,2.72)),(11.3,(-1.36,-.55,2.18)),(12.6,(-1.72,-.85,1.02)),(14.0,(-1.62,-1.10,-.25)),(15.6,(-1.30,-1.12,.35)),(17.5,(-1.18,-1.00,.95))],
     hr=[(0,(.60,-.78,-2.30)),(1.6,(.66,.02,-2.95)),(3.4,(.84,1.15,-2.46)),(4.5,(.98,-1.05,-2.40)),(5.4,(1.04,-1.98,-.85)),(6.5,(1.00,-1.12,1.80)),(7.8,(1.06,-.44,2.66)),(9.7,(1.10,-.36,2.68)),(11.6,(1.40,-.55,2.12)),(12.9,(1.74,-.88,.92)),(14.3,(1.58,-1.12,-.20)),(15.9,(1.26,-1.12,.42)),(17.5,(1.16,-1.00,.92))],
     el=[(0,(-.6,.9,-.2)),(3.2,(-.5,.6,.6)),(5,(-.9,.4,-.7)),(7.5,(-1,.2,-.3)),(12,(-1,.4,-.6)),(17.5,(-1,.3,-.8))],
     haut_=[(4.6,0.),(6.8,1.),(17.5,1.)],pi=[(3.6,0.),(5.2,.80),(7.4,.55),(9.6,.42),(11.2,.34),(12.2,0.)],repli=[(5.2,0.),(8.0,1.),(9.4,.85),(11.2,0.)])
    def regle(s,t,q):
        v=s.v; j=saut(t); q['loc']=(q['loc'][0],q['loc'][1],s.c['loc'][2]+j); s.loc=q['loc']; k=v('haut_',t); sol=s.M.sol
        for m,sd,n in(('l',-1,'hl'),('r',1,'hr')):
            q['hand'+m]=v(n,t); e=v('el',t-.2*(sd>0)); q['elb'+m]=(-sd*e[0],e[1],e[2]); q['main'+m]='poing'
            if k>.02: q['handd'+m]=tuple(A(sd*.2,-.1,1)*k+unit(A(*q['hand'+m]))*(1-k)); q['handx'+m]=tuple(A(-sd*.1,-1,0)*k+A(-sd*.9,-.45,0)*(1-k))
            # pied : au sol il bascule sur l'avant ; en l'air la jambe se replie un peu
            pi=v('pi',t+(.25 if sd>0 else 0.)); r=v('repli',t-(.35 if sd>0 else 0.)); a=sd*.22; X=sd*.66; Y=.04 if sd<0 else -.04; R=lambda y,z:(y*math.cos(pi)-z*math.sin(pi),y*math.sin(pi)+z*math.cos(pi)); y1,z1=R(-.5,-sol); dy,dz=-.5-y1,-sol-z1
            fx=X+dy*-math.sin(a); fy=Y+dy*math.cos(a); fz=dz; te=pi if j<=.0 else pi*.35
            q['foot'+m]=(fx,fy+r*(.62 if sd<0 else .95),fz+r*(.42 if sd<0 else .72)+(-.10 if 0<j else 0.)*(1-r),pi+r*.35,a); q['toe'+m]=te
    return dict(loc=(0,.2,z0),pistes=K,clins=(12.2,),regle=regle,visage=[(0,dict(JO,mo=JO.get('mo',.1)*.5)),(1.,PR,2.),(4.4,JO,2.)])
# --------------------------------------------------------------- R : les potes arrivent, il ouvre les bras petit à petit. 25 dessins
def R_potes(EX):
    C=dict(EX['content']); JO=dict(EX.get('joie',EX['content'])); SO=dict(EX['sourire'])
    K=dict(bx=[(0,.05),(5,-.13),(10,.13),(16,-.04),(20.5,.05),(24.5,-.06)],by=[(0,0),(12,-.04),(24,0)],bz=[(0,-.06),(4,-.10),(9,-.06),(14,-.09),(19,-.05),(20.6,-.20),(22.2,-.03),(23.6,-.15),(25,-.05)],
     cx=[(0,.04),(8,.0),(17,-.08),(20.6,-.02),(22.5,-.12),(25,-.08)],cz=[(0,0),(5,-.12),(10.5,.13),(16,.0),(24.5,-.04)],tz=[(0,0),(2.6,0),(6,-.40),(8.0,-.36),(11.2,.42),(13.2,.36),(16.4,0.),(24.5,.05)],tx=[(0,.03),(6,.02),(11,.02),(16,-.03),(20.6,.05),(22.4,-.10),(25,-.05)],ty=[(0,0),(6,.03),(11,-.03),(17,.02),(24,-.04)],
     gx=[(0,0),(2.2,0),(3.8,-.9),(7.4,-.8),(8.8,.9),(12.6,.8),(14.4,0),(25,0)],gz=[(0,0),(14,0),(25,0)],
     hl=[(0,(-.50,-.62,-2.62)),(2.2,(-.52,-.80,-2.50)),(6,(-.72,-1.15,-1.95)),(10,(-.96,-1.05,-1.45)),(14,(-1.18,-.78,-1.02)),(17.6,(-1.32,-.56,-.70)),(20.6,(-1.26,-.58,-.80)),(22.2,(-1.30,-.52,-.52)),(23.6,(-1.26,-.56,-.74)),(25,(-1.28,-.54,-.62))],
     hr=[(0,(.52,-.66,-2.58)),(2.8,(.54,-.82,-2.48)),(6.8,(.76,-1.14,-1.88)),(10.8,(1.00,-1.02,-1.38)),(14.8,(1.22,-.74,-.96)),(18.3,(1.34,-.54,-.66)),(20.8,(1.26,-.56,-.80)),(22.5,(1.31,-.52,-.50)),(23.9,(1.26,-.56,-.74)),(25,(1.28,-.54,-.62))],
     el=[(0,(-.7,.8,-.4)),(8,(-.9,.6,-.5)),(17,(-1,.4,-.6))],dl=[(0,(.35,-.75,-.35)),(6,(-.05,-.95,.05)),(12,(-.50,-.60,.35)),(18,(-.70,-.35,.45))],xl=[(0,(.8,-.5,.3)),(6,(.5,-.4,.8)),(12,(.3,-.6,.75)),(18,(.3,-.8,.5))])
    def regle(s,t,q):
        v=s.v
        for m,sd,n in(('l',-1,'hl'),('r',1,'hr')):
            u=t-(.5 if sd>0 else 0.); e,d,x=v('el',u),v('dl',u),v('xl',u); q['hand'+m]=v(n,t); q['elb'+m]=(-sd*e[0],e[1],e[2]); q['handd'+m]=(-sd*d[0],d[1],d[2]); q['handx'+m]=(-sd*x[0],x[1],x[2]); q['main'+m]='demi' if u<7.5 else 'ouverte'
    return dict(loc=(0,-1.6,0.),pistes=K,clins=(3.2,8.4,15.),regle=regle,visage=[(0,C),(3.5,SO),(13.5,C),(19.6,JO)])
