# LES PERSOS PARLENT (31/12, demande de Kilyan) : gros plans des répliques, bouche calée sur la voix par 3d/parle.py. À charger en plus : {"plus":["…/semaine1/gestes_parle.py"],"tout24":1}
import parle
SONP=os.environ.get('SONP') or ICI_S+'/../voix/persos-parlent.mp3'; DECP=json.load(open(ICI_S+'/../voix/mots/persos-decoupe.json')); VXP={}
def VO(film,n,t0):
    """réplique n (rang dans la découpe) du film ; t0 : seconde de la vidéo où le plan commence"""
    k=(film,n,t0)
    if k not in VXP:
        q,a,b=DECP[film]['rep'][n]; o=DECP[film]['debut']; m=[[w,u+o,v+o] for w,u,v in json.load(open(ICI_S+'/../voix/mots/%s-persos.json'%film))]; VXP[k]=parle.Voix(SONP,mots=m,a=o+a,b=o+b,debut=a-t0); print('VOIX',film,n,q,VXP[k].controle(),flush=True)
    return VXP[k]
def dit3(c,P,ex,x,y,V,graine=3,tete=1.,**k):
    """met3 pour celui qui parle : ex = expression de fond, ou liste qui change en cours de route (la bouche vient de la voix)"""
    from persos import melange; p=P_(c)
    if isinstance(p,Faux): return p          # décor vide
    ex=ex if isinstance(ex,list) else [ex]; e=expr(c,p,ex[0])
    for a,b,e2 in ex[1:]: u=doux((T_-a)/(b-a)); e=melange(e,expr(c,p,e2),u) if u>0 else e
    P=parle.pose(P,V.parle(T_,dict(e),graine,tete)); f=P.pop('face'); return met3(c,P,f,x,y,**k)
FIER=dict(__import__('persos').EXPR['content'],bl=.05,br=.07,bi=.02,lu=.30,ll=.16,grin=0.)          # fier de lui, paupières un peu lourdes
# ---------------------------------------------------------------- le daron
POIT=dict(h=(-.35,-1.48,-.85),e=(1.,.45,-.6),d=(-1,.05,.35),x=(-.05,1,.1),m='tendue')          # la main sur le cœur
def d_vante():
    """1,72 à 4,30 s : « À mon époque, j'ai failli signer pro. » : le pouce vers le passé, puis il signe dans l'air"""
    V=VO('daron',1,1.72); enseigne(0); fins(''); sg=bat(1.62,2.50,2.6); P=dict(yaw=-.10,hip=(0,.05,-.05),hipr=(.04,0,.03),chest=tj((-.10,.0,-.10),(.80,1.25,(-.05,.0,.04)),(1.35,1.70,(.02,.0,.08))),head=tj((-.08,.05,-.12),(.80,1.25,(-.06,.0,.06)),(1.35,1.70,(.02,.02,.08)),(2.35,2.6,(-.08,-.03,.0))),**DPI)
    LV=lambda a:dict(h=(.42,-1.30,.30+a),e=(.9,.4,-.7),d=(-.10,-.22,1),x=(-.25,-.95,-.1),m='index')          # le doigt levé : la leçon du daron
    R=(dict(h=(.62,-1.35,-.75),e=(.9,.5,-.7),d=(-.3,-.5,.7),x=(-.5,-.7,-.1),m='index'),(.0,.26,LV(.0)),(.26,.90,LV(.10*math.sin(2*math.pi*2.2*T_))),(.95,1.36,POIT,(1.05,-1.5,-.5)),(1.44,1.70,dict(h=(.22+.36*sg,-1.95,-.50+.12*math.sin(T_*21)*min(1,abs(sg)*2)),e=(.9,.4,-.7),d=(-.25,-.9,.25),x=(-.55,-.1,-.8),m='poing')))
    dit3('daron',P,FIER,.2,0.,V,11,L=(DDOS,),R=R); lum(0,0,8); return dict(cam=(.40,-10.6,9.0),to=(.40,0.,8.80),lens=34,trait=.44,petit=.2,bouge=['daron'])
