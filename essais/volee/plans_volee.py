# ESSAI « reprise de volée » (1/01/2027) : deux images fixes de Yanis, même caméra, sans décor (détouré), pour une animation Kling. Ne sert à aucune vidéo.
import gros_plan as GP
CAM_=dict(cam=(1.0,-19.0,2.3),to=(.75,0.,5.75),lens=31.5,trait=.42,petit=.4,focus=19.,bouge=['yanis','ballon'],scene='nuit',alpha=1,lumiere=(.85,-.35,.40),grain=.62,perso=dict(ombre_douce=.8,gros_force=.9,visage_seul=1,raies_peau=.45,points_k=1.25,serre_k=.55))
def vide_():
    for o in list(bpy.data.objects):
        if o.type in('MESH','CURVE') and o.pass_index>=90 and o.pass_index!=97: o.hide_render=True
def soleil_():
    """soleil couchant derrière lui, à droite de l'image ; ciel violet de l'autre côté"""
    lum(0,0,5,1.); s.key.data.color=(1.,.80,.62); s.key.data.energy*=.85; s.r1.data.color=(1.,.48,.16); s.r2.data.color=(1.,.36,.30); s.r1.data.energy*=1.2; s.r2.data.energy*=.7
def roule_(p,sd,a):
    """tourne le pied autour de son axe talon-pointe"""
    An=Vector(p.world['a',sd]); F_=p.foot[sd][0][0].matrix_world.copy(); ax=(F_.to_3x3()@Vector((0,-1,0))).normalized(); M=Matrix.Translation(An)@Matrix.Rotation(a,4,ax)@Matrix.Translation(-An)
    for o,_ in p.foot[sd]: o.matrix_world=M@o.matrix_world
def yanis_(P,ex,roule=0.,x=0.):
    vide_(); p=GP.visage(P_('yanis',**GP.reglages('yanis'))); [MP.ajoute(p,P['main'+m],(sd,)) for m,sd in(('l',-1),('r',1)) if P['main'+m]=='ecartee']; p=met('yanis',P,ex,x,0.); (roule_(p,1,roule) if roule else None); G['yanis']=VC.capture(p); print('PIED',[round(float(v),2) for v in p.world['a',1]],[round(float(v),2) for v in p.world['a',-1]],flush=True); soleil_(); return p
def v_lever():
    """il lève le ballon du bout du pied, les yeux dessus"""
    P=dict(yaw=.42,hip=(-.10,.10,-.22),hipr=(.02,-.05,0.),chest=(.10,.03,-.06),head=(.40,.02,.16),
        footl=(-.62,.25,0,0,-.30),footr=(.72,-2.25,1.25,-.22,.10),kneer=(.25,-1,.3),kneel=(-.35,-1,0),
        handl=(-1.75,-.55,-2.15),elbl=(-.5,1,-.3),handdl=(-.45,-.12,-.85),handxl=(.20,.93,-.10),mainl='ecartee',handr=(2.10,.55,-1.50),elbr=(.5,1,-.2),handdr=(.78,-.12,-.50),handxr=(-.15,.93,-.15),mainr='ecartee')
    yanis_(P,dict(EX['content'],mw=.20,cl=.02,cr=.05,grin=0,nas=0,bi=.0,lu=.22,ll=.06,gx=.35,gz=-1.25),x=.30); b=tourne_(.42,1.02,-3.05,0); ballon(b[0]+.30,b[1],3.62,rot=(.5,.2,1.1)); return dict(CAM_)
def v_volee():
    """reprise de volée : buste penché, jambe à l'horizontale, le ballon sur le cou-de-pied"""
    P=dict(yaw=-.42,hip=(-.55,.15,-.35),hipr=(-.10,-.62,.10),chest=(.10,-.22,.22),head=(.34,.34,.46),
        footl=(-.45,.20,0,0,-.55),footr=(3.75,-1.55,4.30,.10,1.12),kneer=(.55,-1,.45),kneel=(-.35,-1,0),
        handl=(-1.50,-.75,-1.95),elbl=(-.9,.8,-.2),handdl=(-.50,-.12,-.80),handxl=(.25,.93,-.10),mainl='ecartee',handr=(1.75,.95,.35),elbr=(.2,.6,-.9),handdr=(.55,-.10,.85),handxr=(.1,-.95,-.1),mainr='ecartee')
    p=yanis_(P,dict(EX['content'],mw=.215,mo=.085,ol=1.1,teeth=1.,jaw=.14,grin=.1,nas=0,cl=.0,cr=.0,bi=-.065,bo=.03,ba=-.2,lu=.04,ll=.12,fur=0,gx=1.3,gz=-1.0),roule=.35,x=.05)
    An=p.world['a',1]; F_=np.array(p.foot[1][0][0].matrix_world)[:3,:3]; d=F_@A(0,-1,0); h=F_@A(0,0,1); h=h*A(1,.25,1); h/=np.linalg.norm(h); b=An+d*1.05+h*.80+A(0,.12,0); ballon(float(b[0]),float(b[1]),float(b[2]),rot=(.9,.1,.3)); return dict(CAM_)

def v_foule():
    """silhouettes des vrais persos, une par une, pour le public en ombres"""
    import numpy as np; H={}; C=(0.,-40.,5.); 
    for c,y_,a,b in (('mehdi',.3,'leve','bas'),('rayan',-.3,'hanche','leve'),('sofiane',.2,'tete','tete'),('moussa',-.2,'poing','poing'),('ibrahim',.4,'bas','cri'),('karim',-.4,'hanche','hanche'),('enzo',0.,'bas','montre')):
        for j,(g,d_) in enumerate(((a,b),('bas','bas') if (a,b)!=('bas','bas') else ('leve','leve'))):
            try: G.clear(); [montre_(q,False) for q in PP.values()]; met3(c,dict(yaw=y_*(1-2*j),chest=(.04,.03*(1-2*j),0),head=(.05,0,.15*(1-2*j)),footl=(-.55,.1,0,0,-.2),footr=(.55,-.1,0,0,.2)),'content',0.,0.,L=(g,),R=(d_,)); m=VC.ecran({c:G[c]},C,(0,0,5.),60.,600,800)[c]; H['%s%d'%(c,j)]=m; print('SILH',c,j,int(m.sum()),flush=True)
            except Exception as e: print('RATE',c,repr(e),flush=True)
    np.savez_compressed('/home/claude/footzone/essais/volee/silhouettes.npz',**H); [montre_(q,False) for q in PP.values()]; return v_lever()
