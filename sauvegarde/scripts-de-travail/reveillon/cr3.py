import sys; sys.argv=['x','apres']; exec(open('/tmp/rv/poses.py').read().split("RES={}")[0]); s.S.cycles.samples=5; import bpy,time; from mathutils.bvhtree import BVHTree; from mathutils import Vector
def vert(o): n=len(o.data.vertices); v=np.empty(3*n,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world); return v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
CAM=[tuple(A(*q)*k) for q in((0,-17,6.8),(-7,-15,7.4),(7,-15,7.4),(0,-16,2.5),(-6,-14,3.2),(6,-14,3.2),(0,-14,12))]
def vu(o,skip=2):
    """part de la main cachée encore visible, et par où"""
    V=[];F=[];n=0
    for q in p.tout():
        if q is o or q.type!='MESH' or q.hide_render: continue
        v=vert(q); f=[tuple(i+n for i in pl.vertices) for pl in q.data.polygons]; V+=v.tolist(); F+=f; n+=len(v)
    T=BVHTree.FromPolygons(V,F); w=vert(o)[::skip*8]; r=[]
    for c in CAM:
        cv=Vector(c); m=0
        for x in w:
            d=cv-Vector(x); L=d.length; h=T.ray_cast(Vector(x),d/L,L); m+=h[0] is None
        r.append(m/len(w))
    return r
o=[o for n,o in p.hand[1] if n=='relax'][0]; rng=np.random.default_rng(2); OPT=dict(handr=(-1.218,-1.016,-1.444),handxr=(0,1,1.325),handdr=(-1,.238,-.072)); B0=dict(BC.CROISES); K=[]; t0=time.time(); i=0
while time.time()-t0<230:
    BST=min(K[1:],key=lambda q:q[0])[2] if len(K)>25 else OPT; q_=.5 if len(K)>60 else 1.
    D={} if i==0 else OPT if i==1 else dict(handr=tuple(A(*BST['handr'])+rng.normal(0,1,3)*(.035,.05,.035)*q_),handxr=(0,1,float(BST['handxr'][2]+rng.normal(0,.35)*q_)),handdr=(-1,float(BST['handdr'][1]+rng.normal(0,.12)*q_),float(BST['handdr'][2]+rng.normal(0,.12)*q_))); P=dict(dict(DEBOUT,**B0),loc=(0,0,0),yaw=0.,face=p.expr('neutre')); P.update(D); p.pose(P); r=vu(o); K.append((sum(r)+2*max(r),r,D)); i+=1
print(i,'essais ; actuel',np.round(K[0][1],3)); K0=K[0]; K.sort(key=lambda q:q[0])
for q in K[:4]: print(round(q[0],3),np.round(q[1],4),{a:tuple(np.round(b,3)) for a,b in q[2].items()})
L=[]
for q in[K0]+K[:3]:
    P=dict(dict(DEBOUT,**B0),loc=(0,0,0),yaw=0.,face=p.expr('neutre')); P.update(q[2]); p.pose(P); s.lights((0,0,8*k),(0,1),.7); G=[]
    for c in CAM[:1]+CAM[3:7]: s.camera(c,(0,-1*k,6.1*k),70); s.render('/tmp/cb.exr',380,380); G.append(np.uint8(np.clip(np.clip(st.load('/tmp/cb.exr')['Combined'][...,:3],0,None)**(1/2.2),0,1)*255)[...,::-1].copy())
    L.append(np.hstack(G)); cv2.imwrite('/tmp/rv/cr2.jpg',np.vstack(L))
P_,i_=BM.prise(p); print('PRISE',{a:(tuple(np.round(b,3)) if not isinstance(b,str) else b) for a,b in P_.items()}); PP=dict(DEBOUT,loc=(0,0,0),yaw=0.,face=p.expr('neutre')); PP.update(P_); p.pose(PP); c=BM.placer(p,s.E.ball); print('ballon',BM.controle(p,c))
