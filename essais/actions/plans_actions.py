# RÉSERVE D'ACTIONS (1/01/2027, demande de Kilyan) : deux images par action dans le city habituel. T_=0 : début, T_>=.5 : fin. Ne sert encore à aucune vidéo.
import gros_plan as GP
if 'GP_' not in globals(): GP_=set()
def j_(c,P,ex,x,y,z=0.):
    """pose un joueur avec le visage dessiné des gros plans ; les mains spéciales sont ajoutées toutes seules"""
    if c not in PP: P_(c,**GP.reglages(c)); GP.visage(PP[c])
    p=PP[c]
    for m,sd in(('l',-1),('r',1)):
        if P.get('main'+m) in('ecartee','tendue','posee'): MP.ajoute(p,P['main'+m],(sd,))
    return met(c,P,ex,x,y,z)
def b_(c,x,y,yaw,lx,ly,lz,rot=(.5,.2,1.1)):
    k=PP[c].k; q=tourne_(yaw,lx*k,ly*k,0); ballon(x+q[0],y+q[1],lz,rot=rot)
FIN_=lambda:T_>=.5
DOUX=lambda **k:dict(EX['content'],**dict(dict(grin=0,nas=0,mw=.19),**k))          # petit sourire sans plis : jamais de traits sur les joues
MB=dict(mainl='ecartee',mainr='ecartee')
CRIE=lambda:dict(R1.CRI)
EFFORT=dict(mw=.215,mo=.085,ol=1.1,teeth=1.,jaw=.14,grin=.1,nas=0,bi=-.065,bo=.03,ba=-.2,lu=.04,ll=.12,fur=0)
PERSO_=dict(ombre_douce=.8,visage_seul=1,raies_peau=.45,points_k=1.25,serre_k=.55,gros_force=.9)
def cam_s(cam,to,lens,b,**k): return dict(dict(cam=cam,to=to,lens=lens,trait=.38,grain=.62,perso=PERSO_,bouge=b,ombre=480,lumiere=(.75,.10,.45)),**k)
def filet_(c=(0,0,0),amp=0.):
    """vrai filet derrière le but du fond ; c : où le ballon le pousse, amp : de combien"""
    GW,GH=8.6,10.6; gx=np.linspace(-GW,GW,30); gu=np.linspace(0,1,19); f=lambda x,u:(x,57.3-4.9*u**1.7+amp*math.exp(-(((x-c[0])/1.7)**2+((u*GH-c[2])/1.7)**2)),u*(GH-.1)); cote=lambda x,u,k:(x,52.1+k*(f(x,u)[1]-52.1),u*(GH-.1))
    L=[[f(x,u) for u in gu] for x in gx]+[[f(x,u) for x in gx] for u in gu]+[[cote(x,u,k) for u in gu] for x in(-GW,GW) for k in np.linspace(0,1,8)]+[[cote(x,u,k) for k in np.linspace(0,1,8)] for x in(-GW,GW) for u in gu]
    if 'filetfond' in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects['filetfond'])
    o=tube([(np.array(l),.030) for l in L],1,bpy.data.materials['filet'],'filetfond',93,1); o.name='filetfond'; return o
def sans_filet_():
    if 'filetfond' in bpy.data.objects: bpy.data.objects['filetfond'].hide_render=True
def colle_(p,sd,d,n):
    """centre du ballon pour qu'il touche vraiment le gant, sans entrer dedans"""
    bpy.context.view_layer.update(); M=[np.array(o.matrix_world) for _,o in p.hand[sd] if not o.hide_render][0]; o=next(o for _,o in p.hand[sd] if not o.hide_render); v=np.array([q.co[:] for q in o.data.vertices]); v=v@M[:3,:3].T+M[:3,3]; d,n=[np.array(a,float)/np.linalg.norm(a) for a in(d,n)]; c0=M[:3,3]+d*.72
    for k in np.linspace(1.6,.2,141):
        if np.linalg.norm(v-(c0+n*k),axis=1).min()<.645: break
    print('GANT',k,flush=True); return tuple(c0+n*k)
