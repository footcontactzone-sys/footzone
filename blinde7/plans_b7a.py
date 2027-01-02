# « 1 degré », plans ANIMÉS (1/01, 13 h : « go » de Kilyan pour 2, 5 et 7). City : a_gardien, a_fin. 24 dessins par seconde, caméra fixe. À charger après plans_b7.py, plans_couv.py, plans_b7b.py
import parle
if 'V7_' not in globals(): V7_={}
def voix7(k,a,b,t0):
    """la voix du gardien, de a à b dans blinde-7-toutes.mp3 ; le plan commence à la seconde t0 du son"""
    if k not in V7_: V7_[k]=parle.Voix(ICI_S+'/../blinde7/voix/blinde-7-toutes.mp3',mots=json.load(open(ICI_S+'/../blinde7/voix/mots.json')),a=a,b=b,debut=a-t0); print('VOIX',k,V7_[k].controle(),flush=True)
    return V7_[k]
def frisson(t,f=6.3,ph=0.):
    """tremblement de froid : petit, rapide, jamais régulier, par vagues"""
    return math.sin(2*math.pi*f*t+ph)*(.55+.45*math.sin(2*math.pi*.61*t+ph*1.7))*.72+.28*math.sin(2*math.pi*f*1.37*t+ph*2.3)
def plus(a,b): return tuple(float(x)+float(y) for x,y in zip(a,b))
def a_gardien():
    """6,15 à 9,25 s : « Je plonge pas, moi. Si je tombe, je casse. » : il grelotte, fait non de la tête, puis regarde ses gants et nous"""
    enseigne(0); cage(0); p=P_('sofiane',**froid.SOFIANE); X0,Y0=.0,49.
    if isinstance(p,Faux): return dict(cam=(X0+.1,Y0-13.,9.3),to=(X0+.1,Y0,8.75),lens=29,lumiere=LUD)
    V=voix7('gardien',6.25,9.25,6.15); f=frisson(T_); f2=frisson(T_,5.7,1.9); non=bat(.20,1.05,2.3)
    hd=tj((.0,.02,.06),(.05,.40,(-.04,.0,.02)),(1.25,1.60,(.10,.05,-.06)),(1.95,2.35,(-.03,-.06,.08))); P=dict(DEB,yaw=.10,chest=plus((.14,.0,-.03),(.010*f,.007*f2,.014*f2)),epaules=.34+.045*f+tj(0.,(1.9,2.25,.10),(2.6,2.95,.0)),regard=tj((0.,-.02),(1.25,1.45,(.05,-.55)),(1.90,2.05,(0.,.0))),**SERRE)
    if T_<0: hd=tuple(float(x) for x in np.array(hd,float)+np.array(tj((.10,.03,.34),(-1.95,-1.55,(.06,-.05,-.40)),(-1.05,-.70,(.12,.0,.0)),(-.35,-.05,(0.,0.,0.))),float))          # avant sa phrase (voix de Mehdi) : il regarde à gauche, à droite, puis nous
    P['head']=plus(hd,(.012*f,.010*f2,.15*non+.010*f2)); fr=.07*math.sin(2*math.pi*1.55*T_); P['handr']=plus(P['handr'],(fr,.0,.018*f)); P['handl']=plus(P['handl'],(-fr,.0,.018*f2))
    from persos import melange; e=expr('sofiane',p,PARLE); u=doux((T_-1.80)/.30); e=melange(e,expr('sofiane',p,dict(PARLE,es=1.10,lu=-.04,bi=.15,ba=-.38)),u) if u>0 else e
    g=P.pop('regard'); d=V.parle(T_,dict(e),21,.8,fort=((8.69-6.15,9.06-6.15,1.25),)); P=parle.pose(P,d); q=P.pop('face'); q['gx']=q.get('gx',0.)+g[0]; q['gz']=q.get('gz',0.)+g[1]
    if T_<0: q.update(mo=0.,teeth=1,lie=.6,gx=tj((.30),(-1.95,-1.70,-.34),(-1.05,-.85,0.)),gz=0.)
    elif q.get('mo',0.)<.04: q.update(mo=max(q.get('mo',0.),.034+.012*abs(f)),teeth=2,grin=.30,lie=0.)          # entre les mots : il claque des dents
    p=met('sofiane',P,q,X0,Y0); soigne('sofiane'); lum(X0,Y0-1,9,.9); lumiere_froide(); visage(X0,Y0-1.2,9.2,KV_); return dict(cam=(X0+.1,Y0-13.,9.3),to=(X0+.1,Y0,8.75),lens=29,trait=.5,trames=1.,grain=.8,petit=.2,bouge=['sofiane'],lumiere=LUD,glace=glace_sofiane(p))
