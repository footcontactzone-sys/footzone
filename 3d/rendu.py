"""Rendu rapide : décor calculé une fois par plan, puis persos + ballon + ombres dans leur seule zone. Reprend là où il s'est arrêté.
python3 rendu.py DOSSIER LARGEUR [images]"""
import sys,os,pickle,time
from choreo import *; from scene import Scene; import env
import OpenEXR,cv2
D,w=sys.argv[1],int(sys.argv[2]); h=w*16//9; K=eval('list(%s)'%sys.argv[3]) if len(sys.argv)>3 else list(range(36)); os.makedirs(D,exist_ok=True); D=os.path.abspath(D)
s=Scene(16); m,r,b,rap=prepare(s.M,s.R); LM,LR=[a.simule(-14,36,list(range(36))) for a in(m,r)]; print('touches',rap,flush=True)
def lire(p):
    P={}
    for q in OpenEXR.File(p).parts:
        ch=q.channels; k=list(ch)[0].split('.')[1]; P[k]=np.stack([v.pixels for v in ch.values()],-1).astype(np.float32) if len(ch)>1 else list(ch.values())[0].pixels.astype(np.float32)
    return P
def pose(k):
    pl=next(p for p in PLANS if p['k'][0]<=k<p['k'][1])
    for a,l,q in((m,LM,'m'),(r,LR,'r')):
        a.ch.visible(q in pl['qui'])
        if q in pl['qui']: a.ch.pose(dict(a.P(float(k)),lag=l[k]))
    s.E.ball.matrix_world=b.mat(float(k)); s.camera(pl['cam'],pl['to'],pl['lens']); s.lights(tuple(pl['to']),tuple((pl['to']-pl['cam'])[:2]),.80)
    f=unit(A(*(pl['to']-pl['cam'])[:2],0)); c_=A(*pl['to'][:2],5.); env.aim(s.key,c_-f*19-A(f[1],-f[0],0)*15+A(0,0,15),c_); s.key.data.energy=2600*.80*5.2; s.key.data.size=8; return pl
def zone(k,pl):
    """rectangle écran des persos, du ballon et de leurs ombres au sol (marge comprise)"""
    P=[b.pos(float(k))+A(*q)*RB for q in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,1))]
    for a,q in((m,'m'),(r,'r')):
        if q in pl['qui']: P+=list(getv(a.ch.skinned[0]['o'])[::60])+[np.array(a.ch.HD@Vector(v)) for v in((1.3,0,1.6),(-1.3,0,1.6),(0,1.4,1),(0,-1.4,1))]+[a.ch.world['a',sd]+A(*v) for sd in(-1,1) for v in((1.2,1.2,.3),(-1.2,-1.2,-.6),(1.2,-1.2,0),(-1.2,1.2,0))]+[a.ch.world['k',sd] for sd in(-1,1)]+[np.array(o.matrix_world.translation) for sd in(-1,1) for _,o in a.ch.hand[sd]]
    c=unit(pl['to']-pl['cam']); Q=[projeter(pl,p) for p in P]; x=[q[0] for q in Q if q[2]>1]; y=[q[1] for q in Q if q[2]>1]; return max(0,min(x)-.10),min(1,max(x)+.10),max(0,1-max(y)-.035),min(1,1-min(y)+.03)