def d_98():
    """8,36 à 10,08 s : « De quatre-vingt-dix-huit, monsieur. » : la main sur le survêt, le menton haut"""
    V=VO('daron',3,8.36); enseigne(0); fins(''); P=dict(yaw=.16,hip=(0,.03,-.05),chest=tj((-.06,.0,.03),(.10,.55,(-.12,.0,-.02))),head=tj((-.06,.02,-.10),(.10,.55,(-.12,.04,-.12)),(1.05,1.35,(-.02,.07,-.10)),(1.45,1.7,(-.10,.05,-.12))),**DPI)
    dit3('daron',P,FIER,.2,0.,V,12,L=(DH,),R=(_b(POIT,h=(-.10,-1.60,-1.25)),(.0,.40,POIT))); lum(0,0,8); return dict(cam=(.3,-10.2,9.0),to=(.3,0.,8.80),lens=34,trait=.44,petit=.2,bouge=['daron'])
def d_genou():
    """12,87 à 15,52 s : « Aïe, aïe, aïe. Le genou. » : il l'attrape, puis il relève la tête vers nous"""
    global T_
    V=VO('daron',5,12.87); enseigne(0); fins(''); C=Mda.CORPS; u=doux((T_+.25)/.42); so=math.sin(2*math.pi*(T_-.2)/.62)*(1-.6*doux((T_-1.3)/.4)); mi=lambda a,b:tuple(np.array(a,float)*(1-u)+np.array(b,float)*u); P=dict(C,yaw=.10,hip=mi((0,0,-.05),C['hip']),hipr=mi((0,0,0),C['hipr']),chest=mi((-.05,0,0),C['chest']),head=mi((.0,.0,.05),C['head'])); P['chest']=(P['chest'][0]-.030*so,*P['chest'][1:]); hd=tj((0.,0.,0.),(.10,.45,(-.02,.05,-.20)),(1.35,1.75,(-.12,-.04,.06))); P['head']=tuple(P['head'][i]+hd[i] for i in range(3)); P['epaules']=.06*so
    def prep(p,P):
        PC_[0]=p; ref=dict(C,yaw=.10,loc=P['loc'])
        if u>=1: return P
        cr=('daron','r','genou')
        if cr not in SOL_: Q=attrape(p,dict(ref)); p.pose(dict(Q,face={}),False); SOL_[cr]=dict(h=tuple(Q['handr']),e=tuple(Q['elbr']),d=tuple(Q['handdr']),x=tuple(Q['handxr']),m='ouverte') if 'handr' in Q else _b('genou')
        return bras_(P,'r',DBAS,(-.25,.17,SOL_[cr],(.9,-1.2,-2.7)))
    dit3('daron',P,[PINCE,(1.32,1.62,'AIE')],.0,0.,V,13,L=(),R=(),prep=prep); lum(0,0,6); return dict(cam=(.45,-11.2,7.75),to=(.45,0.,7.55),lens=34,trait=.42,petit=.2,bouge=['daron'])
def p_jambes():
    """18,55 à 20,22 s : le petit frère, le ballon sous le bras : « Fallait fermer les jambes, papa. »"""
    V=VO('daron',7,18.55); enseigne(0); fins(''); Q=dict(DEB,yaw=.30,chest=tj((-.02,.02,.02),(.10,.45,(.05,.0,-.05)),(1.05,1.35,(-.03,.0,.03))),head=tj((-.10,.06,.0),(.10,.45,(-.06,.08,-.08)),(1.05,1.35,(-.12,-.06,.04)))); p=P_('petit_frere'); from persos import melange
    d=V.parle(T_,{} if isinstance(p,Faux) else dict(expr('petit_frere',p,'DEFI')),14); P=parle.pose(Q,d); f=P.pop('face'); met_b('petit_frere',P,f,0.,0.,L=('bas',(.05,.45,_b('paume',h=(1.10,-.86,-.84),e=(.30,.60,-1.),d=(.78,-.22,.55),x=(.22,-1.,.30))),(1.08,1.45,_b('paume',h=(1.16,-.95,-.58),e=(.30,.60,-1.),d=(.70,-.22,.70),x=(.22,-1.,.25))))); lum(0,0,7); return dict(cam=(.18,-11.8,7.65),to=(.18,0.,7.45),lens=34,trait=.42,petit=.2,bouge=['petit_frere','ballon'])