def a_fin():
    """25,62 à 29,62 s : en boule, il grelotte pendant « Footzone point app » (bouche fermée), lève la tête : « Fermez la cage, y'a un courant d'air. », puis il tient la pose (couverture)"""
    enseigne(0); cage(1); X0,Y0=CX_-.1,51.6; p=P_('sofiane',**froid.SOFIANE); cam=dict(cam=(CX_,Y0-26.,9.8),to=(CX_,Y0,6.3),lens=33,lumiere=LUD)
    if isinstance(p,Faux): return cam
    V=voix7('fin',26.98,29.1,25.62); calme=1-.75*float(doux((T_-3.45)/.35)); f=frisson(T_,6.1,.7)*calme; f2=frisson(T_,5.6,2.4)*calme; P=dict(BOULE); P['chest']=plus(tj(P['chest'],(.05,.50,(.84,.0,.02)),(1.05,1.42,P['chest'])),(.010*f,.008*f2,.012*f2)); P['head']=plus(tj(P['head'],(.05,.50,(-.36,-.04,-.05)),(1.05,1.42,(-.68,.05,.06)),(2.25,2.60,(-.64,.0,-.06)),(3.15,3.50,P['head'])),(.012*f,.010*f2,.012*f2)); P['epaules']=.30+.040*f
    from persos import melange; e=expr('sofiane',p,PARLE); g=tj((0.,-.25),(1.05,1.25,(0.,.05)))
    d=V.parle(T_,dict(e),33,.7); P=parle.pose(P,d); q=P.pop('face'); q['gx']=q.get('gx',0.)+g[0]; q['gz']=q.get('gz',0.)+g[1]
    if T_>3.2: q['clin']=0.; q['gx']=q['gz']=0.          # jamais d'yeux fermés sur la dernière image
    if q.get('mo',0.)<.04 and (T_<1.2 or T_>3.3): q.update(mo=.0 if T_<1.2 else .040,teeth=1 if T_<1.2 else 2,lie=.7 if T_<1.2 else 0.)          # Mehdi parle : bouche fermée ; à la fin : dents serrées
    p=met('sofiane',P,q,X0,Y0); soigne('sofiane'); lum(X0,Y0-4,8,.9); lumiere_froide(); visage(X0,Y0-1.4,4.3,KV_)
    return dict(cam,ombres_sol=ombres([(X0,Y0+.3,2.7,2.0,0.),(X0,Y0-1.3,1.9,1.3,0.)]+ombres_debout('sofiane',1.45)),trait=.36,trames=.8,bouge=['sofiane'],glace=glace_sofiane(p))

def a_gard0():
    """3,75 à 6,15 s : « Le gardien, il joue en doudoune. » : même cadre que a_gardien, juste avant ; bouche fermée"""
    global T_; t=T_; T_=t-2.40
    try: return a_gardien()
    finally: T_=t
DEBA=dict(T0=26.6,n=146,fps=120)
def ralenti(T):
    """instant de la chorégraphie : la 1re image validée au ralenti, puis Karim accélère et sort ; Nassim reste planté"""
    t=26.6; n=max(1,int(round(T*240))); ss_=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1.,max(0.,(x-a)/(b-a))))
    for i in range(n if T>0 else 0): u=i/240; v=2.2+9.4*ss_(.50,.95,u); v=v+(2.6-v)*ss_(33.2,35.2,t); t+=v/240
    return min(t,41.)