def gants_blancs_(p):
    """les deux gants de la même couleur, dos et paume (Kilyan, 2/01)"""
    import commun3 as C3
    for sd in(-1,1):
        for _,o in p.hand[sd]:
            if not o.get('blanc'): C3.couleur(o,lambda c:np.where((c.max(1)>.12)[:,None],C3.lin('#dfe5ee'),c)); o['blanc']=1
def main_sol_(p,sd):
    """hauteur du point le plus bas de la main visible"""
    bpy.context.view_layer.update(); o=next(o for _,o in p.hand[sd] if not o.hide_render); M=np.array(o.matrix_world); v=np.array([q.co[:] for q in o.data.vertices]); return float((v@M[:3,:3].T+M[:3,3])[:,2].min())
def pose_sol_(c,P,ex,x,y,mains):
    """pose le perso, puis descend ou monte ses mains jusqu'à ce qu'elles touchent le sol ; à lancer une fois pour trouver les valeurs (ligne TROUVE), puis recopier : chaque pose répétée noircit la barbe"""
    for _ in range(7):
        p=j_(c,P,ex,x,y)
        for sd in mains: k='hand'+('l' if sd<0 else 'r'); h=main_sol_(p,sd); P[k]=(P[k][0],P[k][1],P[k][2]-(h-.02)/p.k)
    print('TROUVE',c,[('hand'+('l' if sd<0 else 'r'),[round(float(v),3) for v in P['hand'+('l' if sd<0 else 'r')]]) for sd in mains]); print('SOL',c,[round(main_sol_(p,sd),3) for sd in mains],flush=True); return p
def x_dribble():
    """Jordan élimine Enzo : passement de jambes, puis crochet (mouvements validés)"""
    enseigne(0); a,b,ba,cl=dribble('jordan','enzo',11.,62,24); t=18. if not FIN_() else 30.; pose_joueur('jordan',a,t,cl,'content' if not FIN_() else R1.RI); pose_joueur('enzo',b,t,cl)
    s.E.ball.matrix_world=ba.mat(float(min(cl,key=lambda v:abs(v-t)))); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64); lum(0,-8,7); return cam_s((-11.,-35.,4.2),(.35,-8.5,5.7),31,['jordan','enzo','ballon'])
def x_frappe():
    """Bilal arme, puis frappe du cou-de-pied"""
    enseigne(0); Y=1.10
    if not FIN_(): P=dict(yaw=Y,hip=(.05,.15,-.45),hipr=(-.12,.10,.35),chest=(.02,-.05,-.55),head=(.34,0,.10),footr=(.50,-.35,0,0,.10),footl=(-.85,2.9,2.3,1.1,.10),kneer=(.2,-1,0),kneel=(-.35,-1,-.6),handr=(1.30,-1.90,-.35),elbr=(.9,.5,-.4),handdr=(.2,-1,.2),handxr=(-.1,.3,-1),handl=(-1.35,1.45,-1.45),elbl=(-.6,1,.3),handdl=(-.4,.6,-.7),handxl=(.5,.3,-.5),**MB); b=(-.45,-.95,.64)
    else: P=dict(yaw=Y,hip=(.05,-.20,-.25),hipr=(-.30,.08,-.40),chest=(.30,.02,.60),head=(.05,0,-.15),footr=(.50,-.30,.12,.25,.10),footl=(-.35,-4.1,3.7,-.35,.05),kneer=(.2,-1,0),kneel=(-.2,-1,1.2),handr=(1.55,1.15,-1.05),elbr=(.7,1,.1),handdr=(.5,.7,-.3),handxr=(-.3,.2,-.9),handl=(-1.75,-.75,-1.05),elbl=(-1,.6,-.2),handdl=(-.6,-.6,-.2),handxl=(.3,.2,-1),**MB); b=(.0,-7.4,5.4)
    j_('bilal',P,dict(EX['content'],**EFFORT),-1.6,0.); b_('bilal',-1.6,0.,Y,*b); lum(0,0,7); return cam_s((1.3,-23.,3.6),(1.3,0.,5.7),30,['bilal','ballon'])
