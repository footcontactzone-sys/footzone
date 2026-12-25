"""LES GESTES DE L'ANNONCE (25/12, consigne de Kilyan) : gestes simples et fluides, 24 vrais dessins par seconde.
Un seul geste clair par phrase, départ et arrêt en douceur, puis il tient la pose. Pas de danse : pieds fixes, aucun balancement des hanches ou des épaules, aucun rebond.
Quand il ne fait rien : une légère respiration et un clignement des yeux. Tous les temps sont en SECONDES depuis le début du plan."""
import math,numpy as np
from mouvements.geste import DEBOUT
from scipy.interpolate import PchipInterpolator
A=lambda *a:np.array(a,float); unit=lambda v:v/(np.linalg.norm(v)+1e-9); G_=9.81/.1765
def doux(u): u=min(1.,max(0.,u)); return min(1.,max(0.,u*u*u*(10-15*u+6*u*u)))                                  # départ et arrêt en douceur
def trajet(v0,*M):
    """valeur de départ, puis des gestes (début, fin, [points de passage…, arrivée]) : la vitesse suit une seule courbe douce sur tout le trajet"""
    L=[]; p=np.atleast_1d(np.asarray(v0,float)); un=np.ndim(v0)==0
    for a,b,W in M:
        W=[W] if np.ndim(W)==np.ndim(v0) else list(W); K=np.array([p]+[np.atleast_1d(np.asarray(w,float)) for w in W]); d=np.r_[0,np.cumsum(np.maximum(np.linalg.norm(np.diff(K,axis=0),axis=1),1e-6))]; L.append((a,b,PchipInterpolator(d/d[-1],K,axis=0))); p=K[-1]
    v0=np.atleast_1d(np.asarray(v0,float))
    def f(t):
        v=v0
        for a,b,g in L:
            if t>=a: v=g(doux((t-a)/(b-a)))
        return float(v[0]) if un else np.asarray(v)
    return f
def repere(d,x): z=unit(np.asarray(d,float)); x=np.asarray(x,float); x=unit(x-z*(x@z)); return np.stack([np.cross(x,z),x,z],1)
def tourne(v0,*M):
    """sens de la main (direction des doigts, dos de la main) : rotation continue d'un sens à l'autre"""
    from scipy.spatial.transform import Rotation as Ro,Slerp; L=[]; p=repere(*v0)
    for a,b,W in M: K=[p]+[repere(*w) for w in W]; L.append((a,b,Slerp(np.linspace(0,1,len(K)),Ro.from_matrix(np.array(K))))); p=K[-1]
    q0=repere(*v0)
    def f(t):
        R=q0
        for a,b,g in L:
            if t>=a: R=g(doux((t-a)/(b-a))).as_matrix()
        return tuple(R[:,2]),tuple(R[:,1])
    return f
def visage(e0,*M):
    from persos import melange
    def f(t):
        e=dict(e0)
        for a,b,y in M: u=doux((t-a)/(b-a)); e=melange(e,y,u) if u>0 else e
        return dict(e)
    return f
def clin(t,C): return max([0.]+[float(np.interp(t-c,[-.07,-.01,.03,.14],[0,1,1,0])) for c in C])
def respire(q,t,ph=0.):
    """légère respiration : le haut du torse se soulève de quelques millimètres"""
    r=math.sin(2*math.pi*(t/3.8+ph)); q['epaules']=q.get('epaules',0.)+.016*r; c=q.get('chest',(0,0,0)); q['chest']=(c[0]-.005*r,c[1],c[2]); return q
class Jeu:
    """c = dict(pose=…, pistes={clé: trajet}, sens={'l','r': tourne}, mains={'l': [(t, forme)]}, visage=…, clins=…, regard=trajet((gx,gz)), regle=f(s,t,q))"""
    def __init__(s,p,c): s.p,s.c=p,c; s.lag={}
    def P(s,t):
        c=s.c; q=dict(DEBOUT,**c.get('pose',{})); s.loc=q['loc']
        for k,f in c.get('pistes',{}).items(): v=f(t); q[k]=tuple(v) if np.ndim(v) else v
        for m,f in c.get('sens',{}).items(): q['handd'+m],q['handx'+m]=f(t)
        for m,L in c.get('mains',{}).items(): q['main'+m]=[h for a,h in L if t>=a-1e-6][-1]
        f=c['visage'](t); g=c['regard'](t) if 'regard' in c else (0,0); f.update(gx=float(g[0]),gz=float(g[1]),clin=clin(t,c.get('clins',()))); q['face']=f; respire(q,t,c.get('souffle',0.))
        if 'regle' in c: c['regle'](s,t,q)
        return q
    def prepare(s,n,fps=24):
        """tissus, cordons et capuche qui suivent ; puis ce qui pend"""
        from mouvement import Acteur
        class X(Acteur):
            def __init__(z): z.ch=s.p; z.P=lambda t:s.P(max(0.,t/12))
        s.fps=fps; T=[i*12/fps for i in range(n)]; s.lag=X().simule(-4,T[-1]+.2,T); s.pend=s.c['pendule'](s,n) if 'pendule' in s.c else None; return s
    def poser(s,i):
        t=i/s.fps; s.p.toe={-1:1.,1:1.}; L=dict(s.lag.get(i*12/s.fps,{})); q=s.P(t)
        if 'cord' in L: s.p.pose(q,False); C=np.array(s.p.B['chest'])[:3,:3]; w=C.T@np.asarray(L['cord'],float); w[1]=min(w[1],0.); L['cord']=C@w; s.p.toe={-1:1.,1:1.}      # les cordons restent devant le tissu
        s.p.face_=q['face']; s.p.pose(dict(q,lag=L))
    def monde(s,W): p=s.p; g=p.c.get('gabarit',(1,1)); k=getattr(p,'k',1.)*A(g[0],g[0],g[1]); l=A(*s.loc); return l+(A(*W)-l)/k
