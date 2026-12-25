# plans du concours. studio : P accroche (maillot à la main), L concours lancé, J les deux maillots, D les dates, T téléphone et chrono, Z couverture. city : R les potes arrivent, A le joueur actif, K « chaud depuis 2019 »
EX=expressions.E; S_=lambda k,n,ph=0.:math.sin(2*math.pi*(k/n+ph)); ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
from mouvements.geste import DEBOUT; from mouvements import attente_bras_croises as BC
JOIE=dict(EX['joie']) if 'joie' in EX else dict(EX['content']); SUR=dict(EX['surprise'],gx=0.,gz=0.)
import importlib as _il; sys.path.insert(0,ICI0); import cadence,jeu as JM; _il.reload(cadence); _il.reload(JM); JEU={}
def jeu(nom,fab):
    """le geste d'un perso pour ce plan, préparé une seule fois"""
    if nom not in JEU: JEU[nom]=fab()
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
    if p=='P':                                                                                   # 85 dessins (24 par seconde) : il tend le maillot, le regarde, nous regarde ; « zéro » au dessin 51 : yeux, puis la main
        G=jeu('P',lambda:JM.Jeu(M,dict(JM.accroche(z0,EX),pendule=lambda s,n:JM.Pendule(s,n,crochet))).prepare(85)); G.poser(k); pendule(MA[0],G.pend(k),1.42); w=(k-51)/24.
        u=(w+.05)/.27; pose_l(ET50,2.06-.30*max(0,u),-1.75,5.42-(3.9*u*u if w>=0 else 0.),1.,ry=-.10+(1.5*u if w>=0 else 0.),on=u<1.25)
        e=JM.doux((w+.045)/.17)*(1+.10*math.sin(min(1,max(0,w)/.34)*math.pi)) if w>=0 else 1.; pose_l(ET0,1.50,-2.5,5.22,.84*max(.05,e),ry=0.,on=w>=0); return dict(cam=(.25,-17.2,8.9),to=(.25,0,9.05),lens=32.5,focus=16.5,petit=.35,scene='jour')
    if p=='L':                                                                                   # 35 dessins : il lève les bras une fois et garde la pose ; cadrage proche
        jeu('L',lambda:JM.Jeu(M,JM.lance(z0,EX)).prepare(35)).poser(k); return dict(cam=(.1,-15.5,5.6),to=(0,0,8.4),lens=31,focus=15.5,petit=.35,scene='jour')
    if p=='J':                                                                                   # les deux maillots arrivent en tournant et s'arrêtent face à nous
        montre(M,False); cache([RAIL],False); RAIL.matrix_world=Matrix.Translation((0,0,9.55)); u=(9+k*11/24.)/12.                    # 24 dessins par seconde
        for i,L in enumerate(MA): v=max(0.,u-.18*i); a=(1-ez(v/1.1))*(3.6 if i==0 else -3.6); pend(L,(-1.36,1.36)[i],0.,9.62,1.10,.10*math.exp(-v*1.1)*math.sin(v*7+i),a+.10*math.sin(v*2.2+i)*(v>1.),on=v>0 or i==0)
        return dict(cam=(0,-15.0,7.3),to=(0,0,7.65),lens=37.5,focus=15.,petit=.4,scene='jour')
    if p=='D':                                                                                   # 26 déc, puis 4 janv tombe à côté
        montre(M,False); u=k/24.; a=lambda t:(1-ez(t/.16))*3.2 if t<.16 else .16*math.exp(-(t-.16)*9)*abs(math.sin((t-.16)*22)); pose_l(CA[0],-1.32,-.6,z0+1.27+a(u),1.,rz=.12,on=True); pose_l(CA[1],1.32,-.6,z0+1.27+a(max(0,u-.32)),1.,rz=-.12,on=u>=.32); return dict(cam=(0,-13.2,4.1),to=(0,0,3.55),lens=33,focus=12.6,petit=.4,scene='jour')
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
POTES=(('karim',(-2.45,.9),.96,.98,1),('enzo',(2.45,1.1),-.96,1.06,-1),('jordan',(-1.32,4.0),.96,1.34,-1),('moussa',(1.72,5.4),-.96,1.52,1),('nassim',(-3.95,4.2),.96,1.66,1))          # qui, place, direction de marche, seconde où il s'arrête, dernier pied
def plan_city(p,k):
    s.ball((0,-900,0)); [montre(q,False) for q in P_.values()]
    if p=='R':                                                                                   # à chaque temps, un pote de plus derrière lui
        s.lights((0,0,7),(0,1),1.); montre(M,True); jeu('R',lambda:JM.Jeu(M,JM.ouvre(EX)).prepare(49)).poser(k)          # 49 dessins : il ouvre les bras une fois, les potes arrivent en marchant
        for i,(c,fin,cap,ar,pd) in enumerate(POTES): montre(P_[c],True); jeu(c,lambda:JM.Pote(P_[c],fin,cap,ar,EX,49,pied=pd,ph=.17*i)).poser(k)
        return dict(cam=(0,-19.5,7.0),to=(0,1.5,6.72),lens=30,focus=18.4,petit=.7,scene='nuit')
    if p=='B': k,p=k+.5,'A'
    if p=='A':                                                                                   # il court balle au pied
        q=P_['jordan']; montre(q,True)
        if 'ACT' not in globals() or globals()['ACT'][0] is not q:
            from mouvement import Acteur,Ballon,RB; from mouvements import enchainer,course,touches; pl_=enchainer([course.sprint(8,expression='concentration')]); a=Acteur(q,(0.,22.),pl_); bl_,rap_=touches.ballon(a,pl_['touches']); print('TOUCHES',rap_); T0=3.; cl=[T0+i/2 for i in range(52)]; globals()['ACT']=(q,a,T0,a.simule(T0-4,T0+27,cl),bl_)
        _,a,T0,lag,bl_=ACT; t=T0+k; Q=a.P(t); g=getattr(q,'k',1.); O=A(0,22,0); f=q.expr('concentration' if k<14 else 'joie') if k!=13.5 else JM.visage(q.expr('concentration'),(0,1,q.expr('joie')))(.5); f.update(gx=0.,gz=-.35 if k<13.5 else -.17 if k==13.5 else 0.,clin=max(0.,1-abs(k-9.))); Q['face']=f; q.pose(dict(Q,lag=lag[t])); y=22-a.T('pf',t)
        s.ball(tuple(bl_.pos(t)),(0,0,0)); s.E.ball.matrix_world=bl_.mat(t);          # ballon calé sur la vraie chaussure (mouvements/touches.py) : le pied le touche sans entrer dedans
        to=A(.25,y-.5,6.1); cam=to+A(-5.2,-15.,-1.9); s.lights((0,y,6),(.2,1),1.); return dict(cam=cam,to=to,lens=22.5,focus=15.8,petit=.5,roulis=.03,scene='nuit')
    if p=='K':                                                                                   # 114 dessins : bras croisés, menton levé une fois, puis les bras se décroisent et les mains montent d'un seul geste ; la caméra avance en même temps
        q=P_['karim']; montre(q,True); g=getattr(q,'k',1.); s.lights((0,0,8*g),(0,1),.95); G=jeu('K',lambda:(lambda c,T:(JM.Jeu(q,c).prepare(114),T))(*JM.karim(q,EX,BC,cadence.TK2-cadence.TK))); G[0].poser(k); a,b=G[1]; u=JM.doux((k/24.-a)/(b-a)); m=lambda x,y:A(*x)*(1-u)+A(*y)*u; cam=m((.4,-14.5*g,8.7*g),(.1,-10.5*g,9.25*g)); to=m((0,0,8.*g),(0,0,8.75*g))
        return dict(cam=cam,to=to,lens=38-4.2*u,focus=float(np.linalg.norm(cam-to)),petit=.5,roulis=-.02*(1-u),scene='nuit')
plan=plan_studio if MONDE=='studio' else plan_city
