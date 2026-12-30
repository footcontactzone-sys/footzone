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
    enseigne(0); Y=.42; P=dict(yaw=Y,hip=(0,-.05,-.05),hipr=(.02,.03,0),chest=tj((.02,-.02,-.10),(.10,.7,(.05,-.02,.05)),(1.25,1.75,(.06,.08,.10))),head=tj((-.02,.02,-.42),(.10,.65,(.06,.06,.16)),(1.20,1.70,(.02,.20,-.74))),footl=(-.55,.25,0,0,-.26),footr=(.52,-.45,0,0,.20)); ref=dict(P,loc=(-2.15,1.4,0.),chest=(.05,-.02,.05),head=(0,0,0))
    met3('recruteur',P,[LOUCHE()],-2.15,1.4,L=lambda p,P:(solve(p,ref,'l','carnet2',carnet_l((-1.15,-1.25,6.25))),),R=lambda p,P:(solve(p,ref,'r','cravate',cravate_r),(1.05,1.60,'oreille',(.65,-1.35,-.4))))
    S=Mpf.SITU; Q=dict(S,yaw=-.12); h,c=S['head'],S['chest']; Q['head']=tj((h[0]+.14,h[1],h[2]+.30),(.15,.70,(h[0]-.06,h[1]+.05,h[2])),(1.55,1.90,(h[0]-.20,h[1]-.12,h[2]+.05)),(2.05,2.5,(h[0]+.02,h[1]+.05,h[2]-.02))); r=.05*vit_(1.65,2.6,4.); Q['chest']=(c[0]-.03+r,c[1],c[2]); Q['epaules']=abs(r)*1.5; met2('petit_frere',Q,['DEFI',(1.45,1.75,R1.RI)],2.35,-.6,clins=(.95,3.2),ph=.4); y=-.12; k=PP['petit_frere'].k; b=tourne_(y,.52*k,-1.22*k,0); ballon(2.35+b[0],-.6+b[1])
    lum(0,0,7); return dict(cam=(.2,-24.,8.4),to=(.2,0.,7.3),lens=33,trait=.34,bouge=['recruteur','petit_frere'])
# ------------------------------------------------------------------ « La daronne »
COLERE=dict(bi=-.115,bo=.045,ba=-.45,lu=.12,ll=.22,fur=1.,nas=.5,mw=.215,mo=.15,ol=1.15,teeth=1,jaw=.26,cl=-.035,cr=-.035)
TOF=dict(footl=(-.55,.05,0,0,-.24),footr=(.56,-.10,0,0,.26))
def solo(c,T0,n,C=(0.,22.-31.)):
    """la même course avec passement et crochet, sans adversaire"""
    k=(c,None,T0,n)
    if k not in DR:
        import choreo as CH; p=P_(c); a=Joueur(p,CH.O,CH.MP,C); T=[]; g=lambda G_:C[0]+(CH.O[0]+G_-C[0])*a.k
        for t,sd,G_,d in((3,-1,0,(0,-1)),(7,1,0,(0,-1)),(11,-1,0,(0,-1)),(14,1,.02,(0,-1)),(25,-1,None,(-.80,-.60)),(28,1,-2.95,(0,-1)),(31,-1,-4.65,(0,-1)),(35,1,-4.55,(0,-1))):
            V=points_pied(p,sd,a.P(t)); an=p.world['a',sd]; p0=(g(G_),an[1]) if G_ is not None else (an[0],an[1]-.55); o,ok=ballon_au_contact(V,p0,d); T.append((float(t),o,{14:1.,11:.25,25:.25,28:.15,31:.2}.get(t,.12)))
        T.insert(0,(-1.,T[0][1]+A(0,5,0),.12)); T.append((41.,T[-1][1]+A(0,-11,0),0)); cl=[T0+i*.5 for i in range(n)]; a.simule(T0-4,cl[-1]+.5,cl); DR[k]=(a,Ballon(T),cl)
    return DR[k]
def n_joue():
    """2,7 à 4,6 s : il joue encore, tout seul, à fond"""
    enseigne(0); a,ba,cl=solo('nassim',13.,49); t=13.+T_*12; pose_joueur('nassim',a,t,cl,R1.RI if t<17 or t>26 else None); s.E.ball.matrix_world=ba.mat(float(min(cl,key=lambda v:abs(v-t)))); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64)
    lum(0,-8,7); return dict(cam=(-23.5,-25.5,3.6),to=(-.5,-10.8,6.4),lens=29.5,trait=.38,bouge=['nassim','ballon'])
def n_stop():
    """4,6 à 6,9 s : il regarde son poignet (pas de montre), se fige, puis « j'y peux rien »"""
    enseigne(0); Q=dict(yaw=.10,hip=(0,0,-.05),chest=tj((.02,0,.05),(.0,.4,(.10,.0,-.08)),(1.15,1.55,(-.06,.0,.03))),head=tj((-.02,.0,.05),(.05,.45,(.28,.05,-.30)),(.85,1.10,(-.06,.0,.02)),(1.9,2.2,(-.02,.14,.05))),epaules=tj(0.,(1.15,1.5,.22),(1.9,2.3,.04)),**TOF)
    met3('nassim',Q,['content',(.45,.80,'surprise'),(1.25,1.6,STR)],0.,0.,L=('bas',(.0,.45,dict(h=(-.55,-1.45,-.95),e=(1.,.5,-.5),d=(-1,-.25,.25),x=(.10,.30,-1),m='poing')),(1.10,1.55,'paume')),R=('bas',(1.10,1.55,'paume')),clins=(.95,)); ballon(2.6,-.8); lum(0,0,7); return dict(cam=(.3,-18.5,8.2),to=(.2,0.,8.1),lens=33,trait=.40,bouge=['nassim'])
