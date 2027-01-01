# « Blindé 7 » : plans 3D (1/01/2027). À charger dans anim.py : {"plus":["…/blinde7/plans_b7.py"]}. Faits : b_debut, b_gardien, b_fin (images à valider). À faire après le « go » de Kilyan : Yanis en claquettes-chaussettes, passes avec un bonnet, tram, téléphone.
import sys; sys.path.insert(0,ICI_S+'/../3d/persos'); sys.path.insert(0,ICI_S+'/../blinde7'); import froid_b7 as froid; importlib.reload(froid) if 'FROID_' in globals() else None; FROID_=1
froid.tenue_froid()
def menage(c):
    if c not in PP: IDS.pop(c,None); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith(c+'_')]; [bpy.data.materials.remove(m) for m in list(bpy.data.materials) if m.name.startswith(c+'_')]
menage('sofiane')
sys.path.insert(0,ICI_S+'/../blinde7'); import sourcils_b7 as sourcils; importlib.reload(sourcils)
GIVRE=dict(sofiane=.30)          # poils des sourcils blanchis par le froid
def soigne(*L,**k):
    """détails validés le 1/01 : sourcils fins à vrais poils, plis du sourire fins et couleur de peau. À appeler juste après met(), pour les persos vus de près"""
    for c in L: sourcils.plis(PP[c]); sourcils.poser(PP[c],B,**dict(dict(givre=GIVRE.get(c,0.)),**k))
def lumiere_froide(k=.30):
    """contre-jours bleu nuit, faibles : plus de vert ni de rose sur les persos (Kilyan, 1/01, 12 h 55). À appeler après lum()"""
    for l,c,e in((s.r1,(.50,.66,1.),4200),(s.r2,(.72,.80,1.),3400)): l.data.color=c; l.data.energy=e*k
def lisse_flancs(p,n=90):
    """le maillot sur les côtés du torse : plus de bosse ni de creux sous le bras"""
    import scipy.sparse as sp; q=next(q for q in p.skinned if q['kind']=='top'); me=q['o'].data; V=np.empty(3*len(q['v']),np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); ix=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',ix); e=ix.reshape(-1,2); e=np.vstack([e,e[:,::-1]]); M=sp.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(V),len(V))); M=sp.diags(1/np.maximum(np.asarray(M.sum(1)).ravel(),1))@M; r=q['v']; ss_=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); w=(.6*ss_(.55,.80,np.abs(r[:,0]))*ss_(1.45,1.20,np.abs(r[:,0]))*ss_(5.35,5.7,r[:,2])*ss_(7.45,7.05,r[:,2]))[:,None]
    for _ in range(n): V=V+w*(M@V-V)
    me.vertices.foreach_set('co',np.float32(V).ravel()); me.update()
def glace_sofiane(p):
    """une seule petite goutte gelée qui sort d'une narine, trois mini glaçons au bord de la capuche, en haut (peints après le style : glace2d.py)"""
    o=next(o for o in p.face.parts if o.name.split('.')[0].endswith('bordc')); v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); R=v.reshape(-1,12,3).astype(float); C=R.mean(1); h=C[:,2]>C[:,2].mean(); L=[('sofiane',NARINE,.135,.036,'goutte',.003)]
    for x,l,r in MINI: i=int(np.argmin(np.abs(C[:,0]-x)+9*(~h))); q=R[i][np.argmin(R[i][:,2]+.35*R[i][:,1])]; L.append(('sofiane',(float(q[0]),float(q[1]),float(q[2])+.022),l,r,'glacon',.006))
    return L
NARINE=(-.062,-1.02,-.478); MINI=((-.25,.120,.020),(-.03,.175,.027),(.19,.095,.018))
def b_essai():
    p=P_('sofiane',**froid.SOFIANE); P=dict(DEB,yaw=(-.3,.0,.75,3.14)[int(T_+.5)%4]); met('sofiane',P,'neutre',0.,0.); lum(0,0,8); return dict(cam=(0.,-22.,8.2),to=(0.,0.,6.2),lens=34,trait=.42,petit=.2,bouge=['sofiane'])