def a_debut():
    """0 à 3,75 s : « Wesh, il fait un degré. Et le city, il est blindé, frère. » : Karim passe Nassim (passement de jambes, crochet), le gardien grelotte au fond"""
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0]=='bonnet']; enseigne(0); cage(0); a,b,ba,cl=dribble('karim','nassim',**DEBA); t=ralenti(T_); pose_droit('karim',a,t,cl,R1.RI if t>25.5 else None); TETE_['nassim']=tj((0.,0.,0.),(2.05,2.50,(-.04,.0,.75)),(2.85,3.15,(.16,.10,.70))); pose_droit('nassim',b,t,cl,None,0.); s.E.ball.matrix_world=ba.mat(float(min(cl,key=lambda v:abs(v-t)))); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64)
    f=frisson(T_,5.9); P_('sofiane',**froid.SOFIANE); met('sofiane',dict(DEB,yaw=.05,chest=(.12+.02*f,.0,-.03),epaules=.34+.06*f,**SERRE),GEL,GX_,39.); lum(0,-6,7); lumiere_froide(); visage(0,-900,0,0.); return dict(cam=(1.70,-41.,8.4),to=(1.70,-9.,7.35),lens=37.5,trait=.36,bouge=['karim','nassim','sofiane','ballon'],lumiere=LUD)
def a_claq():
    """9,25 à 11 s : il tape deux fois la claquette au sol, sur « claquettes » et « chaussettes »"""
    enseigne(0); fins(''); sans_claquettes_glace(); p=P_('yanis',**CLAQ); X0,Y0=.0,0.; q=tj(-.36,(.55,.80,-.46),(.86,.98,-.06),(1.05,1.20,-.44),(1.24,1.34,-.06),(1.42,1.66,-.36)); P=dict(DEB,yaw=-.42,hip=(-.10+.012*math.sin(2.1*T_),-.15,-.50),chest=(-.10,.02,.04),**PIEDS_Y); P['footl']=(-.80,.15,0,0,-.35); P['footr']=(.66,-1.80,.02,q,.30)
    met('yanis',P,FIERT2,X0,Y0); lum(X0,Y0-2,3,.9); lumiere_froide(); return dict(ombres_sol=ombres(ombres_debout('yanis',1.2)),cam=(X0+.55,Y0-9.8,2.0),to=(X0-.10,Y0-.8,1.85),lens=46,trait=.46,trames=.8,bouge=['yanis'],lumiere=LUD)
def yan_(P,face):
    from mouvements import attente_bras_croises as ABC; p=P_('yanis',**CLAQ); P.update({k:v for k,v in ABC.croises(p).items() if k[:3] in('han','elb','mai')}); met('yanis',P,face,0.,0.); soigne('yanis'); lisse_flancs(p); lum(0.,-2,8,.9); lumiere_froide()
    return dict(cam=(.35,-11.5,8.0),to=(.02,0.,9.0),lens=36,trait=.46,trames=.8,petit=.2,bouge=['yanis'],lumiere=(-.70,.80,.40))
YNEZ=dict(CLAQ,accessoires=CLAQ['accessoires']+[('nez_relief',-.395,.95,.33,float(__import__('os').environ.get('NEZ7','1.15')),1.15,1.,1.15)])          # nez visible de face (règle de Kilyan, 1/01, 17 h 49 ; demandé ici le 2/01)
def a_yanis():
    """11 à 12,62 s : « C'est des crampons d'hiver. », très fier"""
    enseigne(0); fins(''); sans_claquettes_glace(); p=P_('yanis',**YNEZ)
    if isinstance(p,Faux): return dict(cam=(.35,-11.5,8.0),to=(.02,0.,9.0),lens=36,lumiere=LUD)
    V=voix7('yanis',11.06,12.60,11.0); r=.012*math.sin(2*math.pi*.42*T_); P=dict(DEB,yaw=-.02,hip=(-.10,.0,-.10),chest=(-.10-r,.03,-.03),head=tj((-.04,-.03,.02),(.10,.45,(-.15,-.09,-.03)),(.80,1.02,(-.09,-.05,.03)),(1.18,1.48,(-.17,-.10,-.05))),epaules=.10+2*r)
    d=V.parle(T_,dict(expr('yanis',p,FIERT2)),12,.8); P=parle.pose(P,d); q=P.pop('face'); q['gz']=q.get('gz',0.)-.16; return yan_(P,q)
