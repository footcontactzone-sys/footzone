# LES GESTES (28/12) : un seul geste clair par phrase, départ et arrêt en douceur, puis respiration et clignements. T_ : secondes depuis le début du plan.
LOUCHE=lambda:R1.R_().LOUCHE
def carnet_l(W=(-1.25,-1.15,6.05),d=(.62,-.70,.10),pa=(-.05,-.62,.80)):
    def f(p,P):
        if not hasattr(p,'carnet_'): P=tient_carnet(p,P,'l',W,d,pa,(-1,.45,-.6)); p.carnet_=1; MP.ajoute(p,'sachet',(1,)); return P
        y=P['yaw']; P['mainl']='porte'; return bras(p,P,'l',A(*P['loc'])+tourne_(y,*W)*K_(p)[0],MP.oriente(tourne_(y,*d),tourne_(y,*pa)),tourne_(y,-1,.45,-.6))
    return f
def cravate_r(p,P):
    MP.ajoute(p,'sachet',(1,)); y=P['yaw']; P['mainr']='sachet'; p.pose(dict(P,face={})); C=np.array(p.B['chest']); k=K_(p)[0]; l=A(*P['loc']); w=l+((C@np.r_[.0,-.88,7.62,1])[:3]-l)*k; Rm=MP.oriente(tourne_(y,-.80,-.12,.58),tourne_(y,.10,1.,.10)); return bras(p,P,'r',w-Rm@A(.02,-.300,-.760)*k,Rm,tourne_(y,1,.15,-.75))
# --- recruteur : devant le snack
if 'ENS' not in globals(): ENS=[]
def enseigne(on):
    if not ENS:
        s.ball((0,-900,0)); m=None
        for o in list(bpy.data.objects):
            if o.name.split('.')[0]=='ens' and o.data.vertices[0].co.y>0: m=o.data.materials[0]; ENS.append((o,1))
        for o in list(bpy.data.objects):          # rien devant l'enseigne
            n=o.name.split('.')[0]; X=[v.co for v in o.data.vertices] if o.type=='MESH' else [q.co for w in o.data.splines for q in w.points] if o.type=='CURVE' else []
            if n in('mat','matp','proj','lampe','lamp','lampadaire','boule','globe') and X and min(a[1] for a in X)>50 and min(a[0] for a in X)<-8 and max(a[0] for a in X)>-60: ENS.append((o,1))
        w,h=8.0,2.7; cx,cy,z0=-25.4,71.,19.2; av=set(bpy.data.objects); boxo('enscadre',(cx,cy+.35,z0+h/2),(2*w+.7,.5,h+.6),B.mat('enscadre','#2a1230',rough=.6),120); quad('ens',[(cx-w,cy,z0),(cx+w,cy,z0),(cx+w,cy,z0+h),(cx-w,cy,z0+h)],m,121); tube([([(cx+x,cy+.4,14),(cx+x,cy+.4,z0+.2)],.22) for x in(-w*.7,0,w*.7)],1,B.mat('enspied','#2a1230',rough=.6),'enspied',120,2)
        ENS.extend((o,0) for o in bpy.data.objects if o not in av)
    for o,k in ENS: o.hide_render=bool(on)==bool(k)
SNA=dict(yaw=1.05,hip=(0,-.10,-.10),hipr=(.03,.03,0),chest=(.05,-.02,.0),head=(-.02,.04,-.20),footl=(-.55,.45,0,0,-.26),footr=(.50,-.75,0,0,.10)); SNX=(-15.2,45.,0.)
def r_cost():
    """7,8 à 10,7 s : costume trop grand (il regarde sa manche), lunettes noires (menton levé), il fait nuit (il avance à tâtons)"""
    enseigne(1); P=dict(SNA,yaw=.72); ref=dict(P,loc=SNX); P['head']=tj((-.02,.02,-.10),(.05,.40,(.34,-.04,.34)),(.92,1.25,(-.24,.0,-.06)),(1.75,2.05,(.02,.0,.10)),(2.05,2.45,(.02,.05,-.35)),(2.45,2.9,(.02,-.05,.25))); P['chest']=tj((.0,-.02,.0),(.05,.45,(.10,-.03,.14)),(.92,1.3,(-.07,-.02,.0)),(1.75,2.15,(.16,-.02,.10)),(2.15,2.6,(.16,-.02,-.14))); d=.0
    met3('recruteur',P,[LOUCHE()],*SNX,L=lambda p,P:(solve(p,ref,'l','carnet',carnet_l()),),R=('bas',(.0,.42,'devant'),(.42,.66,_b('devant',h=(.62,-1.95,-.70))),(.66,.86,'devant'),(.95,1.35,'bas'),(1.70,2.10,'tatonne'),(2.10,2.50,_b('tatonne',h=(-.35,-2.70,-.55))),(2.50,2.90,_b('tatonne',h=(.75,-2.65,-.60))))); lum(-14.5,45,8,.85); return dict(cam=(-6.,26.5,7.4),to=(-14.2,45.4,8.5),lens=46,trait=.45,bouge=['recruteur'],halos=[])