HUG=dict(handr=(-.52,-1.00,-1.55),handl=(.55,-1.18,-1.25),elbr=(1,.10,-.55),elbl=(-1,.10,-.55),handdr=(-1,-.12,.12),handdl=(1,-.12,.15),mainl='relax',mainr='relax')          # il se serre dans ses bras
def b_visage():
    p=P_('sofiane',**froid.SOFIANE); P=dict(DEB,yaw=(.12,-.5,.12)[int(T_+.5)%3],chest=(.10,0,0),head=(.02,.05,0),epaules=.26,**HUG); met('sofiane',P,GEL,0.,0.); lum(0,0,9); return dict(cam=(0.,-10.5,9.2),to=(0.,0.,8.6),lens=34,trait=.42,petit=.2,bouge=['sofiane'])
GEL=dict(bi=.10,bo=-.03,ba=-.30,lu=.14,ll=.20,mw=.215,mo=.045,ol=1.1,teeth=2,grin=.35,cl=-.025,cr=-.025,jaw=.05,nas=.3)          # il a froid : sourcils relevés au milieu, dents serrées
# ------------------------------------------------------------------ LA CAGE : filet, glaçons à la barre, panneau FootZone pendu au filet (vide en 3D : le vrai logo est posé au montage)
import hashlib; CAGE_=dict(x0=-7.80,x1=.60,z0=4.66,z1=8.16,y=54.3); CX_=(CAGE_['x0']+CAGE_['x1'])/2
def decor_cage(panneau):
    y0,GW_,GH_=52.,8.6,10.6; pr=np.array([(y0,GH_),(y0+1.4,GH_-.10),(y0+2.6,GH_-.45),(y0+3.3,GH_-1.4),(y0+5.3,0.)]); l=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; su=lambda u:np.c_[np.interp(u,l,pr[:,0]),np.interp(u,l,pr[:,1])]; pas=.62; r=.026; T=[]
    U=np.linspace(0,l[-1],60); q=su(U); X=np.linspace(-GW_,GW_,int(2*GW_/pas)+1); sg=lambda x,y,z:.10*np.sin(x*.9+1)*np.sin(np.clip((y-y0)/5.3,0,1)*np.pi)
    for x in X: T.append((np.c_[np.full(60,x),q[:,0]+sg(x,q[:,0],0),q[:,1]],r))
    for u in np.arange(pas,l[-1],pas): p_=su(np.full(60,u)); xx=np.linspace(-GW_,GW_,60); T.append((np.c_[xx,p_[:,0]+sg(xx,p_[:,0],0),p_[:,1]-.05*np.sin(xx*2.1)**2],r))
    for sd in(-1,1):          # les deux côtés
        for y in np.arange(y0+pas,y0+5.2,pas): zt=np.interp(y,pr[:,0],pr[:,1]); T.append((np.array([(sd*GW_,y,0),(sd*GW_,y,zt)]),r))
        for z in np.arange(pas,GH_,pas): yb=np.interp(-z,-pr[:,1],pr[:,0]); T.append((np.array([(sd*GW_,y0,z),(sd*GW_,yb,z)]),r))
    B.tubes(T,B.mat('filetb','#dfeaf7',rough=.8,emit=.22),'filetb',93,5); tube([([(-GW_,y0,GH_),(-GW_,y0+2.4,GH_-.4),(-GW_,y0+5.3,0)],.10),([(GW_,y0,GH_),(GW_,y0+2.4,GH_-.4),(GW_,y0+5.3,0)],.10)],1,B.mat('arcb','#e8eef5',rough=.5),'arcb',92)
    rg=np.random.default_rng(4); G_=[]          # glaçons sous la barre : par paquets, jamais réguliers
    x=-GW_+.3
    while x<GW_-.2:
        h=float(rg.uniform(.22,.60) if rg.random()<.62 else rg.uniform(.70,1.25)); e=.050+.055*h; n=9; t=np.linspace(0,1,n); G_.append((np.c_[x+.02*np.sin(5*t+x),np.full(n,y0-.02),GH_-.20-h*t],e*(1-t)**.75+.006)); x+=float(rg.uniform(.16,.40) if rg.random()<.7 else rg.uniform(.6,1.1))
    B.tubes(G_,B.mat('glacon','#9fd2ff',rough=.12,spec=.9,emit=.50),'glacon',93,8)
    if panneau:
        x0,x1,z0,z1,y=[CAGE_[k] for k in('x0','x1','z0','z1','y')]; cx,cz=(x0+x1)/2,(z0+z1)/2; w,h=(x1-x0)/2,(z1-z0)/2; m_=B.mat('panfz','#060a2e',rough=.95,spec=.05); b_=m_.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value=(*B.lin('#2b3bd6'),1); b_.inputs['Emission Strength'].default_value=.85
        Q=[boxo('panfz',(0,0,0),(2*w,.14,2*h),m_,126)]; bo=B.mat('panfzb','#f4f7fb',rough=.7,emit=.30); Q+=[boxo('panfzb',c,s_,bo,127) for c,s_ in(((0,-.05,h),(2*w+.22,.22,.22)),((0,-.05,-h),(2*w+.22,.22,.22)),((-w,-.05,0),(.22,.22,2*h-.22)),((w,-.05,0),(.22,.22,2*h-.22)))]
        co=B.mat('panfzc','#e9d9b0',rough=.9); Q+=[tube([([(a*w*.80,0,h),(a*w*.74,.05,h+GH_-.35-z1)],.055)],1,co,'panfzc',128,1) for a in(-1,1)]          # deux ficelles nouées au filet
        for o in Q: o.matrix_world=Matrix.Translation((cx,y,cz))@Matrix.Rotation(-.022,4,'Y')
    return {}
