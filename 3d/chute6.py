"""« Il t'a humilié » v2 : la chute de Rayan vers la caméra (A) et son visage au sol (C). Même mécanique que humilie5.py (un décor par plan, reprise).
python3 chute6.py DOSSIER LARGEUR [a0,a5,c3] [--ech 18]   puis   python3 chute6.py DOSSIER style"""
import sys,os,time as _t
import persos; persos.RAYAN['bras']='v2'                                                     # nouveaux designs : yeux en amande, coudes et bras simples (23/12)
ARG=sys.argv[1:]; ECH=18
if '--ech' in ARG: q=ARG.index('--ech'); ECH=int(ARG[q+1]); del ARG[q:q+2]
DOS,MODE=ARG[:2]; os.makedirs(DOS,exist_ok=True); NB=dict(a=13,c=12,d=2); TOUT=[(p,k) for p in 'acd' for k in range(NB[p])]; FIC=lambda p,k,e:'%s/%s%03d.%s'%(DOS,p,k,e)
if MODE=='style':
    sys.argv=['x',DOS]; from style5 import *
    for p,k in TOUT:
        if os.path.exists(FIC(p,k,'jpg')) or not os.path.exists(FIC(p,k,'pkl')): continue
        t=_t.time(); R,c=pickle.load(open(FIC(p,k,'pkl'),'rb')); im=(cl(compose('',k+dict(a=220,c=260,d=300)[p],(R,c)))[...,::-1]*255+.5).astype(np.uint8); cv2.imwrite(FIC(p,k,'jpg'),im,[1,96]); print('STYLE',p,k,round(_t.time()-t,1),flush=True)
    sys.exit()
sys.argv=['x',DOS,MODE]; from film5 import *
sys.stdout.reconfigure(line_buffering=True); from scipy.interpolate import PchipInterpolator as PI_
L0=np.array(r.P(26.5)['loc'])+A(0,14,0); L0=A(L0[0],L0[1],0)
def an(K):
    t=[q[0] for q in K]; f=PI_(t,np.array([np.atleast_1d(np.asarray(q[1],float)) for q in K]),axis=0); return lambda k:(lambda v:float(v[0]) if len(v)==1 else v)(f(min(max(k,t[0]),t[-1])))
# ---- la chute (dessins 0 à 12, 12/s) : il glisse, part en arrière, s'écrase au dessin 5, rebondit, s'étale
TH=an([(0,-.42),(1,-.70),(2,-1.00),(3,-1.27),(4,-1.46),(5,-1.60),(6,-1.50),(7,-1.57),(12,-1.57)])           # bascule du bassin
HZ=an([(0,4.95),(1,4.55),(2,3.95),(3,3.05),(4,2.15),(5,1.14),(6,1.55),(7,1.16),(8,1.13),(12,1.13)])                # hauteur du bassin
HY=an([(0,.35),(1,.75),(2,1.15),(3,1.5),(4,1.8),(5,2.0),(7,2.05),(12,2.05)])                                   # recul
FR=an([(0,(.62,-2.2,.75,-.55)),(1,(.70,-3.0,1.9,-.95)),(2,(.80,-3.25,3.4,-1.25)),(3,(.95,-2.75,4.6,-1.35)),(4,(1.05,-2.4,4.7,-1.4)),(5,(1.15,-2.6,3.9,-1.4)),(6,(1.2,-3.0,3.1,-1.4)),(7,(1.25,-3.0,1.4,-1.35)),(8,(1.3,-2.75,.55,-1.30)),(12,(1.3,-2.75,.55,-1.30))])
FL=an([(0,(-.60,-.6,.10,.35)),(1,(-.62,-1.5,.5,.0)),(2,(-.70,-2.6,1.7,-.6)),(3,(-.80,-2.9,3.2,-1.0)),(4,(-.95,-2.8,3.9,-1.2)),(5,(-1.1,-2.9,3.3,-1.3)),(6,(-1.2,-3.0,2.4,-1.35)),(7,(-1.3,-2.7,1.0,-1.3)),(8,(-1.35,-2.5,.55,-1.25)),(12,(-1.35,-2.5,.55,-1.25))])
HR=an([(0,(2.3,-1.3,-.6)),(1,(2.7,-1.0,-.1)),(2,(2.8,-.5,.35)),(3,(2.85,-.1,.45)),(4,(2.9,.0,.2)),(5,(2.95,-.10,-.25)),(6,(2.8,-.8,-.1)),(7,(2.95,-.06,-.35)),(8,(2.95,-.05,-.4)),(12,(2.95,-.05,-.4))])
HL=an([(0,(-2.4,-1.1,-.3)),(1,(-2.75,-.7,.2)),(2,(-2.8,-.2,.5)),(3,(-2.85,.0,.55)),(4,(-2.9,.0,.35)),(5,(-2.95,-.10,.1)),(6,(-2.8,-.7,.2)),(7,(-2.95,-.06,.05)),(8,(-2.95,-.05,.05)),(12,(-2.95,-.05,.05))])
CRI=dict(bi=.17,bo=.12,ba=.6,lu=.0,ll=.0,es=1.2,mw=.225,mo=.42,ol=1.3,teeth=1,jaw=1,nas=.6); AIE=dict(bi=.12,bo=-.05,ba=-.2,lu=.62,ls=-.1,ll=.42,fur=.8,mw=.25,mo=.20,ol=1.3,teeth=1,jaw=.8,nas=.8,grin=.4); MORT=dict(bi=.09,bo=-.04,ba=-.2,lu=.18,ls=-.12,ll=.12,mw=.17,cl=-.03,cr=-.03,moue=.15,fur=.2,fro=.6,net=1)
def pose_a(k):
    th=TH(k); f=CRI if k<5 else AIE if k<8 else melange(AIE,MORT,min(1,(k-7)/3)); tete=an([(0,.25),(3,.0),(4,-.24),(5,-.16),(6,.08),(7,-.12),(12,-.08)])(k)
    fr,fl=FR(k),FL(k); return dict(loc=tuple(L0),yaw=0.,hip=(0,HY(k),HZ(k)-5.58),hipr=(th,.04,.10),chest=(an([(0,-.25),(3,.10),(5,-.02),(6,.10),(8,0),(12,0)])(k),.05,-.08),head=(tete,.10,.14),face=f,
        footr=(*fr,.25),footl=(*fl,-.30),kneer=(.5,-.6,1.),kneel=(-.5,-.6,1.),handr=tuple(HR(k)),handl=tuple(HL(k)),elbr=(.4,1,-.3),elbl=(-.4,1,-.3),mainr='ouverte',mainl='ouverte')
