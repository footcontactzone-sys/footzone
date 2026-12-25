# plans du concours. studio : P accroche (maillot à la main), L concours lancé, J les deux maillots, D les dates, T téléphone et chrono, Z couverture. city : R les potes arrivent, A le joueur actif, K « chaud depuis 2019 »
EX=expressions.E; S_=lambda k,n,ph=0.:math.sin(2*math.pi*(k/n+ph)); ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
from mouvements.geste import DEBOUT; from mouvements import attente_bras_croises as BC
JOIE=dict(EX['joie']) if 'joie' in EX else dict(EX['content']); SUR=dict(EX['surprise'],gx=0.,gz=0.)
import importlib as _il; sys.path.insert(0,ICI0); import cadence,jeu_mehdi as JM; _il.reload(cadence); _il.reload(JM); JEU={}
def jeu(nom,fab,n):
    """le jeu de Mehdi pour ce plan, préparé une seule fois"""
    if nom not in JEU: JEU[nom]=JM.Jeu(M,fab()).prepare(n)
    return JEU[nom]
def crochet(p): o=[o for n,o in p.hand[1] if n=='poing'][0]; H=np.array(o.matrix_world); return H[:3,3]+H[:3,:3]@A(0,-.10,-.52)
def pendule(L,q,k):
    """maillot posé d'après le pendule : le cintre s'incline, le bas du tissu traîne un peu derrière"""
    C=q['C']; Q=Matrix.Translation((C[0]+.02,C[1],C[2]+.02))@Matrix.Rotation(q['rz'],4,'Z')@Matrix.Rotation(q['y'],4,'X')@Matrix.Rotation(-q['x'],4,'Y')@Matrix.Scale(k,4)@Matrix.Translation((-.12,0,-.50))
    for i,o in enumerate(L):
        o.hide_render=False; o.matrix_world=Q
        if i==0:
            if 'v0' not in REPOS: REPOS['v0']=B.getv(o).copy()
            v=REPOS['v0'].copy(); d=np.clip((-.25-v[:,2])/1.9,0,1.1)**2; v[:,0]-=np.clip(.050*q['vx'],-.16,.16)*d; v[:,1]-=np.clip(.055*q['vy'],-.18,.18)*d; B.setv(o,v)
REPOS={}
def cache(L,on=True):
    for o in L: o.hide_render=on
def monde(k,conf=True):
    """remet le studio à zéro : lumière chaude, tout caché sauf le décor"""
    s.ball((0,-900,0)); s.lights((0,-2,7),(0,1),1.15); s.key.data.size=6; s.key.data.color=(1,.95,.86); s.r1.data.color=(1,.80,.30); s.r2.data.color=(1,.30,.45); confettis(k,conf)
    for L in MA: cache(L)
    for L in(ET50,ET0,CA[0],CA[1],[RAIL],CHR,TEL.O): cache(L)
def debout(p,x,y,z,**k):
    P=dict(DEBOUT,loc=(x,y,z)); P.update(k); return P
def tient(p,P,m,W,palme=(0,-1,0)):
    """la main m ferme le poing sur le crochet du cintre"""
    vers(p,P,m,W); P['main'+m]='poing'; P['handd'+m]=(0,-.1,1); P['handx'+m]=palme; return P
