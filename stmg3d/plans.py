# plans : A téléphone en main (3 écrans au montage) · B Kévin, chip en main · C0 Hugo explique, C1 zéro match, C2 sondage, C3 tableau, C4 graphiques · D0 Kévin colorie, D1 la feuille de près · F fin (Hugo choqué, Kévin mange) · Z couverture
EX=expressions.E
def OBJ(): return {n:L for n,L in dict(table=TA,chip=[CH],feuille=[FE]).items() if not L[0].hide_render}
def cache(L,on=True):
    for o in L: o.hide_render=on
def monde(table=False,vide=0):
    s.ball((0,-900,0)); s.lights((0,-2,7),(0,1),1.05); s.key.data.size=7; s.key.data.color=(1,.95,.86); s.r1.data.color=(1,.78,.42); s.r2.data.color=(.45,.75,1.); cache(TA+[FE,LIV]+FT_+MI,not table); cache([CH]); cache(TEL.O); cache([TB[0]],bool(vide)); cache([TB[1]],not vide); montre(KV,False); montre(HG,False)
def debout(x,y,**k): return dict(dict(loc=(x,y,0),footl=(-.52,.06,0,0,-.18),footr=(.54,-.10,0,0,.24),handl=(-.46,-.16,-3.12),elbl=(-.45,1,-.2),handr=(.46,-.16,-3.12),elbr=(.45,1,-.2),mainl='relax',mainr='relax'),**k)
def assis(x,y,**k): return dict(dict(loc=(x,y,0),hip=(0,0,-1.75),footl=(-.75,-2.4,0,0,-.15),footr=(.75,-2.4,0,0,.15),kneel=(-.4,-1,.6),kneer=(.4,-1,.6)),**k)
def tete(p,x=0,y=-.4,z=-.15): return np.array(p.HD@Vector((x,y,z)))
def bouche_chip(p,sur_levre=(.05,-1.02,-.60),r=(.25,.1,.5)):
    """la chip est entre les lèvres et les doigts"""
    cache([CH],False); CH.matrix_world=p.HD@Matrix.Translation(sur_levre)@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[1],4,'Y'); return np.array(CH.matrix_world)[:3,3]