def n_panique():
    """13,2 à 14,5 s : « t'es plus un footballeur » : les mains sur la tête"""
    enseigne(0); Q=dict(yaw=-.10,hip=(0,0,tj(-.05,(.05,.40,-.22))),chest=tj((.02,0,.0),(.05,.45,(-.06,.0,.10)),(.6,1.0,(-.06,.0,-.14))),head=tj((.0,.0,.0),(.05,.40,(-.05,.0,.22)),(.60,.95,(-.05,.0,-.26))),**TOF)
    met3('nassim',Q,[STR,(.05,.35,'surprise')],0.,0.,L=('bas',(.0,.42,'tete',(1.2,-1.1,-.6))),R=('bas',(.04,.46,'tete',(1.2,-1.1,-.6)))); lum(0,0,7); return dict(cam=(-.3,-18.5,8.0),to=(-.1,0.,8.4),lens=33,trait=.40,bouge=['nassim'])
def n_entend():
    """22,1 à 23,8 s : tranquille, le ballon sous le bras ; il entend quelque chose et tourne la tête"""
    enseigne(0); Q=dict(TOF,yaw=-.25,chest=tj((-.03,.02,.05),(.62,1.0,(-.02,.0,-.22)),(1.25,1.5,(-.10,.0,-.10))),head=tj((-.04,.10,.12),(.55,.90,(.0,.0,-.55)),(1.25,1.5,(-.08,.0,-.62))))
    met_b('nassim',Q,['content',(.80,1.10,'surprise')],2.5,.6,L=('bas',(1.15,1.50,_b('coucou',h=(.70,-1.25,-.10)))),clins=(.35,)); lum(0,0,7); return dict(cam=(1.7,-17.5,8.4),to=(1.75,.6,8.3),lens=34,trait=.40,bouge=['nassim','ballon'])
def n_trouve():
    """23,8 à 24,9 s : la daronne déboule, le bras tendu ; il recule"""
    enseigne(0); p=P_('daronne'); S=Mdr.SITU; x=tj(-5.6,(.0,.52,-2.55)); y0=-1.0; ya=.80; f=[ici(p,q,y0,ya,g) for q in(-6.3,-4.4,-2.55) for g in(S['footl'],S['footr'])]; tr_f=lambda v:(*tr(*v[:3]),v[3]+TR[2]); Q=dict(S,yaw=ya); Q=pieds_(p,Q,(x,y0,0.),ya,(f[0],(.0,.22,f[2]),(.30,.52,f[4],.35)),(f[1],(.14,.40,f[5]))); Q['chest']=tj((-.05,.0,.05),(.30,.60,S['chest'])); k=.05*bat(.55,1.2,3.2)
    def prep(p,P):
        PC_[0]=p; sd=1; h=S['handr']; P=bras_(P,'r',_b(dict(h=(.62,-1.25,.35),e=(1.,.3,-.6),d=(-.1,-.6,.8),x=(-.75,.10,-.65),m='ouverte')),(.28,.56,dict(h=(h[0],h[1],h[2]+3.*k),e=S['elbr'],d=S['handdr'],x=S['handxr'],m='ouverte'))); return P
    met2('daronne',Q,[COLERE],x,y0,prep=prep)
    N=dict(DEB,yaw=-.45,hip=(0,tj(0.,(.40,.75,.18)),-.05),chest=tj((-.03,.0,-.10),(.40,.72,(-.24,.0,.04))),head=tj((-.02,.0,-.30),(.40,.72,(.02,.05,-.18)))); met_b('nassim',N,['surprise',(.45,.70,STR)],2.6,.6,L=('bas',(.38,.70,_b('coucou',h=(.70,-1.45,-.05)))))
    lum(0,0,7); return dict(cam=(-.1,-24.5,8.6),to=(.0,0.,7.4),lens=33,trait=.34,bouge=['daronne','nassim','ballon'])
def n_fin():
    """24,9 à 29,3 s : la daronne fait non du doigt ; derrière, Nassim se cache les yeux"""
    enseigne(0); C=Mdr.CORPS; h=C['head']; w=bat(.35,2.0,1.9); Q=dict(C,yaw=-.06,head=tj((h[0],h[1],h[2]),(.30,.60,(h[0]+.03,h[1]+.05,h[2]+.12)))); Q['head']=(Q['head'][0],Q['head'][1]+.03*w,Q['head'][2]+.10*w)
    def prep(p,P): PC_[0]=p; return bras_(P,'r',dict(h=C['handr'],e=C['elbr'],d=C['handdr'],x=C['handxr'],m='demi'),(.0,.40,dict(h=(.62+.12*w,-1.45,.05),e=(1.,.4,-.8),d=(-.05+.45*w,-.30,.95),x=C['handxr'],m='demi')),(2.1,2.55,dict(h=C['handr'],e=C['elbr'],d=C['handdr'],x=C['handxr'],m='demi')))
    met2('daronne',Q,'JUGE',-1.35,-2.6,prep=prep,clins=(1.15,3.1)); met_b('nassim',dict(DEB,yaw=-.25,chest=tj((-.05,.02,0),(.55,.95,(.06,.02,.0))),head=tj((.0,.06,-.10),(.55,.95,(.22,.06,-.05)),(2.2,2.7,(.0,.10,-.12)))),STR,3.0,6.0,L=('bas',(.50,.95,_b('front',h=(-.36,-1.30,1.45),x=(0,1,-.2)),(.95,-1.4,-.6)),(2.15,2.65,'paume')),ph=.3)
    lum(-1,-3,7); return dict(cam=(.0,-21.5,8.4),to=(.10,0.,7.4),lens=33,trait=.36,bouge=['daronne','nassim','ballon'])