def plan_studio(p,k):
    monde(k); montre(M,True); z0=.55
    if p=='P':                                                                                   # 43 dessins : il montre le maillot, le regarde, nous regarde ; « zéro » au dessin 26 : recul, yeux, main
        G=jeu('P',lambda:dict(JM.P_accroche(z0,EX),pendule=lambda s,n:JM.Pendule(s,n,crochet)),43); G.poser(k); q=G.pend(k); pendule(MA[0],q,1.42); v=k-26
        u=(v+.6)/3.2; pose_l(ET50,2.06-.30*max(0,u),-1.75,5.42+(0. if v<0 else -3.9*u*u),1.,ry=-.10-.6*q['x']+(1.5*u if v>=0 else 0.),on=v<4)
        w=v/12.; e=1-math.exp(-w*9)*math.cos(w*21)*.42 if v>=0 else 1.; pose_l(ET0,1.50,-2.5,5.22,.84*e,ry=.20*math.exp(-w*2.6)*math.sin(w*13)+.05*math.sin(w*3.1),on=v>=0); return dict(cam=(.25,-17.2,8.9),to=(.25,0,9.05),lens=32.5,focus=16.5,petit=.35,scene='punchline' if 0<=v<4 else 'jour')
    if p=='L':                                                                                   # 18 dessins : il plie les genoux, saute, lève les bras, amortit
        G=jeu('L',lambda:JM.L_saut(z0,EX),18); G.poser(k); return dict(cam=(.1,-20.5,6.6),to=(0,0,7.75),lens=25.5,focus=20.5,petit=.4,scene='jour')
    if p=='J':                                                                                   # les deux maillots arrivent en tournant et s'arrêtent face à nous
        montre(M,False); cache([RAIL],False); RAIL.matrix_world=Matrix.Translation((0,0,9.55)); u=k/12.
        for i,L in enumerate(MA): v=max(0.,u-.18*i); a=(1-ez(v/1.1))*(3.6 if i==0 else -3.6); pend(L,(-1.36,1.36)[i],0.,9.62,1.10,.10*math.exp(-v*1.1)*math.sin(v*7+i),a+.10*math.sin(v*2.2+i)*(v>1.),on=v>0 or i==0)
        return dict(cam=(0,-15.0,7.3),to=(0,0,7.65),lens=37.5,focus=15.,petit=.4,scene='jour')
    if p=='D':                                                                                   # 26 déc, puis 4 janv tombe à côté
        montre(M,False); u=k/12.; a=lambda t:(1-ez(t/.16))*3.2 if t<.16 else .16*math.exp(-(t-.16)*9)*abs(math.sin((t-.16)*22)); pose_l(CA[0],-1.32,-.6,z0+1.27+a(u),1.,rz=.12,on=True); pose_l(CA[1],1.32,-.6,z0+1.27+a(max(0,u-.32)),1.,rz=-.12,on=u>=.32); return dict(cam=(0,-13.2,4.1),to=(0,0,3.55),lens=33,focus=12.6,petit=.4,scene='jour')
    if p=='T':
        montre(M,False); ZT=z0; c=A(.62,-2.6,ZT); TEL.poser(np.array(Matrix.Translation((c[0],c[1],c[2]+.47))@Matrix.Rotation(-.07,4,'Z')@Matrix.Rotation(-.13,4,'X')))
        for o in TEL.O: o.hide_render=False
        for i,o in enumerate(CHR): o.hide_render=(1<=i<=11 and i-1!=k); o.matrix_world=Matrix.Translation((c[0]-.37,c[1]-.36,c[2]+.225))@Matrix.Rotation(.12,4,'Z')@Matrix.Rotation(np.pi/2-.10,4,'X')@Matrix.Scale(.70,4)
        for o,p0,a0,vz in CO: o.hide_render=True
        s.lights((.4,-2.4,2.4),(0,1),.55); return dict(cam=(c[0]-.15,c[1]-3.35,ZT+.92),to=(c[0]-.14,c[1],ZT+.55),lens=50,focus=3.35,petit=.3,tel=np.array(TEL.M),scene='jour')
    if p=='Z':                                                                                   # couverture : un maillot dans chaque main
        P=debout(M,0,.2,z0,chest=(-.06,0,0),head=(-.04,.0,.0),face=dict(JOIE,gx=0.,gz=0.),elbl=(-1,.5,-.7),elbr=(1,.5,-.7)); tient(M,P,'l',(-2.15,-1.0,9.45),(.2,-1,0)); tient(M,P,'r',(2.15,-1.0,9.45),(-.2,-1,0)); M.pose(attrape(M,P))
        for sd,L in((-1,MA[0]),(1,MA[1])): o=[o for n,o in M.hand[sd] if n=='poing'][0]; H=np.array(o.matrix_world); C=H[:3,3]+H[:3,:3]@A(0,-.10,-.52); pend(L,C[0]+.02,C[1],C[2]+.02,1.30,.05*sd,-.12*sd)
        return dict(cam=(0,-18.6,8.1),to=(0,0,8.75),lens=35,focus=17.8,petit=.35,scene='jour')
