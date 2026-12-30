# BIBLIOTHÈQUE DE GESTES (28/12) : positions de bras réutilisables et petits pas, pieds posés au sol. T_ : secondes depuis le début du plan.
# Une position est écrite pour le bras à droite de l'image (perso de face) ; l'autre bras est son miroir. h : main depuis l'épaule, e : coude, d : sens des doigts, x : sens de la paume, m : forme, q : force du sens
BR=dict(bas=dict(h=(.52,-.16,-3.10),e=(.45,1,-.2),d=(.05,-.12,-1),x=(-.9,.30,0),m='relax'),
 hanche=dict(h=(.72,-.22,-1.98),e=(1,.45,-.1),d=(-.75,-.30,-.45),x=(-.2,-.9,.3),m='poing'),
 paume=dict(h=(1.08,-1.20,-1.20),e=(.7,.5,-.8),d=(.60,-.65,.25),x=(.15,-.25,1),m='ouverte'),          # « j'y peux rien » : paume vers le ciel
 leve=dict(h=(.75,-.45,1.75),e=(1.,.2,-.3),d=(.05,-.15,1),x=(0,-1,0),m='ouverte'),                    # bras levé, paume devant
 coucou=dict(h=(1.05,-.95,.95),e=(1.,.4,-.7),d=(.05,-.20,1),x=(0,-1,0),m='ouverte'),
 poing=dict(h=(.80,-1.05,.55),e=(1.,.4,-.8),d=(-.10,-.15,1),x=(-.7,.6,0),m='poing'),
 montre=dict(h=(.55,-2.70,-.55),e=(.7,.4,-.8),d=(.0,-1,.08),x=(-1,-.05,-.15),m='ouverte'),            # la main montre quelqu'un devant
 cri=dict(h=(.42,-1.15,.55),e=(1.,.3,-.6),d=(-.35,-.55,.75),x=(-.8,.35,0),m='ouverte'),               # main en porte-voix
 front=dict(h=(-.30,-1.28,1.86),e=(1.,.10,-.10),d=(-.95,-.05,.10),x=(.0,.15,-1),m='tendue'),          # main en visière au-dessus des yeux
 oreille=dict(h=(.18,.02,.95),e=(1.,.25,-.5),d=(-.22,.02,1),x=(-.55,-.85,0),m='ouverte'),          # il tend l'oreille
 devant=dict(h=(.55,-2.0,-1.10),e=(.9,.6,-.4),d=(-.10,-1,-.25),x=(-.1,.1,-1),m='relax'),              # bras devant soi, on regarde sa manche
 tatonne=dict(h=(.35,-2.75,-.75),e=(.8,.6,-.5),d=(.0,-1,.25),x=(0,-.2,-1),m='ecartee'),               # il avance la main, il voit rien
 tete=dict(h=(.04,-.45,1.75),e=(1.,.2,.1),d=(-.80,-.05,.60),x=(-.3,-.1,-1),m='ouverte'),
 genou=dict(h=(.30,-1.35,-3.05),e=(.7,.6,-.1),d=(.0,-.6,-.8),x=(0,.8,-.6),m='relax'),
 course_av=dict(h=(.30,-1.74,-1.16),e=(.95,.9,-.45),d=(-.18,-1,.30),x=(-.9,.0,-.1),m='demi'),course_ar=dict(h=(.52,-.10,-2.26),e=(.50,1,-.10),d=(.05,-1,-.55),x=(-.9,0,-.1),m='demi'))
SOL_={}
def _b(b,**k): return dict(BR[b] if isinstance(b,str) else b,**k)
def bras_(P,m,p0,*M):
    """anime un bras : position de départ, puis (début, fin, position[, points de passage de la main…])"""
    sd=-1. if m=='l' else 1.; mi=lambda v:tuple(A(*v)*A(sd,1,1)); B_=_b(p0); L=[(a,b,_b(q),v) for a,b,q,*v in M]
    P['hand'+m]=tuple(tj(mi(B_['h']),*[(a,b,[mi(w) for w in v]+[mi(q['h'])]) for a,b,q,v in L])); P['elb'+m]=tuple(tj(mi(B_['e']),*[(a,b,mi(q['e'])) for a,b,q,v in L])); Q=tj(B_.get('q',1.),*[(a,b,q.get('q',1.)) for a,b,q,v in L])
    d,x=sens((mi(B_['d']),mi(B_['x'])),*[(a,b,[(mi(q['d']),mi(q['x']))]) for a,b,q,v in L]); P['handd'+m]=tuple(A(*d)*Q); P['handx'+m]=tuple(x); P.pop('paume'+m,None); f=B_['m']
    for a,b,q,v in L: f=q['m'] if T_>=a+(b-a)*(.62 if q['m'] in('porte','sachet','ecrit') else .42) else f
    P['main'+m]=f
    if f in('tendue','ecartee','posee','sachet','index'): MP.ajoute(PC_[0],f,(int(sd),))
    return P