# ------------------------------------------------------------------ « Le daron »
DBAS=dict(h=(.72,-.10,-2.85),e=(.8,.8,-.1),d=(.05,-.10,-1),x=(-.9,.30,0),m='relax'); DDOS=dict(h=(.90,.34,-1.98),e=(1,.45,0),d=(-.7,.35,-.45),x=(-.3,-.6,.3),m='poing'); DH=dict(h=(1.02,-.12,-1.92),e=(1,.5,-.1),d=(-.75,-.25,-.45),x=(-.2,-.9,.3),m='poing'); DPI=dict(footl=(-.55,.10,0,0,-.28),footr=(.58,-.20,0,0,.20))
def e_vante():
    """0 à 3,7 s : « à mon époque » (il montre le passé derrière lui), « j'ai failli signer pro » (il signe dans l'air)"""
    enseigne(0); sg=bat(2.35,3.45,2.6); P=dict(yaw=-.10,hip=(0,.05,-.05),hipr=(.04,0,.03),chest=tj((-.02,-.03,.0),(.55,1.0,(-.12,.0,-.12)),(1.55,2.0,(-.08,.0,.06)),(2.2,2.6,(.02,.0,.10))),head=tj((.0,.03,-.05),(.55,1.0,(-.14,.06,-.28)),(1.55,2.0,(-.10,.0,.12)),(2.2,2.6,(.06,.02,.16)),(3.3,3.65,(-.10,-.04,.0))),**DPI)
    met3('daron',P,['content'],.2,0.,L=(DDOS,),R=(DBAS,(.05,.42,_b('montre',h=(.95,-1.75,-.75),d=(-.1,-.9,.4))),(.62,1.05,dict(h=(1.95,-.30,.42),e=(.9,.5,-.7),d=(.80,.05,.60),x=(-.35,.75,.20),m='ouverte'),(1.9,-1.0,-.2)),(1.6,2.05,dict(h=(-.35,-1.48,-.85),e=(1.,.45,-.6),d=(-1,.05,.35),x=(-.05,1,.1),m='tendue'),(1.35,-1.4,-.2)),(2.15,2.45,dict(h=(.45+.42*sg,-1.95,-.30+.13*math.sin(T_*21)*min(1,abs(sg)*2)),e=(.9,.4,-.7),d=(-.25,-.9,.25),x=(-.55,-.1,-.8),m='poing'))),clins=(1.3,3.2)); lum(0,0,7); return dict(cam=(.35,-19.,8.4),to=(.35,0.,7.9),lens=34,trait=.40,bouge=['daron'])
def e_sur():
    """3,7 à 5,2 s : « alors tu l'as mis sur Footzone » : il gonfle le torse, il hoche la tête, sûr de lui"""
    enseigne(0); P=dict(yaw=.12,hip=(0,.05,-.05),chest=tj((.0,.0,.0),(.0,.45,(-.14,.0,.05))),head=tj((-.02,.0,.0),(.0,.40,(-.12,.03,.05))),epaules=tj(0.,(.0,.40,.14),(.6,1.0,.0)),**DPI); P['head']=(P['head'][0]+.08*bat(.42,1.45,1.7),P['head'][1],P['head'][2])
    met3('daron',P,['content'],.2,0.,L=(DBAS,(.0,.45,DH)),R=(DBAS,(.05,.50,DH)),clins=(.55,)); lum(0,0,7); return dict(cam=(.3,-15.5,8.8),to=(.3,0.,9.0),lens=34,trait=.44,petit=.15,bouge=['daron'])
