"""Persos 3D dans un vrai plan filmé. La pelouse filmée est suivie image par image, la caméra 3D refait exactement le même mouvement.
python3 vraie.py DOSSIER [images] : calcule les persos ; vraie_montage.py les pose sur le vrai plan"""
import sys,pickle,time; ARG=sys.argv[:]; sys.argv=['x',ARG[1],'720']
from film5 import *; import film5 as F
VR='/tmp/vr/'; H_=np.load(VR+'H6.npy'); REF=84; ECH=10.2/1.80                    # 10,2 unités = 1,80 m
f0=1762.; pitch=math.atan((960-848)/f0); HC=1.76*ECH                              # focale et horizon lus sur les lignes blanches, téléphone à 1,76 m
ANG,DIST,X0=65.,29.5,600.                                                         # d'où on regarde l'action, distance du duel, place du duel dans l'image
a=math.radians(ANG); P0=W_(29.,.3,0.); C=W_(29.+DIST*math.sin(a),.3-DIST*math.cos(a),HC)
d=unit(P0-A(C[0],C[1],0.)); y=math.atan((X0-540)/f0); R2=np.array([[math.cos(y),-math.sin(y),0],[math.sin(y),math.cos(y),0],[0,0,1]]); d=R2@d
fw=d*math.cos(pitch)-A(0,0,math.sin(pitch)); rt=unit(np.cross(fw,[0,0,1])); up=np.cross(rt,fw)
K=np.array([[f0,0,540],[0,f0,960],[0,0,1.]]); R=np.stack([rt,-up,fw]); G=K@np.c_[R[:,0],R[:,1],-R@C]
def pose(k):
    """caméra de l'image filmée k (k peut être entre deux images)"""
    i=int(np.clip(k,0,len(H_)-1)); B=np.linalg.inv(K)@np.linalg.inv(H_[i])@G; B/=(np.linalg.norm(B[:,0])+np.linalg.norm(B[:,1]))/2
    if B[2]@A(P0[0],P0[1],1)<0: B=-B
    U,S,V=np.linalg.svd(np.c_[B[:,0],B[:,1],np.cross(B[:,0],B[:,1])]); Rk=U@np.diag([1,1,np.linalg.det(U@V)])@V; Ck=-Rk.T@B[:,2]; return Rk,Ck,S
Z=1.32; CW,CH=1080/Z,1920/Z; CX,CY=175.,330.                                     # recadrage (coin haut gauche) dans l'image 1080x1920
# temps : t du mouvement (12 par seconde), ralenti x2 pendant le passement et le crochet
TS=[]; t_=5.
while t_<33.: TS.append(t_); t_+= .25 if 16.75<=t_<26.5 else .5                     # une valeur par image de la vidéo (24/s)
def plaque(t): return (t-5.)/12*60+6                                              # image filmée (60/s) correspondante
def cam_blender(k):
    Rk,Ck,_=pose(k); M=np.eye(4); M[:3,0]=Rk[0]; M[:3,1]=-Rk[1]; M[:3,2]=-Rk[2]; M[:3,3]=Ck; c=s.cam.data; s.cam.matrix_world=Matrix(M.tolist()); c.lens=f0*Z/1920*24
    cx,cy=(540-CX)*Z,(960-CY)*Z; c.shift_x=-(cx-540)/1920; c.shift_y=(cy-960)/1920; return Rk,Ck
def proj(Rk,Ck,V):
    q=(np.asarray(V,float)-Ck)@Rk.T; z=np.maximum(q[:,2],.3); return np.c_[(q[:,0]/z*f0+540-CX)*Z,(q[:,1]/z*f0+960-CY)*Z],q[:,2]
def jour():
    """lumière d'un ciel couvert"""
    b=bpy.data.worlds['w'].node_tree.nodes['Background']; b.inputs[0].default_value=(.80,.88,1.,1); b.inputs[1].default_value=.62; M=A(*P0[:2],5.)
    for l in(s.r1,s.r2,s.sun,s.sun2): l.data.energy=0
    env.aim(s.key,M+A(*(C-P0)[:2],0)*.7+rt*-16+A(0,0,34),M); s.key.data.energy=52000; s.key.data.size=22; s.key.data.color=(1.,.97,.92)