def pose_c(k):
    """au sol : il fixe le ciel, suit Mehdi du regard, cligne, puis ferme les yeux"""
    P=pose_a(12); f=dict(MORT); k=float(k); c=an([(0,0),(3,0),(4,1),(5,0),(8,0),(10,1),(11,1)])(k); f['lu']=f['lu']*(1-c)+.86*c; f['gx']=an([(0,0),(2,1.5),(5,1.2),(7,0),(11,0)])(k); f['gz']=.2; s_=math.sin(k/12*2*math.pi)
    P.update(face=f,chest=(.02*s_,.05,-.08),head=(-.06+.015*s_,.10,.14+an([(0,0),(2,.10),(6,.06),(8,0),(11,-.05)])(k))); return P
def fuite2(): 
    f0=float(np.array([*O,0])[1]-L0[1]); g0=float(L0[0]-np.array([*O,0])[0]); p=enchainer([course.clip(12,buste=.80,expression='effort')],cap=PI-.10,f0=f0+FM,g0=g0+GM); p['bras_avant']=PM_['bras_avant']; a=Acteur(s.M,O,p); return a,touches.ballon(a,p['touches'])[0]
FM,GM=float(os.environ.get('FM',16.5)),float(os.environ.get('GM',-4.4)); MF,BF=fuite2(); TM0=float(os.environ.get('TM0',12))
E_=lambda n,d:float(os.environ.get(n,d))
def vue_a(): c=L0+A(E_('CX',.9),E_('CY',9.4),E_('CZ',8.2)); return dict(cam=c,to=L0+A(E_('TX',.0),E_('TOY',3.75),E_('TOZ',1.7)),lens=E_('LA',17.4),roulis=E_('RA',.10))
def vue_c():
    s.R.pose(pose_a(12)); h_=np.array(s.R.HD@Vector((0,-.35,-.1))); c=h_+A(E_('DX',.3),E_('DY',.5),E_('DZ',8.)); return dict(cam=c,to=h_+A(.1,-.35,0),lens=E_('LC',47),roulis=E_('RC',PI+.34))
def vue_d():
    c=L0+A(.3,1.6,E_('DDZ',15.)); return dict(cam=c,to=L0+A(0,1.2,0),lens=E_('LD',23),roulis=PI+E_('RD',.34))
VUE={}
def rendre(b_,ech): s.S.cycles.samples=ech; c=s.render(DOS+'/_h.exr',w,h,b_); return lire(DOS+'/_h.exr'),c
def cam_decor(vis):
    for o in DEC: o.visible_camera=vis
def bord(v,L):
    M_=np.array(s.cam.matrix_world); a,up,d=M_[:3,0],M_[:3,1],-M_[:3,2]; k=v['lens']/24*h; P=np.array([p for o in L if not o.hide_render for p in (getv(o)[::30]@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3])])-v['cam']; z=P@d; ok=z>.4; x=w/2+P[ok]@a/z[ok]*k; y=h/2-P[ok]@up/z[ok]*k; m_=10
    return tuple(float(np.clip(q,0,1)) for q in((x.min()-m_)/w,(x.max()+m_)/w,1-(y.max()+m_)/h,1-(y.min()-m_)/h)) if ok.all() else None