def e_genou():
    """11,5 à 12,2 s : il s'arrête net et attrape son genou ; puis 5,2 à 7 s (à partir de 0,8 s) : plié en deux, il souffle comme un bœuf"""
    enseigne(0); C=Mda.CORPS; u=doux((T_-.05)/.42); so=math.sin(2*math.pi*(T_-.6)/.62)*min(1.,max(0.,(T_-.55)/.3)); mi=lambda a,b:tuple(np.array(a,float)*(1-u)+np.array(b,float)*u); P=dict(C,yaw=.10,hip=mi((0,0,-.05),C['hip']),hipr=mi((0,0,0),C['hipr']),chest=mi((-.05,0,0),C['chest']),head=mi((.0,.0,.05),C['head'])); P['chest']=(P['chest'][0]-.055*so,P['chest'][1],P['chest'][2]); P['head']=(P['head'][0]+.05*so,P['head'][1]+.02*so,P['head'][2]+tj(0.,(1.3,1.7,.22),(2.1,2.5,-.08))); P['epaules']=.07*so
    if u<1: P.pop('vers',None); P=dict(P)
    def prep(p,P):
        PC_[0]=p; ref=dict(C,yaw=.10,loc=P['loc'])
        if u>=1: return P
        cr=('daron','r','genou')
        if cr not in SOL_:
            Q=attrape(p,dict(ref)); p.pose(dict(Q,face={}),False); SOL_[cr]=dict(h=tuple(Q['handr']),e=tuple(Q['elbr']),d=tuple(Q['handdr']),x=tuple(Q['handxr']),m='ouverte') if 'handr' in Q else _b('genou')
        return bras_(P,'r',DBAS,(.05,.47,SOL_[cr],(.9,-1.2,-2.7)))
    met2('daron',P,[R1.EFF,(.02,.22,'AIE')],.0,0.,prep=prep); lum(0,0,6); return dict(cam=(.1,-17.5,8.2),to=(.1,0.,8.0),lens=33,trait=.40,bouge=['daron'])
def e_survet():
    """7 à 8,9 s : « il a sorti le survêt de 98 » : il fait le mannequin, un quart de tour à gauche, à droite, il tire sur son haut"""
    enseigne(0); p=P_('daron'); x,y=.2,0.; ya=tj(.05,(.10,.62,.62),(.95,1.55,-.42)); f=lambda a:[ici(p,x,y,a,DPI[k]) for k in('footl','footr')]; a0,a1,a2=f(.05),f(.62),f(-.42); P=pieds_(p,dict(hip=(0,.03,-.05)),(x,y,0.),ya,(a0[0],(.12,.42,a1[0],.30),(.98,1.28,a2[0],.30)),(a0[1],(.34,.64,a1[1],.30),(1.20,1.52,a2[1],.30))); P['chest']=tj((-.05,.0,.05),(.10,.60,(-.10,-.05,.12)),(.95,1.5,(-.10,.05,-.12))); P['head']=tj((-.04,.0,.0),(.10,.60,(-.10,.05,-.42)),(.95,1.5,(-.10,-.05,.40)))
    met3('daron',P,['content'],x,y,L=(DH,),R=(DH,(.02,.30,_b('paume',h=(1.15,-.85,-1.55))),(.95,1.35,DH)),clins=(.80,)); lum(0,0,7); return dict(cam=(.1,-21.,8.2),to=(.1,0.,7.6),lens=33,trait=.38,bouge=['daron'])
def e_echauf():
    """8,9 à 10,6 s : trente minutes d'échauffement : flexions du buste d'un côté, de l'autre"""
    enseigne(0); v=tj(-1.,(.10,.72,1.),(.95,1.57,-1.)); u=max(0.,v); w=max(0.,-v); up=dict(h=(.55,-.35,2.55),e=(1,.1,.6),d=(-.8,-.1,.55),x=(-.3,-1,-.3),m='ouverte'); hp=dict(h=(.62,-.62,-1.95),e=(1,.45,0),d=(-.7,.35,-.45),x=(-.3,-.6,.3),m='poing')
    P=dict(yaw=.06*v,hip=(.10*v,0,-.12),hipr=(0,.10*v,0),chest=(-.02,.34*v,.0),head=(.0,-.16*v,.02),footl=(-.95,.05,0,0,-.30),footr=(.95,-.05,0,0,.30)); B0=lambda a:(up if a else hp); L=(B0(1),(.08,.70,B0(0),(1.15,-.85,.6)),(.95,1.55,B0(1),(1.15,-.85,.6))); R=(B0(0),(.12,.74,B0(1),(1.15,-.85,.6)),(.93,1.53,B0(0),(1.15,-.85,.6)))
    met3('daron',P,[EX['concentration'],(.3,.6,R1.EFF)],.2,0.,L=L,R=R); lum(0,0,7); return dict(cam=(.1,-23.5,7.8),to=(.1,0.,7.6),lens=33,trait=.36,bouge=['daron'])
def coureur(c,al,n):
    k=(c,al,n)
    if k not in DR: DR[k]=Coureur(P_(c),c,al)
    return DR[k]
def e_sprint():
    """10,6 à 11,5 s : premier sprint : il traverse l'image, à fond"""
    enseigne(0); z=coureur('daron','sprint',1); t=.4+T_*12; q=dict(z.P(t)); q.pop('lag',None); l=np.array(q['loc'])-z.O; ca=-1.02; c_,s_=math.cos(ca),math.sin(ca); q['yaw']=q.get('yaw',0.)+ca; x,y=7.3+c_*l[0]-s_*l[1],4.3+s_*l[0]+c_*l[1]; met('daron',q,R1.EFF,x,y,l[2]); lum(0,0,7); return dict(cam=(.0,-24.,4.8),to=(-.2,0.,6.6),lens=33,trait=.36,bouge=['daron'])