def r_snack():
    """10,7 à 12,5 s : « son bureau ? » il se tourne vers nous ; « le snack » : le bras part vers l'enseigne"""
    enseigne(1); P=dict(SNA); ref=dict(P,loc=SNX,chest=(.16,-.02,-.06)); P['head']=tj((-.02,.10,-.55),(.62,1.05,(-.12,.09,-.30)),(1.05,1.05+1e-3,(-.12,.09,-.30))); P['chest']=tj((.02,-.02,-.10),(.62,1.08,(.14,-.02,-.02)))
    def tend(p,P):
        MP.ajoute(p,'tendue',(1,)); P['mainr']='tendue'; k=K_(p)[0]; return bras(p,P,'r',A(*P['loc'])+tourne_(1.05,1.62,-2.75,7.0)*k,MP.oriente(tourne_(1.05,.28,-1.,.10),tourne_(1.05,-1.,-.28,.15)),tourne_(1.05,.5,.5,-1))
    met3('recruteur',P,[LOUCHE()],*SNX,L=lambda p,P:(solve(p,ref,'l','carnet',carnet_l()),),R=lambda p,P:('paume',(.0,.3,_b('paume',h=(1.08,-1.25,-1.10))),(.50,.70,_b('bas',h=(.65,-.75,-2.5))),(.66,1.10,solve(p,ref,'r','tendue',tend),(1.0,-1.7,-1.6)))); ballon(-21.5,49.5); lum(-14.5,45,8,.85); return dict(cam=(-6.,26.5,5.6),to=(-13.7,45,6.1),lens=33,trait=.45,bouge=['recruteur'],halos=[])
# --- le dribble : mouvements validés (course, passement, crochet, feinte ratée)
from mouvement import Acteur,points_pied,ballon_au_contact,Ballon,RB
from mouvements import enchainer,course as CO_,passement as PA_,crochet as CR_,feinte_ratee as FE_
class Joueur:
    """un perso de n'importe quelle taille sur les mouvements validés ; tout son trajet est agrandi ou réduit autour du point du dribble C"""
    def __init__(s,p,O_,plan,C): s.p=p; s.a=Acteur(p,O_,plan); s.C=A(*C,0.); g=p.c.get('gabarit',(1,1)); s.k=getattr(p,'k',1.)*g[0]; s.a.P0=s.a.P; s.a.P=s.P; s.a.O=np.array([*O_,0.]); s.O=s.a.O; s.ch=p
    def P(s,t): q=Acteur.P(s.a,t); l=np.array(q['loc']); q['loc']=tuple(s.C+(l-s.C)*s.k); return q
    def simule(s,t0,t1,cl): s.lag=s.a.simule(t0,t1,cl)
if 'DR' not in globals(): DR={}
def dribble(c1,c2,T0,n,fps,C=(0.,22.-31.)):
    """c1 dribble c2 ; T0 : instant de départ dans la chorégraphie (douzièmes de seconde). Le crochet est à 25"""
    k=(c1,c2,T0,n,fps)
    if k not in DR:
        import choreo as CH; p,q=P_(c1),P_(c2); a=Joueur(p,CH.O,CH.MP,C); b=Joueur(q,(CH.O[0]+.45,CH.O[1]),CH.RP,(C[0]+.45,C[1])); T=[]; g=lambda G_:C[0]+(CH.O[0]+G_-C[0])*a.k
        for t,sd,G_,d in((3,-1,0,(0,-1)),(7,1,0,(0,-1)),(11,-1,0,(0,-1)),(14,1,.02,(0,-1)),(25,-1,None,(-.80,-.60)),(28,1,-2.95,(0,-1)),(31,-1,-4.65,(0,-1)),(35,1,-4.55,(0,-1))):
            V=points_pied(p,sd,a.P(t)); an=p.world['a',sd]; p0=(g(G_),an[1]) if G_ is not None else (an[0],an[1]-.55); o,ok=ballon_au_contact(V,p0,d); print('touche',t,ok,flush=True); T.append((float(t),o,{14:1.,11:.25,25:.25,28:.15,31:.2}.get(t,.12)))
        T.insert(0,(-1.,T[0][1]+A(0,5,0),.12)); T.append((41.,T[-1][1]+A(0,-11,0),0)); cl=[T0+i*12/fps for i in range(n)]; [z.simule(T0-4,cl[-1]+.5,cl) for z in(a,b)]; DR[k]=(a,b,Ballon(T),cl)
    return DR[k]
