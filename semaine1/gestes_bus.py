# « Le faux recruteur », dans la rue du bus
LOUCHE=lambda:R1.R_().LOUCHE
def carnet_l(p,P):
    if not hasattr(p,'carnet_'): P=tient_carnet(p,P,'l',(-1.30,-1.05,6.55),(.62,-.70,.10),(.05,-.62,.80),(-1,.35,-.6)); p.carnet_=1; MP.ajoute(p,'sachet',(1,)); return P
    y=P['yaw']; P['mainl']='porte'; return bras(p,P,'l',A(*P['loc'])+tourne_(y,-1.30,-1.05,6.55)*K_(p)[0],MP.oriente(tourne_(y,.62,-.70,.10),tourne_(y,.05,-.62,.80)),tourne_(y,-1,.35,-.6))
def cravate_r(p,P):
    MP.ajoute(p,'sachet',(1,)); y=P['yaw']; P['mainr']='sachet'; p.pose(dict(P,face={})); C=np.array(p.B['chest']); k=K_(p)[0]; l=A(*P['loc']); w=l+((C@np.r_[.0,-.88,7.62,1])[:3]-l)*k; Rm=MP.oriente(tourne_(y,-.80,-.12,.58),tourne_(y,.10,1.,.10)); return bras(p,P,'r',w-Rm@A(.02,-.300,-.760)*k,Rm,tourne_(y,1,.15,-.75))
def descend(T1=1.75):
    """il descend du bus : un pied sur la marche, un pied sur le trottoir, puis l'autre"""
    import bus as BU; p=P_('recruteur'); sol,tr_=BU.SOL,BU.TR; y=.42; k=K_(p)
    x0=7.15; lx=tj(x0,(.0,T1,x0+.55)); ly=tj(21.15,(.0,.85,18.95),(.80,T1+.1,17.35)); lz=tj(sol,(.18,.88,tr_)); loc=(lx,ly,lz)
    duck=tj(.62,(.55,1.25,0.)); P=dict(hip=(0,-.05,tj(-.55,(.25,.70,-.22),(.70,1.15,-.34),(1.15,T1+.25,-.05))),hipr=(.04+.10*duck,.03,0),chest=(-.02+.42*duck,-.03,.05),head=(-.04-.12*duck,.04,.10))
    P=pieds_(p,P,loc,y,((6.72,21.35,sol,.20),(.86,T1,(7.15,17.95,tr_,.18),.75)),((7.65,20.95,sol,.52),(.05,.78,(8.05,17.50,tr_,.55),.55)))
    return p,P,loc
def b_bus():
    """0 à 4,2 s : il descend du bus, s'arrête, tire sur sa cravate"""
    p,P,loc=descend(); ref=dict(P,loc=loc,yaw=.42)
    def prep(p,P):
        PC_[0]=p; cl=solve(p,ref,'l','carnet',carnet_l); cr=solve(p,ref,'r','cravate',cravate_r); d=tj(0.,(2.55,2.80,-.20),(2.80,3.02,0.),(3.10,3.32,-.20),(3.32,3.6,0.)); cr=dict(cr,h=(cr['h'][0],cr['h'][1],cr['h'][2]+d)); P=bras_(P,'l',cl); return bras_(P,'r','bas',(1.55,2.40,cr,(.75,-1.35,-2.2),(.35,-1.65,-1.2)))
    h=P['head']; P['head']=(h[0]+tj(0.,(2.45,2.85,-.16),(3.35,3.75,0.)),h[1],h[2]+tj(0.,(1.7,2.2,.16),(2.6,3.0,-.10))); P=dict(P); y=P.pop('yaw'); met2('recruteur',dict(P,yaw=y),[LOUCHE()],*loc,prep=prep,clins=())
    G['bus']=VC.objets([o for o in bpy.data.objects if o.name.split('.')[0] in('battant','marche','poteaua','bordure','panneau','portem','montant')]); s.lights((7,18,8),(-.45,.9),1.05); s.r1.data.energy=E0[0]*.30; s.r2.data.energy=E0[1]*.45; return dict(cam=(18.9,-4.,6.6),to=(7.45,18.6,8.6),lens=36.5,trait=.42,scene='nuit',bouge=['recruteur'],halos=[((x,61,17.8),6,.5,'#ffd98a') for x in(-30,30,58)])
if 'E0' not in globals(): E0=(s.r1.data.energy,s.r2.data.energy)
def b_cherche():
    """4,2 à 7,8 s : main en visière, il cherche ; « il connaît même pas Footzone, miskine » : il hausse les épaules"""
    global T_
    p=P_('recruteur'); t=T_; T_=9.; p,P,loc=descend(); T_=t; ref=dict(P,loc=loc,yaw=.42); P=dict(P); P['chest']=tj((.02,-.03,.05),(.05,.55,(.10,-.02,.16)),(.55,1.25,(.10,-.02,-.16)),(1.35,1.85,(.0,-.03,.05)),(2.65,3.0,(-.05,.0,.08))); P['head']=tj((-.04,.04,.10),(.05,.50,(.0,.03,.50)),(.60,1.30,(.0,.0,-.42)),(1.40,1.85,(.02,.03,.12)),(1.95,2.30,(.05,.03,.12)),(2.65,3.0,(-.02,.16,.14))); P['epaules']=tj(0.,(2.65,2.95,.22),(3.2,3.6,.05))
    def prep(p,P):
        PC_[0]=p; cl=solve(p,ref,'l','carnet',carnet_l); P=bras_(P,'l',cl); return bras_(P,'r','bas',(-.30,.30,'front',(.80,-1.6,-1.4)),(1.35,1.90,_b('bas',h=(.70,-.75,-2.75)),(.80,-1.6,-1.0)),(2.55,3.0,'paume'))
    met2('recruteur',P,[LOUCHE(),(2.60,2.90,dict(LOUCHE(),bo=.05,bi=.03))],*loc,prep=prep); s.lights((7,18,8),(-.45,.9),1.05); s.r1.data.energy=E0[0]*.30; s.r2.data.energy=E0[1]*.45; return dict(cam=(18.9,-4.,8.4),to=(8.35,17.4,9.0),lens=56,trait=.42,scene='nuit',bouge=['recruteur'],halos=[((x,61,17.8),6,.5,'#ffd98a') for x in(-30,30,58)])