def e_pont():
    """12,2 à 15,1 s : le petit frère pousse le ballon entre les jambes du daron, le contourne et repart avec"""
    enseigne(0); t=T_; bx=tj(-.6,(.30,1.05,-1.05)); by=float(np.interp(t,[0,.30,1.02,1.75],[-5.6,-4.6,1.6,7.2]))
    P=dict(yaw=-.10,hip=(0,.05,-.35),chest=tj((.20,.0,-.05),(.55,.95,(.55,.0,-.02)),(1.30,1.65,(.05,.05,.45)),(1.85,2.35,(.05,-.05,-.40))),head=tj((-.02,.05,.10),(.45,.85,(.34,.05,.02)),(1.30,1.65,(.0,.08,.65)),(1.85,2.35,(.05,-.05,-.55))),footl=(-1.02,.05,0,0,-.35),footr=(1.02,-.05,0,0,.35)); BO=dict(h=(1.35,-.75,-1.95),e=(.6,1,-.3),d=(.4,-.5,-.6),x=(-.6,-.4,.2),m='ouverte')
    met3('daron',P,[EX['concentration'],(.70,.95,'surprise')],-1.0,2.0,L=(BO,(.75,1.15,_b(BO,h=(1.75,-.75,-1.05)))),R=(BO,(.75,1.15,_b(BO,h=(1.75,-.55,-1.05)))))
    z=coureur('petit_frere','trot',1); th=.6+t*12; q=dict(z.P(th)); q.pop('lag',None); l=np.array(q['loc'])-z.O; d=-l[1]                                  # distance parcourue en trottinant
    W=np.array([(-1.2,-9.5),(-.3,-7.4),(2.4,-4.6),(4.0,-.6),(4.1,3.4),(2.6,7.),(-1.,8.6),(-4.4,6.6),(-5.0,3.),(-4.4,-1.),(-2.9,-4.6),(-.8,-7.6),(1.6,-10.),(5.,-11.8),(10.,-13.)]); S_l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W,axis=0),axis=1))]; from scipy.interpolate import PchipInterpolator as PI_; fx,fy=PI_(S_l,W[:,0]),PI_(S_l,W[:,1]); u0=min(S_l[-1]-.3,1.4+d); x,y=float(fx(u0)),float(fy(u0)); dx,dy=float(fx(u0+.2)-fx(u0-.2)),float(fy(u0+.2)-fy(u0-.2)); cap=math.atan2(dx,-dy); q['yaw']=cap; met('petit_frere',q,R1.RI,x+0*l[0],y,l[2])
    if t>1.45: u_=min(S_l[-1]-.05,u0+2.0+.45*math.sin(t*9.4)); ux,uy=float(fx(u_)),float(fy(u_)); g_=doux((t-1.45)/.30); bx,by=bx+(ux-bx)*g_,by+(uy-by)*g_          # il le récupère derrière le daron et repart avec
    r=.64; ballon(bx,by,rot=((by-.6*bx)/r,0.,.3)); lum(0,0,6); return dict(cam=(1.2,-25.,6.4),to=(.4,0.,6.9),lens=33,trait=.34,bouge=['daron','petit_frere','ballon'])
def e_respect():
    """15,1 à 17,6 s : « respect, au moins il est venu » : le petit frère lui tend le poing, le daron tape dedans"""
    enseigne(0); so=math.sin(2*math.pi*T_/.7)*max(0.,1-T_/1.3); P=dict(yaw=.62,hip=(0,.05,-.12),chest=tj((.34,.0,.0),(.55,1.05,(.10,-.02,.06))),head=tj((.10,.0,.10),(.30,.75,(-.02,.0,.16)),(1.6,2.0,(-.08,.06,.10))),**DPI); P['chest']=(P['chest'][0]-.04*so,*P['chest'][1:]); po=lambda h:dict(h=h,e=(.8,.7,-.5),d=(-.15,-1,.10),x=(-.9,.1,-.1),m='poing')
    met3('daron',P,[R1.SOUF,(.7,1.1,'content')],-2.35,.6,L=(DH,),R=(DBAS,(.70,1.18,po((.35,-2.25,-1.45)),(.9,-1.2,-2.2)),(1.60,2.1,DBAS)))
    y=-.75; Q=dict(DEB,yaw=y,chest=tj((.0,.0,.0),(.10,.55,(.06,.0,.05))),head=(-.12,.04,-.02)); met3('petit_frere',Q,['DEFI',(1.1,1.5,R1.RI)],2.45,-.35,L=('bas',(.12,.62,po((.35,-2.25,.10)),(.8,-1.3,-1.4)),(1.60,2.1,'bas')),R=('hanche',),clins=(.9,)); ballon(4.2,-.6); lum(0,0,7); return dict(cam=(-.2,-22.5,8.0),to=(-.2,0.,7.5),lens=33,trait=.36,bouge=['daron','petit_frere'])
