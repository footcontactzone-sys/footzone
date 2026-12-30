# GESTES dans l'appartement (28/12). T_ : secondes depuis le début du plan.
TOF=dict(footl=(-.55,.05,0,0,-.24),footr=(.56,-.10,0,0,.26))
# ------------------------------------------------------------------ « La daronne »
def n_porte():
    """0 à 2,7 s : « je reviens dans dix minutes » : grand coucou, clin d'œil, et il commence à partir"""
    lampe(PX,1,7); w=bat(.30,1.75,2.4); Q=dict(yaw=tj(.10,(1.95,2.6,.62)),hip=(tj(0.,(1.95,2.5,.12)),0,0),chest=tj((-.02,.02,-.03),(.10,.45,(-.05,-.05,-.05)),(1.95,2.45,(.03,.0,.16))),head=tj((-.02,-.02,.04),(.10,.45,(-.05,-.10,.05)),(1.45,1.7,(-.02,.08,.02)),(2.0,2.4,(.02,.0,-.42))),footl=(-.50,-.20,0,0,-.18),footr=(.55,.25,.05,.15,.20))
    met_b('nassim',Q,[R1.RI],PX+.1,1.5,L=('bas',(.02,.36,_b('coucou',h=(1.05+.22*w,-.85,1.15),d=(.05+.55*w,-.12,1))),(1.80,2.25,_b('bas',h=(.62,-.45,-2.95)))),clins=(1.5,))
    return dict(cam=(PX+.2,-20.,8.2),to=(PX+.2,1.5,7.2),lens=33,trait=.38,bouge=['nassim','ballon'])
def _juge(x,y,**k): return dict(Mdr.CORPS,yaw=k.pop('yaw',.04),**k)
def n_attend():
    """9,7 à 10,7 s : elle attend, elle secoue doucement la tête ; le pied tape"""
    lampe(PX,1,7); C=Mdr.CORPS; h=C['head']; Q=_juge(0,0,head=(h[0]+.02,h[1],h[2]+.10*bat(.02,1.1,1.15)),chest=tj(C['chest'],(.1,.6,(C['chest'][0]-.03,.0,C['chest'][2]-.05)))); Q['footr']=(C['footr'][0],C['footr'][1],0,-.0,C['footr'][4])
    met2('daronne',Q,'JUGE',PX+.1,2.2,clins=(.55,)); return dict(cam=(PX+.1,-15.8,9.4),to=(PX+.1,2.2,8.0),lens=33,trait=.42,bouge=['daronne'])
def n_pieds():
    """10,7 à 11,9 s : gros plan : la claquette tape par terre"""
    lampe(PX,1,3); C=Mdr.CORPS; f=C['footr']; u=max(0.,math.sin(2*math.pi*2.6*(T_-.06))) if T_>.06 else 0.; Q=_juge(0,0); Q['footr']=(f[0],f[1],.03*u,-.40*u,f[4]); met2('daronne',Q,'JUGE',PX+.1,2.2); return dict(cam=(PX+.6,-6.5,2.6),to=(PX+.1,2.2,1.9),lens=33,trait=.55,petit=0.,bouge=['daronne'])
def n_rassure():
    """21 à 22,1 s : « elle est rassurée » : la main sur le cœur, elle souffle"""
    lampe(PX,1,8); C=Mdr.CORPS; Q=_juge(0,0,yaw=-.10,chest=tj((.02,.0,.03),(.05,.40,(-.09,.0,.03)),(.45,.95,(.03,.0,.03))),head=tj((-.02,-.03,-.05),(.05,.40,(-.10,-.02,.0)),(.45,.95,(.08,.10,.12)))); Q['epaules']=tj(0.,(.05,.40,.20),(.45,.95,-.05))
    met3('daronne',Q,['content'],PX+.1,2.2,L=None,R=('bas',(.0,.42,dict(h=(-.62,-1.30,-.75),e=(1.,.45,-.6),d=(-1,.05,.35),x=(-.05,1,.1),m='tendue'),(.35,-1.6,-1.7))),clins=(.62,)); return dict(cam=(PX+.2,-12.5,8.6),to=(PX+.2,2.2,8.9),lens=33,trait=.46,petit=.1,bouge=['daronne'])