def sur(dec,P):
    a=np.clip(P['Combined'][...,3:4],0,1); pl=a[...,0]>.5; R={}
    for k in dec:
        if k=='Combined': R[k]=np.concatenate([P[k][...,:3]+dec[k][...,:3]*(1-a),np.maximum(a,dec[k][...,3:4])],-1)
        elif k in P: R[k]=np.where(pl if dec[k].ndim==2 else pl[...,None],P[k],dec[k])
    return R
def ombre_(v,qui,kz):                                                                        # même ombre que film5, plus courte quand il est couché
    U=[]; T_=(s.R.tout() if 'r' in qui else [])+(s.M.tout() if 'm' in qui else [])
    f=v['to']-v['cam']; f=unit(A(f[0],f[1],0)); rt=A(f[1],-f[0],0); dv=(rt*.55-f*.42)*kz; O_=np.zeros((h*2,w*2),np.uint8); M_=np.array(s.cam.matrix_world); r_,up,d=M_[:3,0],M_[:3,1],-M_[:3,2]; fo=v['lens']/24
    def pr(V): q=V+dv*V[:,2:3]; q[:,2]=.01; q=q-v['cam']; z=np.maximum(q@d,.3); return np.stack([(.5+(q@r_)/z*fo*16/9)*2*w,(.5-(q@up)/z*fo)*2*h],-1)
    for o in [o for o in T_ if not o.hide_render and len(o.data.polygons)>30]+([s.E.ball] if 'm' in qui else []):
        V=getv(o)@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3]; Q=pr(V.astype(float)); me=o.data; n4=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',n4); ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); st_=np.r_[0,np.cumsum(n4)[:-1]]; F=ix[st_[n4>=3][:,None]+np.minimum(np.arange(4)[None],n4[n4>=3][:,None]-1)]
        for q in np.int32(np.clip(Q[F],-4000,8000)*16): cv2.fillConvexPoly(O_,q,255,cv2.LINE_AA,4)
    return cv2.resize(cv2.morphologyEx(O_,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
L_=TOUT if len(ARG)<3 else [(q[0],int(q[1:])) for q in ARG[2].split(',')]
for p,k in L_:
    if os.path.exists(FIC(p,k,'pkl')): continue
    v=VUE.setdefault(p,dict(a=vue_a,c=vue_c,d=vue_d)[p]()); s.camera(v['cam'],v['to'],v['lens'],v['roulis']); lumiere(v); fd='%s/decor_%s.npz'%(DOS,p); t=_t.time()
    if not os.path.exists(fd):
        s.M.visible(False); s.R.visible(False); s.E.ball.hide_render=True; cam_decor(True); P,_=rendre(None,ECH+6); np.savez(fd,**{q:u.astype(np.float32 if q in('Depth','Object Index') else np.float16) for q,u in P.items()}); print('DECOR',p,round(_t.time()-t,1)); t=_t.time()
    dec={q:u.astype(np.float32) for q,u in np.load(fd).items()}; s.R.visible(True); qui='r'; s.R.pose((dict(a=pose_a,c=pose_c,d=lambda k:dict(pose_a(12),face=dict(MORT,gz=.2))))[p](k)); tm=TM0+k; av=False
    if p=='a':
        Pm=MF.P(tm); Pm['lag']=MF.simule(tm-14,tm+.01,[tm])[tm]; s.M.visible(True); s.M.pose(Pm); s.E.ball.matrix_world=BF.mat(tm); z=(np.array(v['cam'])-np.array(Pm['loc']))[1]; av=z>2.6
        s.M.visible(av); s.E.ball.hide_render=not av; qui='mr' if av else 'r'
    else: s.M.visible(False); s.E.ball.hide_render=True
    cam_decor(False); L=list(s.R.tout())+(list(s.M.tout())+[s.E.ball] if av else []); P,c=rendre(bord(v,L),ECH); cam_decor(True); R=sur(dec,P); m_,r_=m.ch,r.ch
    R['Ombre']=ombre_(v,qui,.75 if p=='a' else .30)
    c.update(focus=float(np.linalg.norm(L0+A(0,3,1)-v['cam'])),petit=.35 if p=='a' else 0.,lisse=0. if p=='a' else 1.,t=k/12,fx={},balle=(540,960,1.),v=v); pickle.dump(({'plein':{q:u.astype(np.float32 if q in('Depth','Object Index') else np.float16) for q,u in R.items()}},c),open(FIC(p,k,'pkl'),'wb'),4); print('DESSIN',p,k,round(_t.time()-t,1),'s')