def x_but():
    """L'Ancien marque : il frappe face au but, puis il fête, le ballon est au fond"""
    enseigne(0); x,y=-1.7,26.; Y=.42
    if not FIN_():
        P=dict(yaw=math.pi-.35,hip=(0,0,-.4),hipr=(-.05,.06,-.3),chest=(.15,0,.4),head=(.05,0,-.1),footl=(.50,-.35,0,0,.0),footr=(.35,-3.0,1.9,-.4,0),handl=(-1.5,.9,-1.1),elbl=(-.7,1,0),handdl=(-.6,.5,-.4),handxl=(.3,.2,-.9),handr=(1.0,-1.7,-.5),elbr=(1,.3,-.4),handdr=(.2,-1,.2),handxr=(-.3,.2,-1),**MB); P['footl']=(-.5,-.3,0,0,0); ex=dict(EX['content'],**EFFORT); ballon(3.9,36.,5.0)
    else:
        P=dict(yaw=Y,hip=(0,0,-.30),hipr=(-.05,0,0),chest=(-.22,0,.05),head=(-.10,.05,-.10),footl=(-.85,.35,0,0,-.35),footr=(.85,-.35,0,0,.35),handl=(-.95,-.25,2.45),elbl=(-.55,.8,-.2),handdl=(-.12,-.1,1),handxl=(0,-1,0),handr=(.95,-.25,2.45),elbr=(.55,.8,-.2),handdr=(.12,-.1,1),handxr=(0,-1,0),**MB); ex=R1.CRI; ballon(4.9,55.75,6.5)
    j_('ancien',P,ex,x,y)
    if not FIN_(): Q=dict(yaw=.0,hip=(0,0,-.9),chest=(.30,0,0),head=(-.15,0,0),footl=(-1.3,0,0,0,-.35),footr=(1.3,0,0,0,.35),handl=(-1.9,-.9,-.9),elbl=(-.8,.8,-.3),handdl=(-.5,-.5,.6),handxl=(.2,-1,0),handr=(1.9,-.9,-.9),elbr=(.8,.8,-.3),handdr=(.5,-.5,.6),handxr=(-.2,-1,0),mainl='ouverte',mainr='ouverte'); q=(0.,50.,0.)
    else: Q=dict(yaw=.0,hip=(0,0,-4.25),hipr=(0,1.16,0),chest=(.12,.05,0),head=(.16,-.25,-.25),footl=(-3.3,-.5,1.05,.2,-.2),footr=(-3.5,.35,.30,.1,.2),kneel=(.3,-1,.2),kneer=(0,-1,0),handl=(-1.15,-1.25,-1.35),elbl=(.5,-.5,.9),handdl=(-.70,-.15,-.55),handxl=(-.35,.90,-.05),handr=(1.75,-.75,4.251),elbr=(-.2,.3,-.8),handdr=(.90,-.35,-.15),handxr=(-.05,.30,-.90),mainl='ouverte',mainr='ouverte'); q=(2.3,49.,0.)
    filet_((4.9,0,6.5),1.25 if FIN_() else 0.)
    if not FIN_(): p=j_('sofiane',Q,dict(EX['content'],**EFFORT),*q)
    else: p=j_('sofiane',Q,dict(EX['content'],grin=0,nas=0,mw=.15,mo=.03,bi=.05,bo=-.03,ba=.15,lu=.02,teeth=0),q[0],q[1])
    gants_blancs_(p); lum(0,30,8); return cam_s((.3,2.5,4.4),(.5,30.,6.3),30,['ancien','ballon','sofiane'],perso=dict(PERSO_,gants_clairs=1))