POTES=(('karim',-2.15,.9,.12),('enzo',2.25,1.1,-.12),('jordan',-1.15,3.0,.05),('moussa',1.55,5.0,-.05),('nassim',-3.3,4.2,.15))
def plan_city(p,k):
    s.ball((0,-900,0)); [montre(q,False) for q in P_.values()]
    if p=='R':                                                                                   # à chaque temps, un pote de plus derrière lui
        s.lights((0,0,7),(0,1),1.); d=k; h_=cadence.TR+d/12.+1e-4; k=sum(h_>=q for q in cadence.POT) if h_<cadence.TRF else 6+int((h_-cadence.TRF)*10)%4; n=min(5,k); fete=k>5; montre(M,True); jeu('R',lambda:JM.R_potes(EX),25).poser(d)          # d : dessin de Mehdi (12 par seconde), k : dessin des potes, inchangé
        for i,(c,x,y,ya) in enumerate(POTES):
            if i>=n: continue
            q=P_[c]; montre(q,True); age=k-1-i; sa=[.85,.25,0.][min(2,age)] if not fete else .30*max(0,S_(k+i,3)); lev=(i+k)%2 if fete else 0; f=dict(EX['content'],gx=-.2*np.sign(x)) if not fete else dict(JOIE,gx=0.); G=dict(handl=(-.55,-.30,1.75+.15*lev),elbl=(-1,.1,-.4),mainl='poing',handdl=(0,-.1,1),handxl=(.1,-1,0)) if i%2==0 else dict(handr=(.72,-.75,.95+.1*lev),elbr=(1,.2,-.7),mainr='ouverte',handdr=(.15,-.10,1),handxr=(-.1,-1,0)); PP=debout(q,x,y,sa,yaw=ya,head=(-.03,.05*S_(k+i,3),.04*S_(k+i,4)),face=f); PP.update(G); q.pose(attrape(q,PP))
        return dict(cam=(0,-19.5,7.0),to=(0,1.5,6.72),lens=30,focus=18.4,petit=.7,scene='nuit')
    if p=='A':                                                                                   # il court balle au pied
        q=P_['jordan']; montre(q,True)
        if 'ACT' not in globals() or globals()['ACT'][0] is not q:
            from mouvement import Acteur,Ballon,RB; from mouvements import enchainer,course; a=Acteur(q,(0.,22.),enchainer([course.sprint(8,expression='concentration')])); T0=3.; cl=[T0+i for i in range(26)]; globals()['ACT']=(q,a,T0,a.simule(T0-4,T0+27,cl))
        _,a,T0,lag=ACT; t=T0+k; Q=a.P(t); g=getattr(q,'k',1.); O=A(0,22,0); f=q.expr('concentration' if k<14 else 'joie'); f.update(gx=0.,gz=-.35 if k<14 else 0.,clin=1. if k==9 else 0.); Q['face']=f; q.pose(dict(Q,lag=lag[t])); y=22-a.T('pf',t)
        ph=(t%4)/4.; av=.55+1.05*(ph if ph<.75 else 3*(1-ph)); by=y-1.35-av; s.ball((.16,by,.64),(by*1.55,0,.3)); to=A(.25,y-.5,6.1); cam=to+A(-5.2,-15.,-1.9); s.lights((0,y,6),(.2,1),1.); return dict(cam=cam,to=to,lens=22.5,focus=15.8,petit=.5,roulis=.03,scene='nuit')
    if p=='K':                                                                                   # 0-5 : bras croisés, il se la raconte ; 6-9 : « prouver », il se décompose
        q=P_['karim']; montre(q,True); g=getattr(q,'k',1.); s.lights((0,0,8*g),(0,1),.95); b=S_(k,6)
        if k<6: P=debout(q,0,0,0,yaw=.10,hip=(.10*b,0,-.04),chest=(-.10,.03*b,.02*b),head=(-.10+.05*S_(k,3),.05*b,-.06),face=dict(EX['provocation'],gx=.1,clin=1. if k==3 else 0.)); P.update(BC.croises(q)); cam=(0.4,-14.5*g,8.7*g); to=(0,0,8.0*g); l=38; sc='nuit'
        else: j=k-6; P=debout(q,0,0,0,yaw=.10,hip=(0,0,-.10-.03*min(j,2)),chest=(.10+.04*min(j,2),0,.02*S_(j,2)),head=(.02,.06*S_(j,2,.25),0),face=dict(EX['stress'],gx=[0.,-.9,.9,0.][j%4],es=1.16,mo=.12),handl=(-.42+.10*S_(j,2,.25),-1.05,-.15),elbl=(-1,.3,-.8),mainl='ouverte',handdl=(-.18+.14*S_(j,2,.25),-.15,1),handxl=(.35,-1,0),handr=(.42+.10*S_(j,2,.25),-1.05,-.22),elbr=(1,.3,-.8),mainr='ouverte',handdr=(.18+.14*S_(j,2,.25),-.15,1),handxr=(-.35,-1,0)); cam=(.1,-10.5*g,9.25*g); to=(0,0,8.75*g); l=35; sc='tension' if j else 'punchline'
        q.pose(attrape(q,P)); return dict(cam=cam,to=to,lens=l,focus=float(np.linalg.norm(A(*cam)-A(*to))),petit=.5,roulis=.03 if k>=6 else -.02,scene=sc)
plan=plan_studio if MONDE=='studio' else plan_city