class Pendule:
    """le maillot au bout de la main : il bouge à peine quand la main avance, puis s'arrête"""
    def __init__(s,J,n,crochet,L=1.85,z=.55,force=.35,rz0=-.10):
        from scipy.interpolate import CubicSpline; F=J.fps; T=np.arange(-6,n+6)/F; C=[]
        for t in T: J.p.pose(J.P(max(0.,float(t))),False); C.append(crochet(J.p))
        f=CubicSpline(T,np.array(C)); w=math.sqrt(G_/L); th=A(0,0); om=A(0,0); s.D={}; dt=1/480
        for i in range(int((n/F+.25)*480)):
            t=i*dt-.2; ac=f(t,2)*force; om=om+(-(w*w)*th-2*z*w*om-A(ac[0],ac[1])/L)*dt; th=th+om*dt; j=t*F
            if j>-1e-6 and abs(j-round(j))<F*dt/2: s.D[int(round(j))]=dict(C=f(round(j)/F),x=float(th[0]),y=float(min(th[1],.03)),vx=float(om[0]),vy=float(om[1]),rz=rz0)
    def __call__(s,i): return s.D[int(i)]
# ----------------------------------------------------------------- P : le maillot. 3,54 s, « zéro euro » à 2,125 s
def accroche(z0,EX,Z=2.125):
    C=dict(EX['content'],br=.03); SU=dict(EX['surprise'],es=1.17)
    hanche=A(-1.56,-.36,5.84)
    def regle(s,t,q):
        p=s.p; p.pose(dict(q,face={}),False); inv=np.linalg.inv(np.array(p.B['chest'])); J=p.J; h=(np.array(p.B['belly'])@np.r_[hanche,1])[:3]
        u=doux((t-Z-.06)/.66); K=np.array([h,s.monde((-2.84,-1.22,7.45)),s.monde((-2.66,-1.62,8.30)),s.monde((-2.50,-1.62,8.85))]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]; X=PchipInterpolator(d/d[-1],K,axis=0)(u)
        q['handl']=tuple((inv@np.r_[X,1])[:3]-J['s',-1]); W=s.monde(q.pop('maillot')); q['handr']=tuple((inv@np.r_[W,1])[:3]-J['s',1])
    return dict(pose=dict(loc=(-1.55,.2,z0),yaw=.08,hip=(0,0,-.04),mainr='poing',handdr=(0,-.1,1),handxr=(-.2,-1,0),elbr=(.55,1.,-.75)),regle=regle,visage=visage(C,(Z,Z+.24,SU)),clins=(.80,1.62,3.18),
        regard=trajet((.05,0.),(.66,.80,(.95,-.40)),(1.48,1.62,(0.,0.))),
        pistes=dict(maillot=trajet((1.12,-1.02,9.22),(.0,.62,(1.46,-1.72,9.58))),chest=trajet((.0,.0,.03),(.0,.62,(.05,.0,.10))),head=trajet((.0,.0,.03),(.70,1.10,(.13,.0,.50)),(1.52,1.92,(-.02,.0,.0))),elbl=trajet((-1,.45,0),(Z+.06,Z+.72,(-1,.3,-.7)))),
        sens=dict(l=tourne(((.75,-.30,-.45),(.2,-.9,.3)),(Z+.06,Z+.72,[((-.35,-.60,.45),(.1,-.8,.6)),((-.20,-.14,1),(.35,-1,0))]))),mains=dict(l=[(0,'poing'),(Z+.27,'demi'),(Z+.42,'ouverte')]))