def x_controle():
    """Yanis : contrôle de la poitrine, puis le ballon meurt sur le pied"""
    enseigne(0); Y=.40
    if not FIN_(): P=dict(yaw=Y,hip=(0,-.20,-.35),hipr=(-.20,0,0),chest=(-.42,0,0),head=(.30,0,0),footl=(-.75,-.15,0,0,-.25),footr=(.80,.55,0,0,.30),handl=(-2.0,.25,-.55),elbl=(-.5,1,-.5),handdl=(-.8,-.2,.3),handxl=(0,-.3,-1),handr=(2.0,.25,-.55),elbr=(.5,1,-.5),handdr=(.8,-.2,.3),handxr=(0,-.3,-1),**MB); b=(.05,-2.0,6.75)
    else: P=dict(yaw=Y,hip=(-.10,.10,-.25),hipr=(.02,-.05,0),chest=(.14,.03,-.06),head=(.42,.02,.05),footl=(-.55,.25,0,0,-.30),footr=(.55,-2.35,1.15,-.15,.10),kneer=(.25,-1,.3),kneel=(-.35,-1,0),handl=(-1.95,-.35,-1.55),elbl=(-.5,1,-.3),handdl=(-.6,-.12,-.6),handxl=(.2,.9,-.3),handr=(1.95,-.1,-1.25),elbr=(.5,1,-.2),handdr=(.78,-.12,-.3),handxr=(-.15,.9,-.3),**MB); b=(1.00,-3.45,2.75)
    j_('yanis',P,DOUX(lu=.10 if not FIN_() else .16,gz=-.9),0.,0.); b_('yanis',0.,0.,Y,*b); lum(0,0,7); return cam_s((.7,-19.5,4.6),(.7,0.,5.9),31,['yanis','ballon'])
def x_defense():
    """Moussa : tacle glissé, il prend le ballon, Lucas saute par-dessus"""
    enseigne(0); Y=.95
    if not FIN_():
        q=P_('lucas',**GP.reglages('lucas')); GP.visage(q); Q=dict(Coureur(q,'lucas','trot').P(1.4)); Q.pop('lag',None); z=Q['loc'][2]; Q['yaw']=-.95; j_('lucas',Q,DOUX(),3.1,-.4,z); ballon(.9,-1.6)
        p=P_('moussa',**GP.reglages('moussa')); GP.visage(p); P=dict(Coureur(p,'moussa','trot').P(5.4)); P.pop('lag',None); z=P['loc'][2]; P['yaw']=Y; P['chest']=(P['chest'][0]+.25,)+tuple(P['chest'][1:]); j_('moussa',P,dict(EX['content'],**EFFORT),-4.3,.6,z)
    else:
        P=dict(yaw=Y,hip=(0,.6,-4.25),hipr=(-.62,-.30,0),chest=(.30,-.05,.1),head=(.18,.1,0),footr=(.45,-3.55,.45,-.5,.2),footl=(-.55,-1.55,.15,0,-.5),kneer=(.2,-.5,1),kneel=(-.9,-.3,.6),handl=(-1.25,-.35,-1.998),elbl=(-.8,.6,.5),handdl=(-.57,.22,-.62),handxl=(.64,.67,-.30),handr=(1.5,-.9,.6),elbr=(.8,.6,-.4),handdr=(.5,-.3,.8),handxr=(-.2,-1,0),**MB); j_('moussa',P,dict(EX['content'],**EFFORT),-2.9,.2)
        Q=dict(yaw=-.75,hip=(0,0,1.15),hipr=(.10,-.05,0),chest=(.18,0,.1),head=(.35,0,.1),footl=(-.75,.9,2.6,.5,-.2),footr=(.75,-1.35,2.3,-.1,.2),kneel=(-.3,-1,.2),kneer=(.3,-1,.3),handl=(-2.0,-.2,-.2),elbl=(-.5,1,-.4),handdl=(-.8,-.2,.3),handxl=(0,-.2,-1),handr=(2.0,-.3,.0),elbr=(.5,1,-.4),handdr=(.8,-.2,.4),handxr=(0,-.2,-1),**MB); j_('lucas',Q,'surprise',3.5,2.6); ballon(4.1,-3.4)
    filet_()
    lum(0,0,7); return cam_s((-.5,-27.5,4.2),(-.6,0.,5.6),30,['moussa','lucas','ballon'],perso=dict(PERSO_,peau_claire=.75))