def cage(pan):
    v=hashlib.md5(open(ICI_S+'/../blinde7/plans_b7.py').read().split('# ------------------------------------------------------------------ LA CAGE')[1].split('def cage')[0].encode()).hexdigest()[:6]; k='cage%d'%pan
    if FINS.get(k,(0,0,0))[2]!=VERS or CONT.get(k)!=v: [[bpy.data.objects.remove(o) for o in FINS.pop(k)[1]] if k in FINS else 0]; CONT[k]=v
    fins(k,lambda:decor_cage(pan))
KV_=.42; LUD=(-.85,.60,.40)
PARLE=dict(GEL,mo=.14,jaw=.30,teeth=2,grin=.30,ol=1.25,mw=.20)
def visage(x,y,z,k=1.):
    """petite lumière douce devant lui, à hauteur du visage : le bord de la capuche ne fait plus d'ombre sur ses yeux et sa bouche"""
    if 'LVI' not in globals() or globals()['LVI'].name not in bpy.data.objects: globals()['LVI']=env.light('lvisage',(0,0,0),(0,0,0),100,(1,.95,.90),3.); LVI.visible_camera=False
    import mathutils; a=A(x-.8,y-7.5,z+.6); b=A(x,y,z); LVI.location=a; LVI.rotation_euler=mathutils.Vector(b-a).to_track_quat('-Z','Y').to_euler(); LVI.data.energy=900*k
def b_gardien():
    """gros plan : il se serre dans ses bras, il grelotte : « Je plonge pas, moi. »"""
    enseigne(0); cage(0); P_('sofiane',**froid.SOFIANE); X0,Y0=.0,49.; P=dict(DEB,yaw=.10,chest=(.14,.0,-.03),head=(.0,.02,.06),epaules=.34,regard=(0,-.02),**SERRE); p=met('sofiane',P,PARLE,X0,Y0); soigne('sofiane'); lum(X0,Y0-1,9,.9); lumiere_froide(); visage(X0,Y0-1.2,9.2,KV_); return dict(cam=(X0+.1,Y0-13.,9.3),to=(X0+.1,Y0,8.75),lens=29,trait=.5,trames=1.,grain=.8,petit=.2,bouge=['sofiane'],lumiere=LUD,glace=glace_sofiane(p))