def pose_joueur(c,z,t,cl,ex=None):
    """pose un joueur de la chorégraphie dans la scène"""
    p=P_(c); montre_(p,True); t_=min(cl,key=lambda v:abs(v-t)); q=z.P(t_); q['lag']=z.lag[t_]
    for sd in(-1,1):
        for n_,o in p.hand[sd]: o.hide_render=True
    if ex: q['face']=expr(c,p,ex)
    p.pose(q)
    for o in p.face.parts:
        if any(o.name.split('.')[0].endswith(w) for w in('dh','db','fond')): o.pass_index=IDS[c]*10+1
    G[c]=VC.capture(p); O.append((c,IDS[c],p,q['face']))
MIS=dict(T0=11.,n=62,fps=24)
SOUF=R1.SOUF
def r_misere():
    """12,5 à 15 s : le petit frère passe Karim, Enzo est déjà par terre, Moussa n'en peut plus"""
    enseigne(0); a,b,ba,cl=dribble('petit_frere','karim',**MIS); t=MIS['T0']+T_*12; pose_joueur('petit_frere',a,t,cl,R1.RI if t>25.5 else None); pose_joueur('karim',b,t,cl)
    s.E.ball.matrix_world=ba.mat(float(min(cl,key=lambda v:abs(v-t)))); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64)
    P=dict(yaw=-1.0,hip=(0,.35,-4.72),hipr=(-.32,0,0),chest=(.12,0,-.10),head=tj((-.05,.05,.30),(.9,1.5,(-.05,.05,-.10)),(1.5,2.2,(.10,.05,-.45))),footl=(-.75,-2.5,0,0,-.30),footr=(.80,-3.4,0,-.35,.25),kneel=(-.30,-.25,1.),kneer=(.25,-.35,1.),handl=(-.72,.45,-2.78),handr=(.82,-1.05,.12),elbl=(-1,.6,.1),elbr=(.35,.3,-1),handdl=(-.75,-.45,-.22),handdr=(.75,-.45,-.22),handxl=(0,-.25,-1),handxr=(0,-.25,-1))
    met2('enzo',P,'surprise',11.2,-7.4,prep=mains('posee','ecartee',((-1.,-.40,-.16),(-.10,-.25,-1.)),((.22,-.10,1.),(-.12,-1.,.10))))
    so=math.sin(2*math.pi*T_/.95); P=dict(yaw=-.75,hip=(0,.75,-.85),hipr=(.45,0,0),chest=(.62-.05*so,0,0),head=(-.42+.05*so,.0,-.10),epaules=.05*so,footl=(-.62,.15,0,0,-.20),footr=(.62,-.10,0,0,.20)); met('moussa',P,SOUF,5.2,1.6,prep=genoux)
    lum(0,-8,7); return dict(cam=(-23.5,-25.5,3.4),to=(-.8,-8.5,6.5),lens=36,trait=.36,bouge=['petit_frere','karim','ballon','moussa','enzo'])
def ecrit2(p,P,dx,dz):
    """comme recruteur1.ecrit, mais la pointe avance sur la page"""
    Y_=P['yaw']
    if not hasattr(p,'stylo_'): MP.ajoute(p,'ecrit',(1,)); p.stylo_=MP.objet_feutre(p,'#d8412f',1)
    P=carnet_l((-.62,-1.55,6.30),(.42,-1.,.14),(-.42,-.22,.86))(p,P) if hasattr(p,'carnet_') else tient_carnet(p,P,'l',(-.62,-1.55,6.30),(.42,-1.,.14),(-.42,-.22,.86),(-.45,.6,-1)); p.carnet_=1; pt=p.stylo_; P['mainr']='ecrit'; p.pose(dict(P,face={})); k=K_(p)[0]; H=np.array(next(o for n,o in p.hand[-1] if n=='porte' and 'carnet' in o.name).matrix_world); page=(H@np.r_[A(.03+dx,PL['c'][1]-.040,PL['c'][2]-.02+dz),1])[:3]
    Rm=MP.oriente(tourne_(Y_,-.52,-.52,-.62),tourne_(Y_,-.78,.10,-.55)); but=page.copy(); m=next(o for n,o in p.hand[1] if n=='ecrit' and 'main' in o.name)
    for _ in range(3): P=bras(p,P,'r',but-Rm@pt*k,Rm,tourne_(Y_,1,.35,-.45)); p.pose(dict(P,face={}),False); p.pose(dict(P,face={})); b=(np.array(m.matrix_world)@np.r_[pt,1])[:3]; but=but+page-b
    return P