def n_ronfle():
    """8,4 à 9,7 s : le daron ronfle : le ventre monte, la bouche s'ouvre, la tête glisse"""
    lampe(CX,2,5); r=math.sin(2*math.pi*(T_/1.30)-math.pi/2)*.5+.5; P=dict(yaw=.0,hip=(0,.05,-1.45),hipr=(-.26,0,0),chest=(-.02-.09*r,.06,.04),epaules=.16*r,head=(-.10-.12*r,.36+.03*r,.10),footl=(-1.10,-3.3,0,0,-.30),footr=(1.05,-3.1,0,0,.28),kneel=(-.35,-.6,1.),kneer=(.35,-.6,1.),handl=(-.10,-1.15-.10*r,-1.85+.10*r),elbl=(-1,.3,-.3),handr=(1.55,-.55,-1.95),elbr=(.9,.3,-.5),mainl='relax',mainr='relax',handdl=(.75,-.45,-.40),handxl=(0,-.5,-.8))
    met('daron',P,dict(clin=1.,lu=1.,ll=.4,mw=.20-.05*r,mo=.05+.17*r,ol=1.2,teeth=0,jaw=.08+.26*r,cl=-.01,cr=-.01),CX,3.45); return dict(cam=(CX,-16.5,7.4),to=(CX,3.,7.0),lens=33,trait=.40,bouge=['daron'])
# ------------------------------------------------------------------ « En 2027 je me remets au foot » (Kévin)
KV=dict(footl=(-.72,.06,0,0,-.30),footr=(.70,-.15,0,0,.30)); KBAS=dict(h=(.95,-.40,-2.55),e=(1,.7,-.1),d=(.05,.25,-.95),x=(-.9,.25,0),m='relax')
def k_dit():
    """0 à 5,4 s : « ce soir à minuit y'a un gars, il va te dire… » : il prend son souffle, poing levé sur « vingt-sept », puis une frappe dans le vide"""
    lampe(CX,0,7,feux=True); p=P_('kevin'); x,y=CX-.2,-.5; ya=.05; fl=ici(p,x,y,ya,KV['footl']); fr=ici(p,x,y,ya,KV['footr']); P=dict(DEB,yaw=ya,hip=(tj(0.,(4.0,4.3,-.42),(4.85,5.25,0.)),0,tj(-.02,(2.45,2.9,.03),(3.1,3.45,-.06),(4.0,4.3,-.14),(4.85,5.2,-.02))),chest=tj((.02,.0,.05),(.1,.7,(.04,.0,.12)),(1.5,2.1,(.0,.0,-.06)),(2.40,3.0,(-.12,.0,.0)),(3.10,3.45,(-.05,-.03,.05)),(4.0,4.25,(-.10,.0,.20)),(4.27,4.52,(.10,.0,-.22)),(4.85,5.2,(-.03,.0,.0))),head=tj((-.02,.05,.05),(.1,.7,(.04,-.05,.22)),(1.5,2.1,(-.02,.05,-.18)),(2.40,3.0,(-.12,.0,.0)),(3.10,3.45,(-.04,.05,.05)),(4.0,4.3,(.16,.0,-.05)),(4.85,5.2,(-.05,.05,.05))))
    P=pieds_(p,P,(x,y,0.),ya,(fl,),(fr,(4.0,4.26,(fr[0]+.35,y+1.9,.75,fr[3]+.25),.1),(4.27,4.47,(fr[0]-.55,y-3.4,2.15,fr[3]-.10),.0),(4.62,5.05,fr,.15)))
    met3('kevin',P,['content',(2.45,2.85,EX['concentration']),(3.10,3.40,'content'),(4.27,4.45,R1.EFF),(4.7,5.0,'content')],x,y,L=(KBAS,(1.45,2.0,_b('paume',h=(1.15,-1.15,-1.45))),(2.35,2.85,KBAS),(4.0,4.30,_b(KBAS,h=(1.75,-.55,-1.25),m='ouverte')),(4.8,5.2,KBAS)),R=(KBAS,(.15,.65,_b('montre',h=(.85,-1.95,-.95))),(1.5,2.05,'paume'),(2.35,2.85,_b(KBAS,h=(1.05,-.55,-2.2),m='poing')),(3.06,3.44,dict(h=(.55,-.95,2.35),e=(1,.2,-.2),d=(0,-.1,1),x=(-.2,-1,0),m='poing'),(1.05,-1.35,.35)),(3.95,4.3,_b(KBAS,h=(1.55,.35,-1.75),m='ouverte')),(4.8,5.2,KBAS)),clins=(.9,1.95,3.75)); return dict(cam=(CX,-18.5,8.4),to=(CX,-.5,7.7),lens=29,trait=.40,bouge=['kevin'])