def d_non():
    """29,60 à 31,07 s : « Non, non, non. L'envoie pas. » : les deux mains disent non"""
    V=VO('daron',9,29.60); enseigne(0); fins(''); w=bat(.05,1.25,2.6); P=dict(yaw=.10,hip=(0,.05,-.08),chest=tj((.0,.0,.0),(.0,.35,(-.07,.0,-.02))),head=tj((.0,.02,.0),(.0,.35,(-.05,.03,-.02)),(.85,1.1,(.02,.0,.0))),**DPI); P['head']=(P['head'][0],P['head'][1],P['head'][2]+.13*w)
    dit3('daron',P,'AIE',.0,0.,V,15,tete=.6,L=(_b('coucou',h=(.95,-1.45,-.75)),(.0,.28,_b('coucou',h=((.72-.42*w),-1.70,-.45)))),R=(_b('coucou',h=(.95,-1.50,-.65)),(.0,.28,_b('coucou',h=((.72-.42*w),-1.75,-.35))))); lum(0,0,7); return dict(cam=(.0,-12.2,8.9),to=(.0,0.,8.75),lens=34,trait=.42,petit=.2,bouge=['daron'])
def d_banc():
    """32,36 à 34,16 s : gros plan sur le banc : « J'ai failli signer pro, moi. » ; Karim serre les lèvres"""
    global T_
    V=VO('daron',11,32.36); t=T_; b0=globals()['met2']; v_=doux((t-1.10)/.35)
    def m2(c,P,ex,x,y,z=0.,prep=None,clins=(),ph=0.,**k):          # même scène que la fin (e_banc) ; en plus, la bouche du daron
        if c=='petit_frere': return None
        if c=='daron': P=parle.pose(dict(P,head=(P['head'][0]-.10,P['head'][1]+.02,P['head'][2]-.14+.34*v_)),V.parle(t,dict(expr(c,P_(c),'AIE')),16,.8)); ex=P.pop('face')
        if c=='karim': ex,clins=RETIENT,()
        return b0(c,P,ex,x,y,z,prep,clins,ph,**k)
    try: globals()['met2']=m2; T_=3.0+t; c=e_banc()
    finally: globals()['met2']=b0; T_=t
    s.ball((0,-900,0)); G.pop('ballon',None); x=XB-.40; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('bachebleue')]          # pas de bâche vide derrière un gros plan
    return dict(c,ombres_sol=None,cam=(x-.2,YB_-17.0,6.9),to=(x,YB_,6.55),lens=33,trait=.40,petit=.2,bouge=['daron','karim'])
# ---------------------------------------------------------------- le tribunal
def a_vu():
    """8,05 à 9,20 s : l'arbitre : « J'ai rien vu, moi. » : les deux paumes vers le ciel"""
    V=VO('tribunal',1,8.05); enseigne(0); fins(''); TR[:]=VUE_A; P=dict(Mar.CORPS,yaw=.10,chest=tj((-.05,.0,.0),(.0,.35,(-.02,.0,.05))),head=tj((-.02,.0,.0),(.0,.35,(-.04,.16,-.10)),(.70,.95,(-.02,-.10,.10))),epaules=tj(.0,(.0,.30,.20),(.75,1.0,.05)))
    dit3('arbitre',P,'SERIEUX',.0,0.,V,21,L=('bas',(.0,.36,_b('paume',h=(.72,-1.12,-.92),e=(.30,.60,-1.),d=(.78,-.22,.55),x=(.22,-1.,.30)))),R=('bas',(.03,.40,_b('paume',h=(.72,-1.12,-.84),e=(.30,.60,-1.),d=(.78,-.22,.55),x=(.22,-1.,.30))))); lum(0,0,8); return dict(cam=(.0,-12.6,8.4),to=(.0,0.,8.25),lens=34,trait=.42,petit=.2,bouge=['arbitre'])