def ombre_sol(Rk,Ck,W1=1080,H1=1920):
    """deux ombres de ciel couvert : contact sous les pieds, et grande ombre douce"""
    O1,O2=np.zeros((H1//2,W1//2),np.uint8),np.zeros((H1//2,W1//2),np.uint8); L=[s.E.ball]+[o for a_ in(s.M,s.R) for o in a_.tout() if not o.hide_render and len(o.data.polygons)>30]
    for o in L:
        V=getv(o)@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3]; me=o.data; n4=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',n4); ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix)
        FF=ix.reshape(-1,4) if (n4==4).all() else np.array([p.vertices[:4] for p in me.polygons if len(p.vertices)==4])
        if len(FF)==0: continue
        FF=FF.astype(int)
        for O_,dv,zm in((O1,A(.05,.05,0),1.3),(O2,rt*.30,99.)):
            S=V.copy().astype(float); bas=(S[:,2]<zm); S+=dv*S[:,2:3]; S[:,2]=.01; q,z=proj(Rk,Ck,S); ok=bas[FF].all(1)&(z[FF]>1).all(1)
            for p in np.int32(np.clip(q[FF[ok]]/2,-3000,3000)*16): cv2.fillConvexPoly(O_,p,255,cv2.LINE_AA,4)
    g=lambda O_,q:cv2.resize(cv2.GaussianBlur(O_.astype(np.float32)/255,(0,0),q),(W1,H1)); return np.stack([g(O1,3.),g(O2,11.)],-1)
decor(False); jour(); s.S.cycles.samples=14
LAGS={q:a_.simule(-14.,34.,sorted(set(TS))) for a_,q in((m,'m'),(r,'r'))}
def place(t):
    for a_,q in((m,'m'),(r,'r')): P=a_.P(float(t)); P['lag']=LAGS[q][t]; a_.ch.pose(P)
    s.E.ball.matrix_world=b.mat(float(t)); s.E.ball.hide_render=False
if __name__=='__main__':
    L=list(range(0,len(TS),2)) if len(ARG)<3 else eval(ARG[2]); print(len(TS),'images,',len(L),'dessins'); T0=time.time()
    for n in L:
        o='%s/%03d.pkl'%(D,n)
        if os.path.exists(o): continue
        if time.time()-T0>560: print('PAUSE'); break
        t=TS[n]; t0=time.time(); place(t); Rk,Ck=cam_blender(plaque(t)); bpy.context.view_layer.update()
        vis={}
        for a_,q in((s.M,'m'),(s.R,'r')):
            V=np.vstack([getv(o_)[::30]@np.array(o_.matrix_world)[:3,:3].T+np.array(o_.matrix_world)[:3,3] for o_ in a_.tout() if not o_.hide_render]); p_,z_=proj(Rk,Ck,V); vis[q]=(p_,z_)
        Q=np.vstack([p_[z_>1.5] for p_,z_ in vis.values()]+[proj(Rk,Ck,np.array([np.array(b.pos(t))+A(*u)*.9 for u in np.ndindex(2,2,2)]+[np.array(b.pos(t))-A(*u)*.9 for u in np.ndindex(2,2,2)]))[0]])
        x0,x1,y0,y1=np.clip((Q[:,0].min()-14)/1080,0,1),np.clip((Q[:,0].max()+14)/1080,0,1),np.clip((Q[:,1].min()-14)/1920,0,1),np.clip((Q[:,1].max()+14)/1920,0,1)
        c=s.render(D+'/_v.exr',w,h,(float(x0),float(x1),float(1-y1),float(1-y0))); P=lire(D+'/_v.exr')
        foc=float(np.linalg.norm(np.array(s.M.B['pelvis']@Vector((0,0,5.4)))-Ck)); c.update(focus=foc,petit=1.,lisse=0.,t=0.,fx={},cam=np.array(s.cam.matrix_world),lens=s.cam.data.lens)
        pickle.dump(({k:v.astype(np.float32 if k in('Depth','Object Index') else np.float16) for k,v in P.items()},c,ombre_sol(Rk,Ck),dict(t=t,k=plaque(t),R=Rk,C=Ck)),open(o,'wb'),4); print(n,'t',t,{q:(p_[:,0].min().round(),p_[:,0].max().round(),p_[:,1].min().round(),p_[:,1].max().round()) for q,(p_,z_) in vis.items()},round(time.time()-t0,1),'s',flush=True)
    else: print('FINI')
