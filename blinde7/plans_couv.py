# Couvertures de « 1 degré » (1/01/2027, étape 3) : un seul sujet en gros, émotion forte, fond simple. À charger après plans_b7.py
GELE=dict(bi=.20,bo=.02,ba=-.42,lu=-.10,ll=.02,es=1.10,mw=.265,mo=.13,ol=1.35,teeth=2,grin=.75,cl=-.05,cr=-.05,jaw=.34,nas=.5,fro=.5)          # il gèle sur place : yeux ronds, sourcils remontés, toutes les dents dehors
def nez_glacon(p):
    """deux petites gouttes gelées sous le nez, côte à côte, de tailles différentes"""
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('goutte')]; HD=np.array(p.HD); t=np.linspace(0,1,10); L=[]
    for x,y,z,h,r in GOUTTES: V=np.c_[x+.008*np.sin(4*t+x*40),np.full(10,y),z-h*t]; L.append(((HD[:3,:3]@V.T).T+HD[:3,3],r*(1-t)**.7+.005))
    B.tubes(L,B.mat('goutte','#a9dcff',rough=.25,spec=.5,emit=.40),'goutte',97,10)
def sourcils_mats(p):
    """sourcils mats : plus de reflet brillant en gros plan"""
    for o in p.face.brow.values(): o.data.materials.clear(); o.data.materials.append(B.mat('sourcil_mat_'+p.c['cle'] if 'cle' in p.c else 'sourcil_mat',p.c.get('hc','#21150f'),rough=1.,spec=0.))
GOUTTES=((-.055,-1.31,-.378,.135,.027),(.040,-1.33,-.385,.080,.020))
_jo=lambda x,y,z:dict(handr=(-x,y,z),handl=(x,y,z),elbr=(.9,.1,-.9),elbl=(-.9,.1,-.9),handdr=(.05,-.10,1),handdl=(-.05,-.10,1),handxr=(.0,-1,-.1),handxl=(.0,-1,-.1),mainl='relax',mainr='relax')
MAINS_G=[_jo(.18,-.92,.62),_jo(.05,-1.02,.85),dict(handr=(.1,-.3,-2.9),handl=(-.1,-.3,-2.9),mainl='relax',mainr='relax'),dict(handr=(-.96,-1.18,-.15),handl=(.96,-1.18,-.15),elbr=(.9,.1,-.9),elbl=(-.9,.1,-.9),handdr=(-.15,-.25,1),handdl=(.15,-.25,1),handxr=(-.2,.95,.2),handxl=(.2,.95,.2),mainl='relax',mainr='relax')]
def k_gele():
    """couverture 1 : le gardien en très gros plan, gelé, les gants sous le menton"""
    enseigne(0); cage(0); p=P_('sofiane',**froid.SOFIANE); X0,Y0=.0,49.; P=dict(DEB,yaw=.06,chest=(.16,.0,-.02),head=(-.02,.02,.05),epaules=.40,regard=(0,.02),**MAINS_G[2]); met('sofiane',P,GELE,X0,Y0); nez_glacon(p); sourcils_mats(p); lum(X0,Y0-1,9,.9); visage(X0,Y0-1.2,9.2,.42); return dict(cam=(X0+.05,Y0-7.1,9.6),to=(X0+.05,Y0,10.34),lens=34,trait=.5,trames=1.,grain=.7,petit=.2,bouge=['sofiane'],lumiere=LUD)
def glacons_semelle(p,sd):
    """petits glaçons pendus à la semelle de la claquette"""
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('glsem')]; V=[]
    for o,v in p.foot[sd]:
        if 'sole' in o.name: V=(np.array(o.matrix_world)[:3,:3]@np.asarray(v,float).T).T+np.array(o.matrix_world)[:3,3]
    if not len(V): return
    C=V-V.mean(0); ax=np.linalg.svd(C,full_matrices=False)[2][0]; u=C@ax; L=[]
    for q,h in((-.86,.30),(-.66,.52),(-.50,.24),(-.28,.40),(-.02,.62),(.16,.28),(.42,.46),(.66,.22),(.84,.34)): m=np.abs(u-q*np.abs(u).max())<.10; w=V[m]; b=w[np.argmin(w[:,2]-.35*(w[:,1]<np.median(w[:,1])))]; t=np.linspace(0,1,9); L.append((np.c_[b[0]+.012*np.sin(5*t+q*9),np.full(9,b[1]),b[2]+.05-h*t],(.045+.05*h)*(1-t)**.75+.005))
    B.tubes(L,B.mat('glsem','#9fd2ff',rough=.12,spec=.9,emit=.50),'glsem',97,9)