def solve(p,P,m,cle,fait):
    """position calculée une fois au bon endroit (cravate, carnet…), gardée dans le repère du torse. fait(p,P) -> P avec la main m placée"""
    k=(p.n,m,cle)
    if k not in SOL_:
        Q=fait(p,dict(P)); p.pose(dict(Q,face={}),False); C=np.linalg.inv(np.array(p.B['chest'])[:3,:3]); sd=-1. if m=='l' else 1.; mi=lambda v:tuple(A(*v)*A(sd,1,1)); x=C@A(*Q['paume'+m]) if 'paume'+m in Q else A(*Q['handx'+m]); d=A(*Q['handd'+m]); SOL_[k]=dict(h=mi(Q['hand'+m]),e=mi(Q['elb'+m]),d=mi(d/np.linalg.norm(d)),x=mi(x),m=Q['main'+m],q=float(np.linalg.norm(d)))
    return dict(SOL_[k])
def pieds_(p,P,loc,yaw,l,r):
    """pieds fixes au sol pendant que le corps bouge. l, r : (départ (x,y,z,cap), (t0,t1,arrivée[,hauteur]) …) en unités de la scène ; loc : (x,y,z) du bassin au sol. renvoie P, loc"""
    k=K_(p)
    for m,(W0,*M) in(('l',l),('r',r)):
        W=A(*W0); pi=0.; lev=0.
        for q in M:
            a,b,W1=q[:3]; h=q[3] if len(q)>3 else .55
            if T_>=a:
                u=doux((T_-a)/(b-a)); W=W+(A(*W1)-W)*u; w=min(1.,max(0.,(T_-a)/(b-a))); lev=h*math.sin(math.pi*w)**1.0 if w<1 else 0.; pi=.55*math.sin(2*math.pi*w)*(1 if w<.5 else .6) if w<1 else 0.
        o=tourne_(-yaw,*(W[:3]-A(*loc))); P['foot'+m]=(o[0]/k[0],o[1]/k[0],o[2]/k[2]+lev,pi,W[3]-yaw)
    P['yaw']=yaw; return P
def ici(p,x,y,yaw,f): k=K_(p)[0]; o=tourne_(yaw,f[0]*k,f[1]*k,0.); return (x+o[0],y+o[1],0.,yaw+f[4])          # pied d'une pose fixe -> point au sol
def vit_(t0,t1,n=1.):
    """petites secousses qui s'éteignent (coup de main, frisson)"""
    u=(T_-t0)/(t1-t0); return math.sin(2*math.pi*n*u)*math.sin(math.pi*u) if 0<u<1 else 0.
PC_=[None]
def met3(c,P,ex,x,y,z=0.,L=('bas',),R=('bas',),prep=None,**k):
    """met2 avec les deux bras animés : L et R = (position de départ, (t0,t1,position[,passage])…)"""
    def f(p,Q):
        PC_[0]=p; Q=prep(p,Q) if prep else Q
        if L: Q=bras_(Q,'l',*(L(p,Q) if callable(L) else L))
        if R: Q=bras_(Q,'r',*(R(p,Q) if callable(R) else R))
        return Q
    return met2(c,P,ex,x,y,z,prep=f,**k)
def bat(t0,t1,f,k=1.):
    """aller-retour régulier (coucou, doigt qui fait non, pied qui tape) qui commence et finit en douceur"""
    u=T_-t0
    return 0. if u<=0 or T_>=t1 else k*math.sin(2*math.pi*f*u)*min(1.,u/.18)*min(1.,(t1-T_)/.18)
def bras_ballon(P): return {k:v for k,v in chemin.BRAS_BALLON2.items()}
def ballon_bras(c,p,x,y,yaw):
    """ballon calé sous le bras droit de l'image, après la pose"""
    chemin.ballon_sous_le_bras(p,s,dict(p.P_,**{}) if hasattr(p,'P_') else dict(chemin.BRAS_BALLON2,loc=tr(x,y,0),yaw=yaw+TR[2]),centre=chemin.CENTRE2); G[c]=VC.capture(p); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64,tenu=c)
def met_b(c,P,ex,x,y,L=('bas',),**k):
    """perso, ballon sous le bras (à droite de l'image), l'autre bras animé"""
    def f(p,Q): PC_[0]=p; Q=dict(Q,**chemin.BRAS_BALLON2); Q=bras_(Q,'l',*L) if L else Q; p.P_=dict(Q); return Q
    p=met2(c,P,ex,x,y,prep=f,**k); p.P_['face']=O[-1][3]; ballon_bras(c,p,x,y,P.get('yaw',0.)); return p