def k_piege():
    """5,4 à 7,3 s : « on le piège » : il sent un truc, il regarde à gauche, à droite"""
    lampe(CX,0,8,feux=True); P=dict(DEB,yaw=.02,chest=tj((-.02,.0,.0),(.25,.65,(.03,.0,.16)),(.95,1.4,(.03,.0,-.16))),head=tj((-.03,.0,.0),(.20,.55,(.04,.02,.46)),(.90,1.35,(.04,-.02,-.48))),**KV)
    met3('kevin',P,['content',(.10,.40,EX['concentration'])],CX-.1,-.5,L=(_b(KBAS,m='poing'),(.2,.7,_b(KBAS,h=(1.05,-.95,-1.85),m='poing'))),R=(KBAS,(.2,.7,_b(KBAS,h=(1.05,-.95,-1.85),m='poing'))),clins=(.75,)); return dict(cam=(CX,-15.8,9.2),to=(CX,-.5,9.0),lens=33,trait=.46,petit=.15,bouge=['kevin'])
def k_grille():
    """20,1 à 22,2 s : « huit matchs, zéro excuse » : il recule d'un pas, les mains sur la tête"""
    lampe(CX,0,8,feux=True); p=P_('kevin'); x=CX-.1; ya=.02; y=tj(-1.4,(.25,.75,-.3)); f0=[ici(p,x,-1.4,ya,KV[k]) for k in('footl','footr')]; f1=[ici(p,x,-.3,ya,KV[k]) for k in('footl','footr')]; P=pieds_(p,dict(DEB,hip=(0,0,-.04)),(x,y,0.),ya,(f0[0],(.22,.50,f1[0],.35)),(f0[1],(.46,.78,f1[1],.35))); P['chest']=tj((.05,.0,.0),(.20,.60,(-.14,.0,.0)),(1.15,1.6,(.10,.0,.0))); P['head']=tj((.12,.0,.0),(.20,.55,(-.10,.02,.0)),(1.15,1.6,(.16,.04,.0))); P['head']=(P['head'][0],P['head'][1],P['head'][2]+.16*bat(1.25,2.15,1.5)); P['epaules']=tj(0.,(1.15,1.5,-.12))
    met3('kevin',P,['blase',(.12,.35,'surprise')],x,y,L=(KBAS,(.22,.62,'tete',(1.95,-1.0,-1.1))),R=(KBAS,(.26,.66,'tete',(1.95,-1.0,-1.1)))); return dict(cam=(CX+.2,-16.8,9.2),to=(CX+.2,-.5,9.2),lens=33,trait=.46,petit=.15,bouge=['kevin'])