def e_fin():
    """23,3 à 28,2 s : « envoie ça à ton daron » : il nous montre le téléphone… « non, en fait, l'envoie pas » : grands gestes, non non non"""
    enseigne(0); w=bat(1.45,2.95,2.3); P=dict(yaw=.18,hip=(0,.05,-.08),chest=tj((.10,.0,.0),(1.20,1.5,(-.08,.0,-.04)),(3.0,3.4,(.0,.02,.0))),head=tj((.0,.02,.05),(.10,.5,(-.06,.05,-.05)),(3.0,3.4,(.0,.06,-.05))),**DPI); P['head']=(P['head'][0],P['head'][1],P['head'][2]+.18*w)
    met3('daron',P,['content',(1.15,1.45,'AIE'),(3.1,3.5,'content')],-1.75,1.2,L=(DBAS,(1.18,1.55,_b('coucou',h=(.85-.55*w,-1.65,-.20))),(3.0,3.5,DH)),R=(DBAS,(.05,.50,_b('montre',h=(.45,-2.25,-.35),d=(.0,-1,.2))),(1.18,1.55,_b('coucou',h=(.85-.55*w,-1.70,-.05))),(3.0,3.5,DBAS)),clins=(.7,3.8))
    S=Mpf.SITU; y=-.16; h,c=S['head'],S['chest']; r=.05*vit_(1.55,2.9,5.); Q=dict(S,yaw=y,head=tj((h[0],h[1],h[2]),(1.35,1.7,(h[0],h[1]+.10,h[2]-.55)),(3.0,3.4,h)),chest=(c[0]-.03+r,c[1],c[2]),epaules=abs(r)*1.4); met2('petit_frere',Q,['DEFI',(1.4,1.75,R1.RI)],2.35,-.8,clins=(.5,3.5),ph=.4); k=PP['petit_frere'].k; b=tourne_(y,.52*k,-1.22*k,0); ballon(2.35+b[0],-.8+b[1]); lum(0,0,7); return dict(cam=(.1,-23.,8.3),to=(.1,0.,7.2),lens=33,trait=.34,bouge=['daron','petit_frere'])
# ------------------------------------------------------------------ « Le tribunal du city »
def t_card():
    """0 à 3,7 s : l'arbitre met la main à la poche, sort le carton, le lève bien haut, et montre la sortie"""
    enseigne(0); TR[:]=VUE_A; S=Mar.SITU; Q=dict(S,yaw=tj(-.02,(1.1,1.6,-.20)),chest=tj((.0,.0,.0),(.5,.95,(.06,.0,.06)),(1.15,1.6,S['chest'])),head=tj((.0,.0,.0),(.5,.95,(.14,.0,.12)),(1.15,1.6,S['head'])),footl=S['footl'],footr=S['footr']); Q['head']=(Q['head'][0],Q['head'][1],Q['head'][2]+.10*bat(2.3,3.7,1.7)); BA=dict(h=(.62,-.05,-3.05),e=(1,.6,0),d=(.05,-.1,-1),x=(-.9,.3,0),m='poing'); PO=dict(h=(.32,-.62,-1.10),e=(1,.55,-.3),d=(-.75,-.1,-.3),x=(-.1,.9,.1),m='poing'); HA=dict(h=S['handr'],e=S['elbr'],d=S['handdr'],x=S['handxr'],m='poing')
    met3('arbitre',Q,['SERIEUX',(1.25,1.5,R1.CRI)],.1,0.,L=(dict(h=(.62,-.05,-3.05),e=(1,.6,0),d=(.05,-.1,-1),x=(-.9,.3,0),m='poing'),(1.75,2.2,dict(h=(1.02,-1.15,-1.40),e=(.5,.6,-1.),d=(1,-.35,-.25),x=(-.1,.15,-1),m='ouverte'))),R=(BA,(.35,.80,PO),(1.12,1.55,HA,(.75,-1.75,.3))),clins=(1.0,2.9)); lum(0,0,8); return dict(cam=(-.1,-24.,8.2),to=(-.1,0.,8.0),lens=33,trait=.38,bouge=['arbitre'])
def t_dispute():
    """3,7 à 8 s : Karim accuse du doigt, Moussa écarte les bras, puis c'est l'inverse"""
    enseigne(0); TR[:]=VUE_A; a=.10*bat(.45,1.55,3.0); b=.10*bat(2.35,3.7,3.0); PT=lambda k:dict(h=(.35,-2.15,-.35+k),e=(.7,.4,-.8),d=(-.05,-1,.10+k),x=(-1,-.05,-.15),m='ouverte'); QU=dict(h=(1.35,-1.0,-1.05),e=(.7,.5,-.8),d=(.7,-.55,.35),x=(.1,-.3,1),m='ouverte')
    K=dict(DEB,yaw=.95,chest=tj((.0,.0,.0),(.05,.42,(.14,.0,-.06)),(1.85,2.25,(-.08,.0,.08)),(3.8,4.2,(.10,.0,-.02))),head=tj((-.02,.03,-.15),(.05,.42,(-.06,.03,-.22)),(1.85,2.25,(-.10,.10,-.10)),(3.8,4.2,(-.06,.03,-.22)))); K['head']=(K['head'][0]+.5*a,*K['head'][1:]); met3('karim',K,[R1.CRI,(1.95,2.25,STR),(3.8,4.1,R1.CRI)],-2.75,.4,L=('bas',(1.85,2.28,QU)),R=(PT(-.6),(.0,.42,PT(a)),(1.85,2.28,dict(QU,h=(1.10,-.78,-1.10))),(3.8,4.2,PT(0))))
    M=dict(DEB,yaw=-.85,chest=tj((-.04,.0,.05),(1.95,2.35,(.14,.0,.06)),(3.8,4.2,(-.04,.0,.05))),head=tj((.0,.04,.12),(1.95,2.35,(-.06,-.03,.22)),(3.8,4.2,(.0,.04,.12)))); M['head']=(M['head'][0]+.5*b,M['head'][1],M['head'][2]+.12*bat(.3,1.7,1.6)); met3('moussa',M,['blase',(.15,.40,STR),(1.95,2.25,R1.CRI)],2.65,1.6,L=(QU,(1.92,2.36,PT(b)),(3.8,4.2,QU)),R=(QU,(1.92,2.36,'hanche'),(3.8,4.2,QU)),ph=.5)
    ballon(.0,-1.6); lum(0,0,7); return dict(cam=(.0,-26.5,8.8),to=(.0,0.,7.6),lens=33,trait=.34,bouge=['karim','moussa'])
