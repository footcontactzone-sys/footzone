# plans du concours. studio : P accroche (maillot à la main), L concours lancé, J les deux maillots, D les dates, T téléphone et chrono, Z couverture. city : R les potes arrivent, A le joueur actif, K « chaud depuis 2019 »
EX=expressions.E; S_=lambda k,n,ph=0.:math.sin(2*math.pi*(k/n+ph)); ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
from mouvements.geste import DEBOUT; from mouvements import attente_bras_croises as BC
JOIE=dict(EX['joie']) if 'joie' in EX else dict(EX['content']); SUR=dict(EX['surprise'],gx=0.,gz=0.)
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
    if p=='P':                                                                                   # 0-3 : il montre le maillot ; 4-9 : « zéro euro », l'étiquette tombe, il est choqué
        choc=k>=4; b=.10*S_(k,4) if not choc else .16*math.exp(-(k-4)*.35)*S_(k,3,.25); W=A(1.55,-1.15,9.55+(.0 if not choc else .12)); f=dict(EX['content'],gx=.15,gz=0.,br=.05,clin=1. if k==2 else 0.) if not choc else dict(SUR,es=1.17 if k<7 else 1.10,gx=.55 if k>=6 else .2,gz=-.25 if k>=6 else 0.)
        P=debout(M,-1.55,.2,z0,yaw=.10+.02*S_(k,4),hip=(.0,0,-.03+.02*S_(k,4)),chest=(-.02,.06+.02*S_(k,4),-.05),head=(.0,.10,.16 if not choc else .20),face=f,elbr=(1,.5,-.7),elbl=(-1,.6,-.2)); tient(M,P,'r',W-A(0,0,.05),(-.2,-1,0))
        if choc: vers(M,P,'l',(-2.75,-1.6,8.75+.05*S_(k,3))); P.update(mainl='ouverte',handdl=(-.25,-.15,1),handxl=(.35,-1,0),elbl=(-1,.3,-.7))
        else: P.update(handl=(-.40,-.22,-2.05),elbl=(-1,.45,0),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3))
        M.pose(attrape(M,P)); o=[o for n,o in M.hand[1] if n=='poing'][0]; H=np.array(o.matrix_world); C=H[:3,3]+H[:3,:3]@A(0,-.10,-.52); pend(MA[0],C[0]+.02,C[1],C[2]+.02,1.42,b,-.10)
        u=(k-4)/3. if choc else 0.; pose_l(ET50,2.45-.9*u,-1.75,5.55+(.05*S_(k,4) if not choc else -.2-3.9*u*u),1.05,ry=-.10+.05*S_(k,4)+1.4*u,on=(not choc) or k<=6); pose_l(ET0,2.22,-2.5,5.30,[.95,1.12,.90,.98,.92,.95][min(5,max(0,k-4))],ry=.10*S_(k,3),on=choc); return dict(cam=(.25,-17.2,8.9),to=(.25,0,9.05),lens=34,focus=16.5,petit=.35,scene='punchline' if k in(4,5) else 'jour')
    if p=='L':                                                                                   # bras levés, confettis
        j=[.0,.55,.85,.60,.15,.0,.35,.60][k%8]; c=.5*(1-math.cos(k*math.pi/4)); P=debout(M,0,.2,z0+j*.8,hip=(0,0,-.30*(j<.1)),chest=(-.10,0,0),head=(-.12,.04*S_(k,4),0),face=dict(JOIE,gx=0.,gz=.1),handl=(-1.05,-.35,2.05+.15*c),elbl=(-1,.2,-.3),handr=(1.05,-.35,2.05+.15*c),elbr=(1,.2,-.3),mainl='poing',mainr='poing',handdl=(-.2,-.1,1),handdr=(.2,-.1,1),handxl=(.1,-1,0),handxr=(-.1,-1,0)); q=.5*min(1,j); P.update(footl=(-.62,.06+.5*q,j*.9,.5*q,-.2),footr=(.62,.06+.9*q,j*.9,.8*q,.2)) if j>.1 else None; M.pose(attrape(M,P)); confettis(k*2.2); return dict(cam=(.1,-15.5,5.6),to=(0,0,8.4),lens=31,focus=15.5,petit=.35,roulis=.03*S_(k,8),scene='jour')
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
POTES=(('karim',-2.15,.9,.12),('enzo',2.25,1.1,-.12),('jordan',-1.05,3.2,.05),('moussa',1.35,3.5,-.05),('nassim',-3.3,4.2,.15))
def plan_city(p,k):
    s.ball((0,-900,0)); [montre(q,False) for q in P_.values()]
    if p=='R':                                                                                   # à chaque temps, un pote de plus derrière lui
        s.lights((0,0,7),(0,1),1.); n=min(5,k); fete=k>5; montre(M,True); b=S_(k,2,.25); P=debout(M,0,-1.6,.0,chest=(-.05,.03*b,.02*b),head=(-.05,.04*b,.03*b),face=dict(EX['content'],gx=.0) if k<6 else dict(JOIE,gx=0.),handl=(-1.25,-.55,-.75+.1*b),elbl=(-1,.4,-.6),handr=(1.25,-.55,-.75-.1*b),elbr=(1,.4,-.6),mainl='ouverte',mainr='ouverte',handdl=(-.7,-.35,.45),handdr=(.7,-.35,.45),handxl=(.3,-.8,.5),handxr=(-.3,-.8,.5)); M.pose(attrape(M,P))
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