BLASE=dict(bi=-.01,bo=-.02,br=.05,lu=.36,ll=.12,mw=.20,cl=.0,cr=.03,nas=.2)
MACHE=dict(bi=.03,ba=.2,lu=.20,ll=.24,mw=.20,cl=.060,cr=.085,grin=.35,nas=.2,moue=.2)
def plan(p):
    if p=='A':
        monde(vide=1); cache(TEL.O,False); c=A(1.6,-1.0,9.0); TEL.poser(np.array(Matrix.Translation(tuple(c))@Matrix.Rotation(.04,4,'Z')@Matrix.Rotation(-.05,4,'X')@Matrix.Rotation(.02,4,'Y'))); s.lights((c[0],c[1]+1.,c[2]-.5),(0,1),1.0); s.r1.data.energy*=.30; s.r2.data.energy*=.08; return dict(cam=(c[0]+.02,c[1]-1.86,c[2]+.215),to=(c[0]+.02,c[1],c[2]+.215),lens=40,focus=1.9,petit=.6,tel=np.array(TEL.M))
    if p=='B':
        monde(); montre(KV,True); P=debout(.9,1.5,yaw=.04,chest=(-.02,.02,0),head=(-.03,.05,.05),face=dict(EX['blase'],gx=0.,gz=0.),mainl='poing',handdl=(0,-.15,-1),handxl=(.35,-1,0)); vers(KV,P,'l',(-1.05,-.55,6.75)); P.update(elbl=(-1,.6,-.3)); KV.pose(attrape(KV,P)); C=bouche_chip(KV,(.42,-1.30,-.95),(.35,.2,.3)); vers(KV,P,'r',C+A(.42,-.05,-.50)); P.update(mainr='demi',elbr=(1,.3,-.7),handdr=(-.45,-.30,.85),handxr=(-.5,.6,.1)); KV.pose(attrape(KV,P))
        return dict(cam=(.45,-13.2,8.6),to=(.45,0,8.95),lens=36,focus=12.8,petit=.35)
    if p in('C0','C1'):
        f=p=='C1'; monde(); montre(HG,True); P=debout(-1.75,3.6,yaw=.16 if not f else .02,chest=(-.02,.03,.02),head=(-.02,.03,-.10 if not f else .0),face=dict(HG.expr('content'),gx=.0,bl=.03) if not f else dict(EX['stress'],gx=0.,gz=0.))
        if not f: vers(HG,P,'r',(1.05,4.6,9.15)); P.update(mainr='ouverte',elbr=(.7,.2,-.9),handdr=(1,.25,.45),handxr=(-.25,-1,.25)); P.update(handl=(-.62,-.10,-3.02))
        else: vers(HG,P,'l',(-2.62,3.0,10.0)); vers(HG,P,'r',(-.72,3.0,10.0)); P.update(mainl='ouverte',mainr='ouverte',elbl=(-1,-.1,-.3),elbr=(1,-.1,-.3),handdl=(.35,.2,1),handdr=(-.35,.2,1),handxl=(1,.1,-.2),handxr=(-1,.1,-.2))
        HG.pose(attrape(HG,P)); return dict(cam=(.02,-12.6,9.2),to=(.02,3.6,10.3),lens=30,focus=15.8,petit=.35) if not f else dict(cam=(-.55,-11.0,9.2),to=(-.55,3.6,10.35),lens=31,focus=13.8,petit=.35)
    if p in('C2','C3','C4'):
        monde(); x,z=dict(C2=(1.55,11.25),C3=(1.72,8.75),C4=(1.75,6.35))[p]; return dict(cam=(x-.2,-1.8,z+.15),to=(x,8.7,z+.45),lens=26,focus=10.4,petit=.2,roulis=.03)
    if p in('D0','D1'):
        monde(table=True); montre(KV,True); FM_=Matrix.Translation((.30,-4.0,ZT+.50))@Matrix.Rotation(-.05,4,'Z')@Matrix.Rotation(.34,4,'X'); FE.matrix_world=FM_; LIV.matrix_world=FM_; W=np.array(FM_@Vector((.62,.10,.03)))                          # W : la pointe du feutre
        P=assis(0.,-.2,hipr=(.10,0,0),chest=(.12,.02,-.04),head=(-.04,.08,-.05),face=dict(EX['concentration'],gx=.15,gz=-.80,mx=.03,mw=.15),mainl='poing',handdl=(0,-.10,-1),handxl=(.35,-1,0),mainr='poing',handdr=(-.25,-.62,-.75),handxr=(-.8,.35,-.3)); vers(KV,P,'l',(-2.55,-2.75,ZT+2.12)); P.update(elbl=(-1,.5,-.3),elbr=(1,.4,-.3)); D=A(.10,.62,.95)
        for _ in range(4):                                                                       # la main se déplace jusqu'à ce que la pointe touche la feuille
            vers(KV,P,'r',W+D); KV.pose(attrape(KV,P)); o=[o for n_,o in KV.hand[1] if n_=='poing' and 'feutre' in o.name][0]; H=np.array(o.matrix_world); d=B.unit(A(.12,-.62,-.78)); pt=(H@np.r_[A(-.125,-.315,-.570)+.60*d,1])[:3]; D=D+(W-pt)
        print('pointe',np.round(pt-W,3)); 
        if p=='D0': return dict(cam=(-.30,-15.2,8.9),to=(-.30,-1.9,7.65),lens=35,focus=13.3,petit=.35)
        return dict(cam=(1.05,-7.0,9.4),to=(.97,-4.05,5.25),lens=34,focus=5.2,petit=.3,roulis=.05)
    if p in('F','Z'):
        monde(); montre(KV,True); montre(HG,True); P=debout(1.75,.2,yaw=-.10,chest=(-.03,-.02,0),head=(-.04,-.03,-.05),face=dict(MACHE,gx=-.1 if p=='F' else 0.,gz=0.),mainl='poing',handdl=(0,-.15,-1),handxl=(.35,-1,0)); vers(KV,P,'l',(.35,-1.75,6.35)); P.update(elbl=(-1,.5,-.3)); KV.pose(attrape(KV,P)); C=bouche_chip(KV,(.46,-1.26,-1.02),(.35,.2,.3)); vers(KV,P,'r',C+A(.42,-.05,-.50)); P.update(mainr='demi',elbr=(1,.3,-.7),handdr=(-.45,-.30,.85),handxr=(-.5,.6,.1)); KV.pose(attrape(KV,P))
        Q=debout(-1.75,1.1,yaw=.30,chest=(-.04,.04,.05),head=(-.03,.05,.12),face=dict(HG.expr('surprise'),gx=.75,gz=-.15)); vers(HG,Q,'l',(-3.05,.35,9.9)); vers(HG,Q,'r',(-.62,.15,9.7)); Q.update(mainl='ouverte',mainr='ouverte',elbl=(-1,-.1,-.4),elbr=(.7,.1,-.8),handdl=(.30,.1,1),handdr=(-.15,.1,1),handxl=(.9,.2,-.1),handxr=(-.9,.2,-.1)); HG.pose(attrape(HG,Q))
        return dict(cam=(.05,-16.9,8.6),to=(.05,0,8.95),lens=33,focus=15.8,petit=.35)
    raise ValueError(p)