ENZ=dict(hip=(0,.35,-4.72),hipr=(-.32,0,0),footl=(-.75,-2.5,0,0,-.30),footr=(.80,-3.4,0,-.35,.25),kneel=(-.30,-.25,1.),kneer=(.25,-.35,1.)); POS=dict(h=(.72,.45,-2.78),e=(1,.6,.1),d=(.75,-.45,-.22),x=(0,-.25,-1),m='posee')
def t_enzo():
    """9,1 à 13,1 s : Enzo par terre : il réclame le penalty (bras levé), dessine l'écran de la vidéo avec ses mains, puis appelle son avocat"""
    enseigne(0); TR[:]=VUE_A; q=T_; HV=lambda x,z:dict(h=(x,-1.75,z),e=(.9,.3,-.6),d=(-.10,-.15,1),x=(-.6,-.7,0),m='relax'); xs=np.interp(q,[2.45,2.62,2.80,2.97,3.14],[-.35,1.05,1.05,.0,-.35]); zs=np.interp(q,[2.45,2.62,2.80,2.97,3.14],[1.15,1.15,.05,.05,.25]); TELE_=dict(h=(.12,-.35,.98),e=(1,.35,-.6),d=(-.15,-.1,1),x=(-.7,-.6,0),m='poing')
    P=dict(ENZ,yaw=.35,chest=tj((.30,.0,-.02),(.0,.40,(.06,.0,-.12)),(1.2,1.5,(.12,.0,-.05)),(2.25,2.5,(.16,.0,.0)),(3.25,3.6,(.05,.0,.10))),head=tj((.20,.05,-.10),(.0,.40,(-.10,.05,-.10)),(1.2,1.5,(.0,.0,-.22)),(2.25,2.5,(.06,.0,-.08)),(3.25,3.6,(-.02,.18,.05))))
    P['head']=(P['head'][0]+.05*bat(.4,1.3,2.6),*P['head'][1:]); a=.10*bat(1.45,2.2,3.)
    met3('enzo',P,['AIE' if 0 else EX.get('aie',R1.EFF),(.12,.36,R1.CRI),(2.25,2.5,'surprise'),(3.2,3.5,EX['concentration'])],-.2,0.,L=(POS,(2.15,2.45,HV(-.35,1.15)),*(((2.45,3.14,HV(-xs*.0-.35 if 0 else float(xs),float(zs))),) if q>2.45 else ()),(3.2,3.6,POS)),R=(_b(POS,h=(.95,-.65,-2.3),m='relax'),(.0,.42,dict(h=(.62,-.55,1.95),e=(.8,.1,-.4),d=(.10,-.25,1),x=(-.1,-1,-.2),m='ouverte')),(1.12,1.48,dict(h=(.45,-2.25,-.10+a),e=(.8,.4,-.7),d=(-.05,-1,.15),x=(-1,-.05,-.15),m='ouverte')),(2.15,2.45,HV(-.35,1.15)),*(((2.45,3.14,HV(float(xs),float(zs))),) if q>2.45 else ()),(3.2,3.6,TELE_)),clins=(1.9,)); ballon(3.4,6.0); lum(0,0,4,.9); return dict(cam=(.3,-17.5,6.0),to=(.3,0.,5.7),lens=33,trait=.38,bouge=['enzo'])
def t_paix():
    """20,9 à 21,7 s : affaire classée : ils se tapent dans la main"""
    enseigne(0); TR[:]=VUE_A; po=lambda k:dict(h=(.30,-1.78,-.45+k),e=(.8,.6,-.6),d=(-.10,-1,.25),x=(-.9,-.1,-.1),m='poing'); z=tj(.0,(.0,.30,1.)); K=dict(DEB,yaw=.95,chest=(.06,.0,-.05),head=(-.04,.06,-.10)); met3('karim',K,['content'],-2.82,.4,L=('bas',),R=('bas',(.0,.34,po(.20),(.8,-1.3,-1.8)),(.62,.95,'bas'))); M=dict(DEB,yaw=-.95,chest=(.06,.0,.05),head=(-.04,-.06,.10)); met3('moussa',M,['content'],2.82,.4,L=('bas',(.0,.34,po(-.28),(.8,-1.3,-1.8)),(.62,.95,'bas')),R=('bas',),ph=.5); ballon(3.6,-1.8); lum(0,0,7); return dict(cam=(.0,-26.5,8.8),to=(.0,0.,7.6),lens=33,trait=.34,bouge=['karim','moussa'])