CLAQ=dict(chaussettes='#f3f3f0',accessoires=[('numero',11),('claquettes','#1b2233','#e11d2e')])
FIERT=dict(bi=-.02,bo=.05,ba=.10,lu=.30,ll=.18,mw=.25,cr=.15,cl=.08,grin=.35,gx=.0,es=.98)
def k_claquettes():
    """couverture 2 : Yanis, très fier, assis sur le ballon ; la claquette-chaussette gelée en gros, cheville sur le genou"""
    enseigne(0); fins(''); p=P_('yanis',**CLAQ); X0,Y0=.0,0.; q=int(T_+.5); met('yanis',dict(yaw=.10,**POSES_Y[q%len(POSES_Y)]),FIERT,X0,Y0); cheville(p,1,**CHEV[q%len(CHEV)]); glacons_semelle(p,1); ballon(X0+.1,Y0+.25,.64); lum(X0,Y0-2,6,.9); return dict(CAMS_Y[q%len(CAMS_Y)],trait=.42,petit=.2,bouge=['yanis','ballon'],lumiere=LUD)
_a=dict(hip=(0,.25,-3.75),hipr=(-.05,0,0),chest=(.10,.0,.0),head=(.10,.04,.04),epaules=.05,kneel=(-.35,-.3,1.),kneer=(.15,-.3,1.),handr=(-.55,-1.0,-1.35),handl=(.60,-1.15,-1.05),elbr=(1,.1,-.5),elbl=(-1,.1,-.5),handdr=(-1,-.1,.1),handdl=(1,-.1,.1),mainl='relax',mainr='relax')
def cheville(p,sd,al=.65,f=(.0,-.85,.45)):
    """pied dans le prolongement naturel du tibia (jambe à l'horizontale) : la cheville plie de al, les orteils partent vers f"""
    a,k=A(*p.world['a',sd]),A(*p.world['k',sd]); u=(k-a)/np.linalg.norm(k-a); f=A(*f); f=f-u*(f@u); f/=np.linalg.norm(f); t=math.cos(al)*f-math.sin(al)*u; z=math.cos(al)*u+math.sin(al)*f; Y=-t; N_=np.stack([np.cross(Y,z),Y,z],1)
    for o,_ in p.foot[sd]: M=np.array(o.matrix_world); R=M[:3,:3]; e=np.linalg.norm(R[:,2]); Q=np.eye(4); Q[:3,:3]=N_*e; Q[:3,3]=a+(N_@np.linalg.inv(R/e))@(M[:3,3]-a); o.matrix_world=Matrix(Q.tolist())
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('chevj')]; sh=next(o for o,_ in p.foot[sd] if 'shoe' in o.name); th,ph=np.meshgrid(np.linspace(0,np.pi,25),np.linspace(0,2*np.pi,49)[:-1],indexing='ij'); L_=np.stack([np.sin(th)*np.cos(ph)*.285,np.sin(th)*np.sin(ph)*.295,np.cos(th)*.40],-1).reshape(-1,3); ax=u+z; ax/=np.linalg.norm(ax); x_=np.cross(Y,ax); x_/=np.linalg.norm(x_); y_=np.cross(ax,x_); k_=e; W=a+(L_*k_)@np.stack([x_,y_,ax]); nf=48; o=B.obj('chevj',W,[(i*nf+j,i*nf+(j+1)%nf,(i+1)*nf+(j+1)%nf,(i+1)*nf+j) for i in range(24) for j in range(nf)],sh.data.materials[0],sh.pass_index); ba_=next((q_ for q_ in bpy.data.objects if q_.name.split('.')[0]==p.n+'bas'),None) if hasattr(p,'n') else None; print('BAS',ba_,sh.pass_index,flush=True)
    if ba_: o.pass_index=sh.pass_index=ba_.pass_index          # la chaussette recouvre la cheville pliée : plus de trou entre le pied et le tibia
    bpy.context.view_layer.update()
_q4=dict(_a,footl=(-.75,-2.2,0,0,-.20),kneel=(-.25,-.3,1.),chest=(.16,.0,.0),handr=(.55,-1.05,-2.0),elbr=(1,.2,-.3),handdr=(-.5,-.6,-.6),handl=(-.30,-1.15,-2.1),elbl=(-1,.2,-.3),handdl=(.2,-.6,-.7),epaules=.36,kneer=(1.,-.45,.25),footr=(-.80,-2.45,3.02,0,-1.),head=(-.20,.04,.28),regard=(.10,-.06))
POSES_Y=[_q4]; CHEV=[dict(al=.78,f=(.0,-.7,.7))]
CAMS_Y=[dict(cam=(2.3,-10.2,6.8),to=(-.66,0.,5.10),lens=33)]