def k_chips():
    """22,2 à 25,1 s : enfoncé dans le canapé, il mange ses chips ; « il va se reconnaître direct » : il s'arrête et nous regarde"""
    lampe(CX,2,5,feux=True); m=tj(0.,(.30,.78,1.),(.95,1.4,0.),(1.65,1.95,.45)); ma=bat(.85,1.65,3.4)
    P=dict(yaw=.0,hip=(0,.45,-1.90),hipr=(-.26,0,0),chest=(.02+.03*m,.03,.04),head=tj((.16,-.10,.10),(.30,.78,(.05,-.05,.02)),(.95,1.4,(.14,-.10,.14)),(1.68,1.95,(-.04,.04,.0))),footl=(-1.10,-3.2,0,0,-.30),footr=(1.05,-3.0,0,0,.28),kneel=(-.35,-.6,1.),kneer=(.35,-.6,1.),handl=(-1.35,-.95,-1.55),elbl=(-1,.3,-.5),mainl='poing',handdl=(-.08,-.2,-.95))
    e=dict(expr('kevin',P_('kevin'),'blase')); e['jaw']=e.get('jaw',0)+.10*abs(ma)+(.16*max(0.,1-abs(T_-.74)/.14)); e['mo']=e.get('mo',0)+.05*max(0.,1-abs(T_-.74)/.14)
    met3('kevin',P,[e,(1.68,1.95,'surprise')],CX,4.2,L=None,R=(dict(h=(.55,-1.25,-1.70),e=(1,.3,-.3),d=(-.75,-.45,-.40),x=(0,.5,-.8),m='relax'),(.30,.76,dict(h=(-.52,-1.42,.42),e=(1.,.35,-.8),d=(-.45,.45,.75),x=(-.3,.95,-.2),m='relax'),(.35,-1.95,-.6)),(.92,1.40,dict(h=(.55,-1.25,-1.70),e=(1,.3,-.3),d=(-.75,-.45,-.40),x=(0,.5,-.8),m='relax'),(.35,-1.95,-.6)),(1.66,2.0,dict(h=(.35,-1.85,-.75),e=(1,.35,-.6),d=(-.55,-.35,.45),x=(-.4,.8,-.2),m='relax'))),clins=(.15,2.45)); return dict(cam=(CX,-15.5,7.6),to=(CX,3.,7.3),lens=36,trait=.40,bouge=['kevin'])
def k_doigt():
    """25,1 à 27,1 s : sûr de lui, le doigt levé, clin d'œil"""
    lampe(CX,0,8,feux=True); w=bat(.35,1.1,2.4); P=dict(DEB,yaw=-.10,chest=tj((-.02,.0,.0),(.0,.40,(-.06,.05,.05))),head=tj((.02,.0,.0),(.05,.42,(-.05,-.10,.06))),**KV); P['head']=(P['head'][0],P['head'][1],P['head'][2]+.05*w)
    met3('kevin',P,['content'],CX-.1,-.5,L=(KBAS,),R=(KBAS,(.0,.40,dict(h=(.60,-1.35,.35+.10*w),e=(1.,.4,-.8),d=(.05,-.2,1),x=(-.2,-1,0),m='poing'),(1.0,-1.5,-1.2))),clins=(1.25,)); return dict(cam=(CX,-16.8,8.4),to=(CX,-.5,8.7),lens=33,trait=.44,petit=.15,bouge=['kevin'])
# ------------------------------------------------------------------ Concours
def c_allonge2():
    """3 à 4,7 s : allongé : il bâille, il s'étire, il retombe"""
    lampe(CX,2,5); POUF.hide_render=False; b=tj(0.,(.10,.65,1.),(1.0,1.45,0.)); P=dict(yaw=0.,hip=(0,-.85,-1.90),hipr=(-.72,0,0),chest=(.14-.12*b,.05,.04),epaules=.18*b,head=(.42-.34*b,.16-.08*b,.12),footl=(-.62,-5.1,1.42,-.35+.15*bat(.1,1.7,1.6),-.24),footr=(.50,-5.3,1.42,-.35-.15*bat(.1,1.7,1.6),.26),kneel=(-.35,-.3,1.),kneer=(.35,-.3,1.))
    BA=dict(h=(1.75,-.55,-1.85),e=(.9,.3,-.5),d=(.05,-.6,-.8),x=(0,.3,-1),m='relax'); e=dict(expr('yanis',P_('yanis'),'blase')); e.update(jaw=e.get('jaw',0)+.30*b,mo=e.get('mo',0)+.13*b,lu=min(1.,e.get('lu',0)+.6*b))
    met3('yanis',P,[e],CX,4.4,L=(BA,),R=(_b(BA,h=(1.55,-.55,-1.95)),(.05,.62,dict(h=(.55,-.20,1.75),e=(1.,.2,.1),d=(-.15,.10,1),x=(-.3,-1,0),m='poing'),(1.7,-1.0,-.2)),(1.0,1.5,_b(BA,h=(1.55,-.55,-1.95)),(1.7,-1.0,-.2)))); return dict(cam=(CX,-16.5,7.4),to=(CX,3.,7.0),lens=33,trait=.40,bouge=['yanis'])