def z_enzo():
    """11,55 à 15,60 s : Enzo par terre : « Penalty, y'a penalty. » (il montre) « La vidéo. » (il dessine l'écran) « Je veux mon avocat. » (il téléphone)"""
    V=VO('tribunal',3,11.55); enseigne(0); fins(''); TR[:]=VUE_A; a=.10*bat(1.05,1.75,3.); z=.10*bat(2.15,2.85,2.2); CA=lambda k:dict(h=(.62,-1.32,.22+k),e=(1.,.3,-.5),d=(-.10,-.15,1),x=(-1,-.10,0),m='ouverte'); TELE_=dict(h=(.12,-.35,.98),e=(1,.35,-.6),d=(-.15,-.1,1),x=(-.7,-.6,0),m='poing')
    P=dict(ENZ,yaw=.25,chest=tj((.20,.0,-.02),(.0,.35,(.06,.0,-.10)),(.80,1.05,(.12,.0,-.05)),(1.95,2.2,(.10,.0,.0)),(2.85,3.15,(.05,.0,.08))),head=tj((.10,.05,-.05),(.0,.35,(-.10,.05,-.10)),(.80,1.05,(-.02,.0,-.14)),(1.95,2.2,(-.02,.0,.0)),(2.85,3.15,(-.04,.16,.05))))
    dit3('enzo',P,[R1.CRI,(1.95,2.2,'surprise'),(2.85,3.15,EX['concentration'])],-.2,0.,V,22,L=(POS,(1.88,2.16,dict(CA(z),h=(.47,-1.36,.22+z))),(2.85,3.2,POS)),R=(_b(POS,h=(.95,-.65,-2.3),m='relax'),(.0,.36,dict(h=(.62,-.65,1.75),e=(.8,.1,-.4),d=(.10,-.25,1),x=(-.1,-1,-.2),m='ouverte')),(.78,1.06,dict(h=(.96,-1.05,.12+a),e=(.35,.5,-1.),d=(.32,-.22,.92),x=(.20,-1.,-.15),m='index')),(1.88,2.16,CA(z)),(2.85,3.2,TELE_)))
    lum(0,0,4,.9); return dict(cam=(.25,-11.6,5.2),to=(.25,0.,4.80),lens=34,trait=.42,petit=.2,bouge=['enzo'])
def k_score():
    """16,28 à 17,55 s : Karim : « Cinq-quatre pour nous. » : la main ouverte (cinq), puis la main sur le cœur"""
    V=VO('tribunal',5,16.28); enseigne(0); fins(''); TR[:]=VUE_A; K=dict(DEB,yaw=.50,chest=tj((.02,.0,-.02),(.0,.30,(-.03,.0,-.06)),(.70,.98,(-.05,.0,.02))),head=tj((-.02,.03,-.10),(.0,.30,(-.06,.03,-.16)),(.70,.98,(-.10,-.05,.0))))
    dit3('karim',K,'DEFI' if 0 else EX['content'],.0,0.,V,23,L=('bas',),R=(_b('coucou',h=(.25,-1.35,-.10)),(.0,.24,_b('coucou',h=(.22,-1.50,.40))),(.68,.98,POIT,(.58,-1.6,-.2)))); lum(0,0,7); return dict(cam=(.25,-11.0,8.8),to=(.25,0.,8.65),lens=34,trait=.42,petit=.2,bouge=['karim'])
def m_score():
    """17,55 à 19,32 s : Moussa : « Non. Sept-deux pour nous, frère. »"""
    V=VO('tribunal',6,17.55); enseigne(0); fins(''); TR[:]=VUE_A; w=bat(.02,.62,3.4); M=dict(DEB,yaw=-.42,chest=tj((.0,.0,.04),(.0,.25,(-.05,.0,.05)),(.62,.90,(.05,.0,.0))),head=tj((.0,.04,.10),(.0,.25,(-.05,.04,.12)),(.62,.90,(-.02,-.04,.06)),(1.25,1.5,(-.06,.07,.10)))); M['head']=(M['head'][0],M['head'][1],M['head'][2]+.14*w)
    dit3('moussa',M,['blase',(.55,.85,EX['content'])],.0,0.,V,24,L=(_b('coucou',h=(.30,-1.20,-.55)),(.0,.20,dict(h=(.30+.20*w,-1.20,.02),e=(.55,.5,-1.),d=(.25*w,-.20,1),x=(0,-1,0),m='index')),(.62,.95,'bas')),R=('hanche',(.62,.95,_b('paume',h=(.60,-1.25,-.80),e=(.45,.60,-1.),d=(.55,-.25,.75),x=(.22,-1.,.30))))); lum(0,0,7); return dict(cam=(-.15,-11.8,8.9),to=(-.15,0.,8.75),lens=34,trait=.42,petit=.2,bouge=['moussa'])