# ----------------------------------------------------------------- L : « Footzone lance un concours ». 1,46 s : il lève les bras une fois et garde la pose
def lance(z0,EX):
    JO=dict(EX.get('joie',EX['content']))
    pi={}; se={}
    for m,sd in(('l',-1),('r',1)): pi['hand'+m]=trajet((sd*.56,-.62,-2.62),(.08,.80,[(sd*.98,-1.42,-1.10),(sd*1.18,-1.02,.85),(sd*1.05,-.35,2.15)])); pi['elb'+m]=trajet((sd*.8,.8,-.3),(.08,.80,(sd*1.,.2,-.3))); se[m]=tourne(((sd*.10,-.30,-1),(-sd*.9,-.45,0)),(.08,.80,[((sd*.15,-1,.10),(-sd*.6,-.3,.8)),((sd*.2,-.1,1),(-sd*.1,-1,0))]))
    return dict(pose=dict(loc=(0,.2,z0),hip=(0,0,-.03),mainl='poing',mainr='poing'),pistes=dict(pi,head=trajet((.02,0,0),(.10,.75,(-.07,0,0)))),sens=se,visage=visage(dict(EX['content']),(.08,.45,JO)),clins=(1.22,))
# ----------------------------------------------------------------- R : il ouvre les bras une fois, les potes arrivent en marchant. 2,04 s
def ouvre(EX):
    pi={}; se={}; T=(.25,1.10)
    for m,sd in(('l',-1),('r',1)): pi['hand'+m]=trajet((sd*.50,-.42,-2.86),(*T,[(sd*.74,-1.12,-1.95),(sd*1.10,-.92,-1.15),(sd*1.32,-.54,-.66)])); pi['elb'+m]=trajet((sd*.6,1.,-.3),(*T,(sd*1.,.4,-.6))); se[m]=tourne(((sd*.05,-.35,-1),(-sd*.9,.30,0)),(*T,[((sd*.35,-.95,-.05),(-sd*.7,-.2,.7)),((sd*.70,-.35,.45),(-sd*.3,-.8,.5))]))
    return dict(pose=dict(loc=(0,-1.6,0.),hip=(0,0,-.04)),pistes=dict(pi,head=trajet((.02,0,0),(.3,1.1,(-.04,0,0)))),sens=se,mains=dict(l=[(0,'relax'),(.50,'demi'),(.72,'ouverte')],r=[(0,'relax'),(.50,'demi'),(.72,'ouverte')]),visage=visage(dict(EX['content']),(.9,1.4,dict(EX.get('joie',EX['content'])))),clins=(.15,1.72))
PAS,LONG=6.,3.7; V=LONG/PAS                                                                       # marche commune (mouvements/marche_ballon.py) : 2 pas par seconde, 1,30 m par seconde
def marche_arrivee(p,arret,FR=6.,phase=0.,pied=1):
    """marche normale qui ralentit et s'arrête en douceur, les deux pieds posés. arret : seconde où il ne bouge plus. Renvoie l'acteur et la distance parcourue depuis le temps 0"""
    from mouvement import Acteur; from mouvements import ap; from mouvements.marche_ballon import BRAS; from persos import EXPR
    T1=arret*12.; T0=T1-FR; P=lambda t:V*t if t<=T0 else V*T0+V*FR*(lambda u:u-u**3+.5*u**4)(min(1.,(t-T0)/FR)); vit=lambda t:1. if t<=T0 else float(1-(lambda u:3*u*u-2*u**3)(min(1.,(t-T0)/FR)))
    Q={-1:[],1:[]}; ON=[]; o=T1-1.5
    while o>-22: ON.append(o); o-=PAS
    ON=ON[::-1]; n=len(ON)
    for j,on in enumerate(ON):
        sd=pied if (n-1-j)%2==0 else -pied; der=n-1-j; f=P(on+2.79) if der>1 else P(T1)+(.12 if der==0 else -.10); off=on+7.5 if der>1 else 999.; ec=.36 if der>1 else .50; a=ap(on,off,f,sd*ec,cap=sd*(.10 if der>1 else .20),att=.20 if der>0 else .06); L=Q[sd]
        if L:
            b=L[-1]; t0,D=b['off'],on-b['off']; d=f-b['f']; r=min(1.,max(.0,d/7.4)); h=.55+.45*r; a['vol']=[(t0+u*D,b['f']+d*k,sd*g,z*h,pi*(.25+.75*r),sd*.10) for u,k,g,z,pi in((.22,.184,.40,.52,.86),(.50,.533,.42,.50,.40),(.78,.85,.40,.24,-.06))]
        L.append(a)
    T=np.arange(-20.,T1+40.,.5); hz=[(t,(-.045-.085*math.cos((t-ON[-1]-1.2+.0)/PAS*2*math.pi))*vit(t)-.05*(1-vit(t))) for t in T]
    pl=dict(appuis=Q,pistes=dict(pf=[(t,P(t)) for t in T],pg=[(0,0)],cap=[(0,0)],buste=[(0,.030)],menton=[(0,0.)],calme=[(0,1.)],dz=hz,course=[(t,.52*vit(t)+.0001) for t in T],bras=[(t,1.45*vit(t)+.0001) for t in T]),visage=[(-9,EXPR['neutre'])],mains=lambda t:'relax',bras=BRAS,H0=-.045,lourd=1.); return Acteur(p,(0.,0.),pl),P(T1),vit