# ------------------------------------------------------------------ objets, avec un vrai décor derrière (demande de Kilyan, 29/12) ; le flou est fait par flou.py
def boite_salon(on,x=0.,y=0.,z=0.):
    for o,M in BOI: o.matrix_world=Matrix.Translation((x-BX,y,z))@M if on else M
def k_boite():
    """la boîte de crampons sur le tapis du salon, devant le canapé"""
    x=CX-3.3; y=-9.2; lampe(CX,2,6); boite_salon(1,x,y,.0); s.lights((x,y,3),(0,1),.80); s.key.data.size=5; s.key.data.color=(1,.95,.88); s.r1.data.color=(1,.6,.3); s.r2.data.color=(.6,.5,1.); return dict(cam=(x-.5,y-10.8,6.3),to=(x+.05,y+.2,2.9),lens=33,trait=.5,petit=0.,clarte=0)
def n_plat():
    """l'assiette gelée, dans la cuisine"""
    boite_salon(0); return m_plat()
# ------------------------------------------------------------------ « 2027 », nouveau montage (demande de Kilyan, 30/12)
def etiquette(on):
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('etiq','etiqf','ficelle'): o.hide_render=not on
def k_etiq(on=True):
    """1re image : gros plan sur l'étiquette « NEUFS, JAMAIS PORTÉS » ; le reste est flouté au montage (etiquette.py)"""
    x=CX-3.3; y=-9.2; lampe(CX,2,6); boite_salon(1,x,y,.0); etiquette(on); s.lights((x,y,3),(0,1),.80); s.key.data.size=5; s.key.data.color=(1,.95,.88); s.r1.data.color=(1,.6,.3); s.r2.data.color=(.6,.5,1.)
    return dict(cam=(x+.25,y-6.3,1.75),to=(x+.50,y-1.8,1.12),lens=33,trait=.5,petit=0.,clarte=0)
def k_etiq0(): return k_etiq(False)
def vue_feux():
    """la même fenêtre, vue un peu plus vers le ciel : plus de place pour les feux d'artifice ; deux images (avec et sans)"""
    if 'vue3' in [o.name for o in bpy.data.objects]: return
    v=vue_/np.where(np.arange(900)[:,None,None]<470,.45,1.); ciel=cv2.resize(v[:470],(810,640))*.40; sol=v[470:730]; b=np.vstack([ciel,sol]).astype(np.float32); f=np.zeros_like(b); g=np.random.default_rng(5)
    for x,y,r,co in FEUX3:
        for k,(n,ra) in enumerate(((30,1.),(18,.62))):
            for a in np.linspace(0,2*np.pi,n+1)[:-1]+k*.1:
                q=r*ra*g.uniform(.86,1.06); p0=(int(x+.22*q*math.cos(a)),int(y+.22*q*math.sin(a))); p1=(int(x+q*math.cos(a)),int(y+q*math.sin(a)+.08*q)); cv2.line(f,p0,p1,co if k==0 else (255,250,225),4 if k==0 else 3,cv2.LINE_AA); cv2.circle(f,p1,7 if k==0 else 4,(255,255,255),-1,cv2.LINE_AA)
    for n,i in(('vue3',np.uint8(np.clip(b+f+.8*cv2.GaussianBlur(f,(0,0),16),0,255))),('vue4',np.uint8(np.clip(b,0,255)))): o=quad(n,[(X0,8.84,Z0),(X1,8.84,Z0),(X1,8.84,Z1),(X0,8.84,Z1)],texmat('i_'+n,np.zeros_like(i),em=i,strength=1.),154); o.name=n; o.hide_render=True