def r_note():
    """15 à 17 s : il écrit à toute vitesse, lève la tête vers le petit, réécrit"""
    enseigne(0); P=dict(yaw=.62,hipr=(0,.03,0),chest=(.08,-.02,.06),head=tj((.16,.04,.06),(.75,1.02,(-.06,.03,.30)),(1.30,1.58,(.18,.04,.06))),footl=(-.55,.05,0,0,-.30),footr=(.60,-.25,0,0,.36)); w=1-float(np.interp(T_,[.70,.85,1.35,1.5],[0,1,1,0])); u=(T_/.72)%1.
    met2('recruteur',P,dict(LOUCHE(),teeth=0,mo=0.,ol=1.),-1.3,-15.5,prep=lambda p,P:ecrit2(p,P,(-.13+.26*u)*w,(.10-.10*math.floor(T_/.72))*w+.030*math.sin(T_*2*math.pi*5.5)*w)); lum(-1,-15,7,.8); return dict(cam=(2.2,-32.,8.8),to=(-.95,-15.5,8.6),lens=48,trait=.42,bouge=['recruteur'])
PF=dict(DEB,yaw=-.10,footl=(-.50,.05,0,0,-.22),footr=(.52,-.12,0,0,.24))
def r_laisse():
    """19,1 à 20,6 s : « laisse tomber, frère » : il fait non de la tête et envoie balader de la main"""
    enseigne(0); P=dict(PF,chest=tj((.0,.02,.0),(.10,.55,(-.05,.03,-.10))),head=tj((.02,.06,-.05),(.08,.30,(.02,.05,.34)),(.30,.62,(.02,.05,-.40)),(.62,.92,(.02,.05,.28)),(.92,1.25,(.0,.10,-.06))))
    met3('petit_frere',P,['DEFI'],0.,0.,L=('hanche',),R=('hanche',(.05,.42,_b('coucou',h=(.55,-1.45,.05),x=(-.5,-.4,-.6),d=(-.55,-.60,.45)),(1.1,-1.2,-1.0)),(.52,.95,'paume',(1.0,-1.35,-.2))),clins=(.45,)); lum(0,0,6); return dict(cam=(.4,-17.,6.4),to=(.35,0.,6.3),lens=36,trait=.40,bouge=['petit_frere'])
def r_fin2():
    """25 à 29,3 s : « celui qui attend encore l'appel du Real » : le recruteur tend l'oreille, le petit frère se moque"""
    enseigne(0); Y=.42; P=dict(yaw=Y,hip=(0,-.05,-.05),hipr=(.02,.03,0),chest=tj((.02,-.02,-.10),(.10,.7,(.05,-.02,.05)),(1.25,1.75,(.08,.10,.16))),head=tj((-.02,.02,-.42),(.10,.65,(.06,.06,.16)),(1.25,1.75,(.02,.24,.02))),footl=(-.55,.25,0,0,-.26),footr=(.52,-.45,0,0,.20)); ref=dict(P,loc=(-2.15,1.4,0.),chest=(.05,-.02,.05),head=(0,0,0))
    met3('recruteur',P,[LOUCHE(),(1.35,1.65,'surprise')],-2.15,1.4,L=lambda p,P:(solve(p,ref,'l','carnet2',carnet_l((-1.15,-1.25,6.25))),),R=lambda p,P:(solve(p,ref,'r','cravate',cravate_r),(1.05,1.60,'oreille',(.65,-1.35,-.4))))
    S=Mpf.SITU; Q=dict(S,yaw=-.12); h,c=S['head'],S['chest']; Q['head']=tj((h[0]+.14,h[1],h[2]+.30),(.15,.70,(h[0]-.06,h[1]+.05,h[2])),(1.55,1.90,(h[0]-.20,h[1]-.12,h[2]+.05)),(2.05,2.5,(h[0]+.02,h[1]+.05,h[2]-.02))); r=.05*vit_(1.65,2.6,4.); Q['chest']=(c[0]-.03+r,c[1],c[2]); Q['epaules']=abs(r)*1.5; met2('petit_frere',Q,['DEFI',(1.45,1.75,R1.RI)],2.35,-.6,clins=(.95,3.2),ph=.4); y=-.12; k=PP['petit_frere'].k; b=tourne_(y,.52*k,-1.22*k,0); ballon(2.35+b[0],-.6+b[1])
    lum(0,0,7); return dict(cam=(.2,-24.,8.4),to=(.2,0.,7.3),lens=33,trait=.34,bouge=['recruteur','petit_frere'])