def t_fin():
    """21,7 à 26 s : « y'avait faute » : Enzo réclame encore, l'arbitre fait non de la main"""
    enseigne(0); TR[:]=VUE_A; w=bat(1.45,2.75,2.3); S=Mar.CORPS; Q=dict(S,yaw=-.34,chest=(-.05,.0,.0),head=tj((.0,.0,.10),(.2,.6,(.10,.02,.16)),(1.3,1.6,(.08,.0,.10)))); Q['head']=(Q['head'][0],Q['head'][1],Q['head'][2]+.16*w); BA=dict(h=(.62,-.05,-3.05),e=(1,.6,0),d=(.05,-.1,-1),x=(-.9,.3,0),m='poing')
    met3('arbitre',Q,['SERIEUX'],1.9,2.4,L=(BA,(1.2,1.6,_b('coucou',h=(.75-.50*w,-1.65,-.55))),(2.85,3.3,BA)),R=(BA,(.1,.55,'hanche')),clins=(.8,3.1))
    a=.12*bat(.35,1.4,2.8); P=dict(ENZ,yaw=.35,chest=tj((.12,.0,-.10),(1.5,1.9,(.20,.0,-.02)),(2.6,3.0,(.10,.0,-.10))),head=tj((-.05,.05,.02),(.0,.4,(-.12,.05,-.05)),(1.5,1.9,(.12,.10,.10)),(2.6,3.0,(-.05,.05,.10)))); met3('enzo',P,[STR,(.1,.4,R1.CRI),(1.5,1.8,STR)],-2.4,-1.6,L=(POS,),R=(dict(h=(.62,-.95,1.35),e=(.8,.1,-.6),d=(.05,-.35,1),x=(-.1,-1,-.2),m='ouverte'),(.0,.35,dict(h=(.62,-.75,1.80+a),e=(.8,.1,-.5),d=(.05,-.3,1),x=(-.1,-1,-.2),m='ouverte')),(1.5,1.95,'paume'),(2.6,3.0,dict(h=(.62,-.95,1.45),e=(.8,.1,-.6),d=(.05,-.35,1),x=(-.1,-1,-.2),m='ouverte')))); lum(0,0,7); return dict(cam=(-.1,-24.5,8.2),to=(-.1,0.,7.3),lens=33,trait=.34,bouge=['arbitre','enzo'])
# ------------------------------------------------------------------ Concours : toute l'équipe ; chacun lève la main quand on le cite
def _groupe(H,saut=None):
    """H : {perso: seconde où il se manifeste}"""
    enseigne(0); TR[:]=VUE_C; y=-.10
    def un_(c,Q,ex,x,y_,ph): 
        t0=H.get(c); Q=dict(Q); h=Q.get('head',(0,0,0)); 
        if t0 is not None: w=bat(t0+.25,t0+1.05,2.6); Q['head']=tj(h,(t0-.05,t0+.35,(h[0]-.08,h[1]+.08,h[2])),(t0+1.1,t0+1.5,h)); R_1=((t0,t0+.36,_b('coucou',h=(.62+.16*w,-1.30,.05),d=(.05+.4*w,-.30,.95)),(1.1,-1.2,-1.0)),(t0+1.05,t0+1.5,'bas',(1.1,-1.1,-1.0))) if c in('mehdi','nassim') else ((t0,t0+.36,_b('leve',h=(.75+.18*w,-.45,1.70),d=(.05+.4*w,-.15,1)),(1.15,-1.15,-.4)),(t0+1.05,t0+1.5,'bas',(1.15,-1.0,-.4)))          # devant, la main reste devant l'épaule : elle ne cache pas les visages de derrière
        else: R_1=()
        met3(c,Q,[ex],x,y_,L=('bas',*(R_1 if c=='daron' else ())) if c!='gerant' else ('hanche',),R=('bas',*(R_1 if c!='daron' else ())),clins=((ph*3)%2+.4,(ph*7)%2+2.3),ph=ph)
    un_('daron',dict(DEB,yaw=.10,chest=(-.05,0,0),head=(-.02,.03,-.05)),'content',-5.7,5.0,.1); un_('gerant',dict(DEB,yaw=-.05,chest=(-.03,0,0)),'content',.1,6.4,.35); un_('ibrahim',dict(DEB,yaw=-.15),'content',5.4,5.0,.55); S=situ('petit_frere',yaw=y); met2('petit_frere',dict(S,yaw=y),'DEFI',.0,-2.2,clins=(1.0,2.8),ph=.7); k=PP['petit_frere'].k; b=(math.cos(y)*.52*k+math.sin(y)*1.22*k,math.sin(y)*.52*k-math.cos(y)*1.22*k); ballon(.0+b[0],-2.2+b[1]); un_('nassim',dict(DEB,yaw=-.20),'content',2.75,-.2,.85); un_('mehdi',dict(DEB,yaw=.20),'content',-3.35,-.2,.2)
    lum(0,0,7); return dict(cam=(.0,-32.,11.4),to=(.0,0.,7.6),lens=31,trait=.32,bouge=['daron','gerant','ibrahim','petit_frere','nassim','mehdi'])
def c_match(): return _groupe(dict(mehdi=.25,nassim=.55,ibrahim=.95))                               # 11,9 à 14,2 s : « tu joues un match au city »
def c_ramene(): return _groupe(dict(mehdi=.68,nassim=1.30,gerant=2.05,daron=3.05,ibrahim=2.45))     # 15,6 à 19,7 s : ton cousin, ton voisin, le gars du snack, même ton daron
def c_clique(): return _groupe(dict(nassim=.45,mehdi=.85,daron=1.2,gerant=1.35,ibrahim=1.5))        # 21,4 à 25,7 s
exec(open(ICI_S+'/gestes_foule.py').read(),globals())
exec(open(ICI_S+'/gestes_fins.py').read(),globals())