FEUX3=((205,330,165,(255,206,84)),(575,250,150,(255,92,140)),(650,520,120,(96,220,255)),(395,560,105,(150,255,150)),(120,585,90,(255,140,70)),(385,120,95,(190,140,255)))
def feux3(m):
    """m : 1 avec les feux, 0 sans, None : rien (autres plans)"""
    for o in bpy.data.objects:
        if o.name=='vue3': o.hide_render=m!=1
        if o.name=='vue4': o.hide_render=m!=0
XS=CX+4.05; CAN0=[o.matrix_world.copy() for o in CAN]
def canape(k):
    """canapé plus long pour le plan large de la fin (k=1 : canapé normal)"""
    for i,(o,M) in enumerate(zip(CAN,CAN0)): o.matrix_world=(Matrix.Translation((CX,0,0))@Matrix.Scale(k,4,(1,0,0))@Matrix.Translation((-CX,0,0))@M if i<2 else Matrix.Translation(((-1 if i==2 else 1)*5.0*(k-1),0,0))@M)
def k_seul(m=1):
    """la fin : Kévin tout seul au bout de son grand canapé, il mange sa chips, les feux d'artifice derrière lui ; le dossier bleu à gauche reste libre pour le logo"""
    vue_feux(); feux3(m); lampe(CX+.6,2,5,feux=False); COU.hide_render=True; canape(1.40); k_=k_chips_en(XS)
    return dict(cam=(CX,-30.,9.5),to=(CX,3.,9.55),lens=33,trait=.34,bouge=['kevin'])
def k_seul0(): return k_seul(0)
def k_chips_en(x):
    m=tj(0.,(.30,.78,1.),(.95,1.4,0.),(1.65,1.95,.45)); ma=bat(.85,1.65,3.4)
    P=dict(yaw=.0,hip=(0,.45,-1.90),hipr=(-.26,0,0),chest=(.02+.03*m,.03,.04),head=tj((.16,-.10,.10),(.30,.78,(.05,-.05,.02)),(.95,1.4,(.14,-.10,.14)),(1.68,1.95,(-.04,.04,.0))),footl=(-1.10,-3.2,0,0,-.30),footr=(1.05,-3.0,0,0,.28),kneel=(-.35,-.6,1.),kneer=(.35,-.6,1.),handl=(-1.35,-.95,-1.55),elbl=(-1,.3,-.5),mainl='poing',handdl=(-.08,-.2,-.95))
    e=dict(expr('kevin',P_('kevin'),'blase')); e['jaw']=e.get('jaw',0)+.10*abs(ma)+(.16*max(0.,1-abs(T_-.74)/.14)); e['mo']=e.get('mo',0)+.05*max(0.,1-abs(T_-.74)/.14); BR_=dict(h=(.55,-1.25,-1.70),e=(1,.3,-.3),d=(-.75,-.45,-.40),x=(0,.5,-.8),m='relax')
    return met3('kevin',P,[e,(1.68,1.95,'surprise')],x,4.2,L=None,R=(BR_,(.30,.76,dict(h=(-.52,-1.42,.42),e=(1.,.35,-.8),d=(-.45,.45,.75),x=(-.3,.95,-.2),m='relax'),(.35,-1.95,-.6)),(.92,1.40,BR_,(.35,-1.95,-.6)),(1.66,2.0,dict(h=(.35,-1.85,-.75),e=(1,.35,-.6),d=(-.55,-.35,.45),x=(-.4,.8,-.2),m='relax'))),clins=(.15,2.45))