SERRE=dict(handr=(-.30,-1.34,-.98),handl=(.42,-1.52,-1.62),elbr=(1,.05,-.65),elbl=(-1,-.30,-.50),handdr=(-.92,-.12,.40),handdl=(.95,-.10,.30),mainl='relax',mainr='relax')          # les deux gants l'un sur l'autre, contre la poitrine
BOULE=dict(yaw=.14,hip=(0,.55,-4.95),hipr=(.02,0,0),chest=(.78,.0,.0),head=(-.64,.04,.05),epaules=.30,footl=(-.36,-1.40,0,0,-.10),footr=(.38,-1.52,0,0,.12),kneel=(-.12,-.6,1.),kneer=(.12,-.6,1.),handr=(-.25,-2.45,.75),handl=(.55,-1.85,.10),elbr=(1,.1,-.35),elbl=(-1,.1,-.35),handdr=(-1,-.10,.15),handdl=(1,-.10,.15),mainl='relax',mainr='relax')          # ses bras font le tour de ses genoux, les deux gants devant les tibias (rien ne se traverse)
VB_=[]
def b_fin():
    """la fin : en boule dans sa cage, panneau FootZone pendu au filet : « Fermez la cage, y'a un courant d'air. »"""
    enseigne(0); cage(1); X0,Y0=CX_-.1,51.6; p=P_('sofiane',**froid.SOFIANE); met('sofiane',dict(BOULE,**(VB_[int(T_+.5)%len(VB_)] if VB_ else {})),PARLE,X0,Y0); soigne('sofiane'); lum(X0,Y0-4,8,.9); lumiere_froide(); visage(X0,Y0-1.4,4.3,KV_)
    OS_=ombres([(X0,Y0+.3,2.7,2.0,0.),(X0,Y0-1.3,1.9,1.3,0.)]+ombres_debout('sofiane',1.45)); return dict(ombres_sol=OS_,cam=(CX_,Y0-26.,9.8),to=(CX_,Y0,6.3),lens=33,trait=.36,trames=.8,bouge=['sofiane'],lumiere=LUD,glace=glace_sofiane(p))

DEBUT_=dict(T0=26.6,n=18,fps=24)
TETE_={}; BRASK_=dict(handl=(-.25,-.5,.4),handr=(.12,-.62,.34));          # ses mains devant lui, pas de trou entre le bras et la veste
DROIT_=.62; GX_=1.9          # part du torse redressée ; place du gardien au fond
def pose_droit(c,z,t,cl,ex=None,k=None):
    """pose_joueur, torse plus droit (Kilyan, 1/01 : « Karim est trop penché »)"""
    k=DROIT_ if k is None else k; P0=z.P
    def P(u): q=dict(P0(u)); h,c_,t_=q.get('hipr',(0,0,0)),q.get('chest',(0,0,0)),q.get('head',(0,0,0)); dh,dc=h[0]*k*.75,c_[0]*k; q['hipr']=(h[0]-dh,h[1]*(1-.5*k),h[2]); q['chest']=(c_[0]-dc,c_[1]*(1-.5*k),c_[2]); q['head']=(t_[0]+(dh+dc)*.80,t_[1],t_[2]); [q.__setitem__(a_,tuple(np.array(q[a_],float)+A(*d_))) for a_,d_ in BRASK_.items() if a_ in q and k]; q['head']=tuple(float(u)+float(v) for u,v in zip(q['head'],TETE_.get(c,(0,0,0)))); return q
    print('TORSE',c,{a_:tuple(round(float(v),2) for v in P0(t)[a_]) for a_ in('handl','handr','elbl','elbr') if a_ in P0(t)},[round(float(v),2) for v in(*P0(t).get('hipr',(0,0,0)),*P0(t).get('chest',(0,0,0)),*P0(t).get('head',(0,0,0)))],flush=True) if k else 0
    z.P=P
    try: pose_joueur(c,z,t,cl,ex)
    finally: del z.P
def b_debut():
    """première image : ça joue vraiment, il fait un degré ; tout au fond, le gardien en doudoune"""
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0]=='bonnet']; enseigne(0); cage(0); a,b,ba,cl=dribble('karim','nassim',**DEBUT_); t=DEBUT_['T0']+T_*12; pose_droit('karim',a,t,cl,R1.RI if t>25.5 else None); pose_droit('nassim',b,t,cl,None,0.); s.E.ball.matrix_world=ba.mat(float(min(cl,key=lambda v:abs(v-t)))); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64)
    P_('sofiane',**froid.SOFIANE); met('sofiane',dict(DEB,yaw=.05,chest=(.12,.0,-.03),epaules=.34,**SERRE),GEL,GX_,39.); lum(0,-6,7); lumiere_froide(); visage(0,-900,0,0.); return dict(cam=(1.70,-41.,8.4),to=(1.70,-9.,7.35),lens=37.5,trait=.36,bouge=['karim','nassim','ballon'],lumiere=LUD)