def ombre(pl):
    """ombre portée au sol, projetée depuis la vraie silhouette (lumière principale, côté caméra à gauche)"""
    f=pl['to']-pl['cam']; f=unit(A(f[0],f[1],0)); rt=A(f[1],-f[0],0); dv=rt*.55-f*.42; O_=np.zeros((h*2,w*2),np.uint8); d=unit(pl['to']-pl['cam']); r_=unit(np.cross(d,[0,0,1])); up=np.cross(r_,d); fo=pl['lens']/24
    def pr(V): q=V+dv*V[:,2:3]; q[:,2]=.01; q=q-pl['cam']; z=q@d; return np.stack([(.5+(q@r_)/z*fo*16/9)*2*w,(.5-(q@up)/z*fo)*2*h],-1)
    L=[s.E.ball]
    for a,q in((m,'m'),(r,'r')): L+=[o for o in a.ch.tout() if not o.hide_render and len(o.data.polygons)>30] if q in pl['qui'] else []
    for o in L:
        V=getv(o)@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3]; Q=pr(V.astype(float)); st=2 if len(o.data.polygons)>6000 else 1; me=o.data; n4=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',n4); ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix)
        if (n4==4).all(): F=ix.reshape(-1,4)
        else: F=np.array([p.vertices[:4] for p in me.polygons if len(p.vertices)==4])
        P_=np.int32(np.clip(Q[F],-4000,8000)*16); area=np.abs((P_[:,2,0]-P_[:,0,0])*(P_[:,3,1]-P_[:,1,1])*1.-(P_[:,3,0]-P_[:,1,0])*(P_[:,2,1]-P_[:,0,1])*1.)
        for p in P_: cv2.fillConvexPoly(O_,p,255,cv2.LINE_AA,4)
    return cv2.resize(cv2.morphologyEx(O_,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
T=[]
for k in K:
    f='%s/%03d'%(D,k)
    if os.path.exists(f+'.npz'): continue
    t0=time.time(); pl=pose(k); n=PLANS.index(pl); fd='%s/decor%d.npz'%(D,n)
    if not os.path.exists(fd):
        t1=time.time(); s.M.visible(0); s.R.visible(0); s.E.ball.hide_render=True; s.S.cycles.samples=28; s.render(D+'/_d.exr',w,h); s.S.cycles.samples=16; s.E.ball.hide_render=False; np.savez(fd,**lire(D+'/_d.exr')); pose(k); print('DECOR',n,round(time.time()-t1,1),'s',flush=True); t0=time.time()
    z=zone(k,pl); c=s.render(D+'/_p.exr',w,h,z); P=lire(D+'/_p.exr'); d=dict(np.load(fd)); x0,x1,y0,y1=int(z[0]*w)+2,int(z[1]*w)-2,int((1-z[3])*h)+2,int((1-z[2])*h)-2; id_=np.round(P['Object Index'])
    # masque : persos + ballon, et là où la lumière du sol a changé (ombres)
    M=np.zeros((h,w),np.float32); p_=P['Combined'][...,:3]; q_=d['Combined'][...,:3]; pr=((id_>=10)&(id_<30))|(id_==97); e=np.abs(cv2.GaussianBlur(p_.mean(-1),(0,0),2.5)-cv2.GaussianBlur(q_.mean(-1),(0,0),2.5))/(cv2.GaussianBlur(q_.mean(-1),(0,0),2.5)+.03); om=cv2.GaussianBlur(np.clip((e-.045)/.05,0,1)*(np.round(d['Object Index'])==90),(0,0),1.6); M[y0:y1,x0:x1]=np.maximum(cv2.dilate(pr.astype(np.uint8),np.ones((3,3),np.uint8)),om)[y0:y1,x0:x1]
    O_={}
    for kk in d: a_=M[...,None] if d[kk].ndim==3 else M; O_[kk]=(d[kk]*(1-a_)+P[kk]*a_ if kk in('Combined',) else np.where((cv2.dilate(pr.astype(np.uint8),np.ones((3,3),np.uint8))[...,None] if d[kk].ndim==3 else cv2.dilate(pr.astype(np.uint8),np.ones((3,3),np.uint8)))>0,P[kk],d[kk])).astype(np.float16 if kk not in('Depth','Object Index') else np.float32)
    O_['Ombre']=ombre(pl).astype(np.float16); c.update(focus=float(np.linalg.norm(m.W(*m.bassin(k),5)-pl['cam'])),petit=1.,t=k/12,plan=n); np.savez(f+'_.npz',**O_); os.rename(f+'_.npz',f+'.npz'); pickle.dump(c,open(f+'.pkl','wb')); T.append(time.time()-t0); print('IMG',k,round(T[-1],1),'s zone %.0f%%'%(100*(z[1]-z[0])*(z[3]-z[2])),flush=True)
if T: print('MOYENNE',round(sum(T)/len(T),2),'s/image sur',len(T))