def x_arret():
    """Sofiane : en place, puis plongeon, main ferme sur le ballon"""
    enseigne(0)
    if not FIN_(): Q=dict(yaw=.0,hip=(0,0,-1.05),hipr=(.15,0,0),chest=(.25,0,0),head=(-.18,0,0),footl=(-1.25,0,0,0,-.35),footr=(1.25,0,0,0,.35),handl=(-1.75,-1.05,-.95),elbl=(-.8,.8,-.3),handdl=(-.4,-.4,.8),handxl=(.2,-1,0),handr=(1.75,-1.05,-.95),elbr=(.8,.8,-.3),handdr=(.4,-.4,.8),handxr=(-.2,-1,0),mainl='ouverte',mainr='ouverte'); q=(-1.2,49.5,0.); b=(3.0,30.,6.0)
    else: Q=dict(yaw=.0,hip=(.5,0,.75),hipr=(0,.92,0),chest=(0,.20,0),head=(-.05,-.35,-.1),footl=(-2.9,.5,3.0,.3,-.3),footr=(-2.35,-.3,1.35,.1,.2),kneel=(.6,-1,.2),kneer=(.2,-1,-.2),handl=(1.55,-.10,2.85),elbl=(-.8,.3,.8),handdl=(.45,.10,.88),handxl=(.72,-.62,-.30),handr=(2.35,-.70,1.45),elbr=(.5,.5,-.9),handdr=(.60,-.15,.80),handxr=(-.3,-.8,.3),mainl='ouverte',mainr='ouverte'); q=(-.6,49.5,0.); b=(7.1,48.6,8.1)
    p=j_('sofiane',Q,dict(EX['content'],**EFFORT),*q)
    gants_blancs_(p)
    if FIN_(): b=colle_(p,-1,(.45,.10,.88),(.72,-.62,-.30))
    filet_()
    ballon(*b); lum(0,44,8); return cam_s((1.0,17.,4.2),(1.4,49.5,6.4),34,['sofiane','ballon'],perso=dict(PERSO_,gants_clairs=1))
def x_passe():
    """Théo ouvre du plat du pied ; Rayan appelle le ballon, puis il le reçoit dans sa course"""
    enseigne(0); Y=.55
    if not FIN_(): P=dict(yaw=Y,hip=(0,.1,-.35),hipr=(0,.05,.25),chest=(.10,0,-.35),head=(.22,0,.15),footr=(.50,-.30,0,0,.15),footl=(-.70,2.1,1.25,.6,-.7),kneer=(.2,-1,0),kneel=(-.6,-1,0),handr=(1.45,-1.2,-.9),elbr=(.9,.5,-.4),handdr=(.5,-.8,0),handxr=(-.1,.2,-1),handl=(-1.6,.8,-1.4),elbl=(-.6,1,.1),handdl=(-.5,.4,-.6),handxl=(.3,.2,-.8),**MB); b=(-.40,-.95,.64)
    else: P=dict(yaw=Y,hip=(0,-.1,-.30),hipr=(-.10,.05,-.25),chest=(.16,0,.35),head=(-.05,0,.05),footr=(.50,-.25,0,0,.15),footl=(-1.25,-2.25,1.15,-.1,-.95),kneer=(.2,-1,0),kneel=(-.5,-1,.2),handr=(1.6,.6,-1.3),elbr=(.7,1,0),handdr=(.5,.4,-.6),handxr=(-.3,.2,-.9),handl=(-1.3,-1.3,-.8),elbl=(-1,.4,-.3),handdl=(-.4,-.8,.2),handxl=(.3,.2,-1),**MB); b=(1.3,-8.6,.64)
    j_('theo',P,DOUX(gx=.5),-3.2,2.5); b_('theo',-3.2,2.5,Y,*b)
    if not FIN_(): R=dict(DEB,yaw=-.75,chest=(.05,0,0),head=(0,0,.05),handr=(1.05,-.55,1.55),elbr=(1,.2,-.4),handdr=(.1,-.2,1),handxr=(0,-1,0),mainr='ecartee'); j_('rayan',R,R1.CRI,4.2,-1.0)
    else:
        q=PP['rayan']; R=dict(Coureur(q,'rayan','trot').P(1.4)); R.pop('lag',None); z=R['loc'][2]; R['yaw']=-.45; j_('rayan',R,DOUX(),4.6,-3.2,z)
    lum(0,0,7); return cam_s((.9,-28.,5.0),(.9,0.,5.8),30,['theo','rayan','ballon'])