def a_yanis2():
    """23,45 à 25,62 s : « Envoie ça au pote qui joue même quand il gèle. » : il hoche la tête, lève un sourcil, puis un frisson le trahit ; bouche fermée"""
    enseigne(0); fins(''); sans_claquettes_glace(); p=P_('yanis',**YNEZ)
    if isinstance(p,Faux): return dict(cam=(.35,-11.5,8.0),to=(.02,0.,9.0),lens=36,lumiere=LUD)
    k=float(doux((T_-1.38)/.15)*(1-doux((T_-1.95)/.20))); f=frisson(T_,7.3)*k; e=dict(expr('yanis',p,FIERT2)); e['gz']=e.get('gz',0.)-.12; w=float(doux((T_-.80)/.09)*(1-doux((T_-1.12)/.12))); e['br']=e.get('br',0.)+.13*w; e['ll']=e.get('ll',0.)+.10*w; e['bi']=e.get('bi',0.)+.10*k; e['ba']=e.get('ba',0.)-.22*k
    P=dict(DEB,yaw=-.02,hip=(-.10,.0,-.10),chest=(-.10+.012*f,.03,-.03+.014*f),head=plus(tj((-.13,-.09,-.03),(.12,.36,(.02,-.06,.0)),(.36,.62,(-.14,-.09,-.03)),(.76,.98,(-.06,.10,.06)),(1.15,1.38,(-.12,-.06,-.02))),(.010*f,.010*f,.012*f)),epaules=.10+.10*k+.05*f); return yan_(P,e)
def bez(a,b,c,u): a,b,c=[np.array(v,float) for v in(a,b,c)]; return a*(1-u)**2+2*b*u*(1-u)+c*u*u
M_PIED=(.45,-4.45,.42); J_PIED=(2.75,1.15,.42)
def duo(am,aj,c,r,em,ej,jl,jr):
    """Moussa et Jordan, même cadre que l'image 4"""
    enseigne(0); fins(''); s.ball((0,-900,0),(0,0,0))
    def pa(p,P): PC_[0]=p; P=bras_(P,'l',_b('bas',h=(1.25,-1.10,-2.05),e=(.8,.7,-.3),d=(.45,-.6,-.6))); return bras_(P,'r',_b('bas',h=(1.15,.75,-2.35),e=(.9,.5,-.2),d=(.5,.3,-.8)))
    def pb(p,P): PC_[0]=p; P=bras_(P,'l',jl); return bras_(P,'r',jr)
    met('moussa',dict(DEB,**am),em,-1.95,-3.2,prep=pa); met('jordan',dict(DEB,**aj),ej,3.7,3.4,prep=pb); bonnet(tuple(c),r,.75); G['ballon']=VC.boule(tuple(c),.64); lum(0,-3,7,.95); lumiere_froide()
    return dict(ombres_sol=ombres(ombres_debout('moussa',1.2)+ombres_debout('jordan',1.2)+[(c[0],c[1],.7*max(.5,1-c[2]/9),.45*max(.5,1-c[2]/9),0.)]),cam=(.55,-24.6,4.6),to=(.55,0.,8.0),lens=25,trait=.38,trames=.8,bouge=['moussa','jordan','ballon'],lumiere=LUD)