def f_faute():
    """26,05 à 27,20 s : Enzo : « Y'avait faute. »"""
    V=VO('tribunal',8,26.05); enseigne(0); fins(''); TR[:]=VUE_A; a=.12*bat(.25,1.15,2.8); P=dict(ENZ,yaw=.20,chest=(.10,.0,-.08),head=tj((-.02,.05,.0),(.0,.28,(-.12,.05,-.05)))); dit3('enzo',P,R1.CRI,-.2,0.,V,25,L=(POS,),R=(dict(h=(.62,-.95,.95),e=(.8,.1,-.6),d=(.05,-.35,1),x=(-.1,-1,-.2),m='ouverte'),(.0,.28,dict(h=(.62,-.85,1.55+a),e=(.8,.1,-.5),d=(.05,-.3,1),x=(-.1,-1,-.2),m='ouverte')))); lum(0,0,4,.9); return dict(cam=(.25,-11.6,5.2),to=(.25,0.,4.80),lens=34,trait=.42,petit=.2,bouge=['enzo'])
def a_leve():
    """27,20 à 28,97 s : l'arbitre, penché vers lui : « Allez, relève-toi. »"""
    V=VO('tribunal',9,27.20); enseigne(0); fins(''); TR[:]=VUE_A; g=.30*max(0.,math.sin(2*math.pi*(T_-.62)/.55))*doux((T_-.62)/.1)*(1-doux((T_-1.62)/.1)); P=dict(Mar.CORPS,yaw=-.35,chest=tj((.04,.0,.0),(.0,.35,(.10,.0,.02))),head=tj((.08,.0,.0),(.0,.35,(.12,.04,-.06)),(.75,1.0,(.04,-.05,.04))))
    dit3('arbitre',P,'SERIEUX',.0,0.,V,26,L=('bas',(.0,.45,_b('paume',h=(.58,-1.18,-1.02+g),e=(.30,.60,-1.),d=(.80,-.30,.40),x=(.20,-.85,.60)))),R=('hanche',)); lum(0,0,8); return dict(cam=(-.1,-12.4,8.4),to=(-.1,0.,8.25),lens=34,trait=.42,petit=.2,bouge=['arbitre'])
def f_pen():
    """30,35 à 31,78 s : Enzo, toujours par terre : « Et mon penalty ? »"""
    V=VO('tribunal',11,30.35); enseigne(0); fins(''); TR[:]=VUE_A; P=dict(ENZ,yaw=.30,chest=tj((.12,.0,.0),(.0,.40,(.04,.0,.0)),(.70,1.0,(.12,.0,-.05))),head=tj((.05,.05,.05),(.0,.40,(-.06,.08,.10)),(.70,1.0,(-.02,-.10,-.05)))); dit3('enzo',P,['surprise',(.6,.9,'AIE' if 0 else EX.get('aie',R1.EFF))],-.2,0.,V,27,L=(POS,),R=(_b('paume',h=(.95,-.90,-1.25)),(.0,.42,_b('paume',h=(1.10,-.90,-.62),e=(.30,.60,-1.),d=(.75,-.22,.60),x=(.22,-1.,.30))))); lum(0,0,4,.9); return dict(cam=(.25,-11.6,5.2),to=(.25,0.,4.80),lens=34,trait=.42,petit=.2,bouge=['enzo'])
# ---------------------------------------------------------------- mêmes plans qu'avant, bouches fermées : c'est Mehdi qui parle (règle du 30/12)
def _ferme(nom):
    def g():
        e0=globals()['expr']; globals()['expr']=lambda c,p,e:dict(e0(c,p,e),mo=0.,teeth=0.,jaw=0.,ovale=0.,fv=0.,lie=.7)
        try: fins(''); return globals()[nom]()
        finally: globals()['expr']=e0
    return g
u_card,u_dispute,u_enzo,u_fin=[_ferme('t_'+q) for q in('card','dispute','enzo','fin')]