class Pote:
    """arrive en marchant de biais depuis le bord de l'image (cap : direction de marche), s'arrête à sa place, puis se tourne vers nous ; les pieds ne glissent pas"""
    def __init__(s,p,fin,cap,arret,EX,n,pied=1,fps=24,ph=0.):
        s.p,s.fin,s.cap,s.ta,s.fps,s.ph=p,A(*fin,0.),cap,arret,fps,ph; s.a,s.d,s.vit=marche_arrivee(p,arret,pied=pied); g=p.c.get('gabarit',(1,1)); s.k=getattr(p,'k',1.)*g[0]; s.e=visage(dict(EX['content']),(arret-.15,arret+.30,dict(EX.get('joie',EX['content']))))
        from mouvement import Acteur; s.brut=Acteur.P
        class X(Acteur):
            def __init__(z): z.ch=p; z.P=lambda t:s.P(t/12)
        T=[i*12/fps for i in range(n)]; s.lag=X().simule(-4,T[-1]+.2,T)
    def P(s,t):
        q=s.brut(s.a,t*12.); l=A(*q['loc']); r=(l-A(0,-s.d,0))*s.k; c,n=math.cos(s.cap),math.sin(s.cap); q['loc']=(s.fin[0]+c*r[0]-n*r[1],s.fin[1]+n*r[0]+c*r[1],l[2]); q['yaw']=q['yaw']+s.cap
        u=doux((t-s.ta+.42)/.70); w=-s.cap*u; h=q['hipr']; q['hipr']=(h[0],h[1],h[2]+.22*w); h=q['chest']; q['chest']=(h[0],h[1],h[2]+.42*w); h=q['head']; q['head']=(h[0],h[1],h[2]+.36*w)
        f=s.e(t); f.update(gx=0.,gz=0.,clin=clin(t,(s.ta+.1,))); q['face']=f; return respire(q,t,s.ph) if t>s.ta else q
    def poser(s,i): q=s.P(i/s.fps); s.p.face_=q['face']; s.p.toe={-1:1.,1:1.}; s.p.pose(dict(q,lag=s.lag[i*12/s.fps]))
# ----------------------------------------------------------------- K : Karim, bras croisés, puis ses mains montent en continu. 4,75 s
def karim(p,EX,BC,PR=2.93):
    """PR : « prouver ». Il lève le menton une fois sur « chaud depuis 2019 », puis ses bras se décroisent et ses mains montent d'un seul geste"""
    X=BC.croises(p); T=(PR-.68,PR+.42); FI=dict(EX['provocation']); ST=dict(EX['stress'],es=1.16,mo=.12)
    return dict(pose=dict(X,loc=(0,0,0),yaw=.10,hip=(0,0,-.04),footl=(-.60,.04,0,0,-.22),footr=(.60,-.06,0,0,.26)),
        pistes=dict(handl=trajet(X['handl'],(*T,[(.62,-1.72,-1.02),(-.04,-1.50,-.55),(-.34,-1.08,-.15)])),handr=trajet(X['handr'],(*T,[(-.62,-1.34,-1.22),(.06,-1.36,-.72),(.26,-1.08,-.22)])),elbl=trajet(X['elbl'],(*T,(-1,.3,-.8))),elbr=trajet(X['elbr'],(*T,(1,.3,-.8))),
            chest=trajet((-.05,0,0),(*T,(.05,0,0))),head=trajet((-.05,0,-.05),(1.05,1.60,(-.15,0,-.05)),(*T,(.03,0,0)))),
        sens=dict(l=tourne((X['handdl'],X['handxl']),(*T,[((-.18,-.15,1),(.35,-1,0))])),r=tourne((X['handdr'],X['handxr']),(*T,[((.18,-.15,1),(-.35,-1,0))]))),mains=dict(l=[(0,X['mainl']),(T[0]+.42,'demi'),(T[0]+.62,'ouverte')],r=[(0,X['mainr']),(T[0]+.37,'relax'),(T[0]+.50,'demi'),(T[0]+.62,'ouverte')]),
        visage=visage(FI,(T[0]+.15,T[0]+.75,ST)),regard=trajet((.1,0),(T[0]+.1,T[0]+.4,(0,0)),(3.75,3.92,(-.9,0))),clins=(.55,2.05,3.45,4.35)),T