JB=dict(yaw=-.62,epaules=.14,footl=(-.95,.05,0,0,-.35),kneel=(-.5,-1,0),kneer=(.5,-1,0)); MB=dict(yaw=.95,epaules=.10,footl=(-.50,.15,0,0,-.30),kneel=(-.25,-1,0),kneer=(.45,-1,.3))
def a_bonnet():
    """12,62 à 14,85 s : « Et eux, ils font des passes avec un bonnet. » : Moussa enroule sa passe devant nous, Jordan contrôle"""
    u=lim0((T_-.50)/1.00); u=u*(1.12-.12*u); c=np.array(M_PIED) if T_<.50 else bez(M_PIED,(3.0,-12.2,3.6),J_PIED,u); rot=(.35+5.2*u,.55-.55*u,.3+5.6*u)
    am=dict(MB,hip=(0,.05,tj(-.10,(.05,.40,-.30),(.80,1.25,-.12))),hipr=(.0,-.10,tj(-.10,(.28,.56,.12),(.85,1.3,0.))),chest=tj((.16,-.02,.18),(.28,.58,(.08,-.06,-.26)),(.90,1.35,(.06,.0,-.05))),head=tj((.34,.0,.02),(.52,.85,(.10,.0,-.06)),(1.45,1.75,(-.02,.03,-.02))),footr=tj((.45,.55,.10,.20,.45),(.04,.26,(.40,1.15,.62,.62,.70)),(.27,.50,(.34,-1.15,.16,-.05,1.0)),(.50,.68,(.30,-2.25,.55,-.22,1.0)),(.84,1.22,(.60,-.35,0.,0.,.45))),regard=(.25,-.30))
    aj=dict(JB,hip=(0,.15,tj(-.55,(.9,1.35,-.34),(1.55,1.85,-.50))),chest=tj((.24,.0,.05),(1.0,1.4,(.16,.0,-.05)),(1.60,1.95,(.10,.0,.02))),head=tj((.08,.0,.05),(.75,1.35,(.30,.0,.02)),(1.70,2.0,(.06,.04,-.02))),footr=tj((.95,-.15,0,0,.35),(.95,1.38,(.62,-1.15,.34,-.20,.80)),(1.45,1.62,(.62,-.95,.24,-.10,.80)),(1.78,2.10,(.80,-.55,0.,0.,.5))),regard=(-.2,-.35))
    w=.10*math.sin(2*math.pi*1.6*T_)*(1-float(doux((T_-.8)/.4))); z=float(doux((T_-.85)/.45)); H=np.array((1.30,-.95,.50))*(1-z)+np.array((1.45,-.75,-1.20))*z; D=np.array(MAINJ[0][1])*(1-z)+np.array((.75,-.45,.10))*z; X=np.array(MAINJ[0][2])*(1-z)+np.array((.35,-.55,.75))*z
    return duo(am,aj,c,rot,R1.RI,R1.RI,'paume',_b('coucou',h=(float(H[0])+w,float(H[1]),float(H[2])),e=(1.,.35,-.7),d=tuple(D+np.array((w,0,0))),x=tuple(X),m=MAINJ[0][0]))
def a_bonnet2():
    """17,90 à 20,35 s : (silence) Jordan la remet, le bonnet vient rouler devant nous et s'arrête sur « Même le bonnet, il a plus joué que toi »"""
    FIN_=(1.00,-4.3,.50); u=lim0((T_-.34)/.62); v=lim0((T_-.96)/.55); c=np.array(J_PIED) if T_<.34 else bez(J_PIED,(3.0,-1.2,4.4),(1.55,-3.2,.50),u) if v<=0 else np.array((1.55,-3.2,.50))*(1-doux(v))+np.array(FIN_)*doux(v)+np.array((0,0,.55*abs(math.sin(math.pi*min(1.,v*1.25)))*(1-v)**1.3)); a=6.283*(1-float(doux(u)))+ (0. if v>0 else 0.); ba_=.22*math.exp(-3.2*max(0.,T_-1.30))*math.sin(9*(T_-1.30)) if T_>1.30 else 0.; rot=(.16+a+1.1*float(1-doux(v))*(u>=1)+ba_ if T_>=.34 else .3+6.283,.14+.5*(1-float(doux(v))),.25+1.4*(1-float(doux(v))))
    am=dict(MB,hip=(0,.05,-.20),chest=tj((.08,.0,-.10),(.40,.9,(.16,.0,-.10))),head=tj((.02,.0,.02),(.34,.92,(.26,.0,.42)),(1.75,2.05,(.10,.05,.40))),footr=(.60,-.35,0.,0.,.45),regard=(-.1,-.35))
    aj=dict(JB,hip=(0,.15,-.34),chest=tj((.14,.0,.14),(.14,.40,(.06,.0,-.22)),(.80,1.2,(.14,.0,.0))),head=tj((.30,.0,.02),(.42,.85,(.16,.0,.05)),(1.70,2.0,(.02,-.05,.05))),footr=tj((.80,.50,.35,.45,.5),(.02,.16,(.75,.85,.52,.58,.5)),(.17,.34,(.66,-1.00,.18,-.05,.85)),(.34,.52,(.60,-1.95,.50,-.20,.85)),(.68,1.05,(.80,-.45,0.,0.,.5))),regard=(.1,-.35))
    return duo(am,aj,c,rot,R1.RI,R1.RI,'paume','paume')
lim0=lambda v:float(np.clip(v,0,1))
