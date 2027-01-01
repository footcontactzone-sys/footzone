import sys; sys.argv=['x','apres']; t_=open('/tmp/rv/poses.py').read(); exec(t_[:t_.index("c='mehdi'; s=scene(8)")]); import bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
s=scene(8); L=[]
u_=open('/tmp/rv/cr2.py').read(); 
def vert(o): n=len(o.data.vertices); v=np.empty(3*n,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world); return v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
def vu(p,o,k):
    V=[];F=[];n=0
    for q in p.tout():
        if q is o or q.type!='MESH' or q.hide_render: continue
        v=vert(q); F+=[tuple(i+n for i in pl.vertices) for pl in q.data.polygons]; V+=v.tolist(); n+=len(v)
    T=BVHTree.FromPolygons(V,F); w=vert(o)[::16]; r=[]
    for c in((0,-17,6.8),(-7,-15,7.4),(7,-15,7.4),(0,-16,2.5),(-6,-14,3.2),(6,-14,3.2),(0,-14,12)):
        cv=Vector(tuple(A(*c)*k)); m=0
        for x in w: d=cv-Vector(x); Q_=d.length; m+=T.ray_cast(Vector(x),d/Q_,Q_)[0] is None
        r.append(round(m/len(w),3))
    return r
for c in('mehdi','nassim','kevin','karim','moussa','lucas'):
    s.ball((0,-900,0)); p=perso(c); st=style3(c); k=getattr(p,'k',1.); f=p.expr('neutre'); R=[]
    P=dict(DEBOUT,loc=(0,0,0),yaw=0.,face=f); P.update(BM.prise(p)[0])
    for y in(.1,-.75):
        P['yaw']=y; p.pose(P); b=BM.placer(p,s.E.ball); D=BM.controle(p,b); s.camera((0,-16*k,6.8*k),(0,0,6.3*k),52); s.lights((0,0,8*k),(0,1),.7); cc=s.render('/tmp/c4.exr',500,560); cc.update(focus=16*k,petit=.5,persos=[encrage.infos(p,f)],cle=c,encrage=dict(dosage='moyen',scene='jour'),mesure={}); R.append(cv2.resize((np.clip(st.grade(st.load('/tmp/c4.exr'),cc,3),0,1)*255).astype('uint8')[...,::-1],(750,840)))
    print(c,'ballon : creux',p._contact,'pires',sorted(D.items(),key=lambda q:q[1])[:4],flush=True); s.ball((0,-900,0))
    P=dict(DEBOUT,loc=(0,0,0),yaw=0.,face=f); P.update(BC.CROISES); p.pose(P); o=[o for n,o in p.hand[1] if n=='relax'][0]; print(c,'bras croisés, main cachée visible :',vu(p,o,k),flush=True); s.lights((0,0,8*k),(0,1),.7); cc=s.render('/tmp/c4.exr',500,560); cc.update(focus=16*k,petit=.5,persos=[encrage.infos(p,f)],cle=c,encrage=dict(dosage='moyen',scene='jour'),mesure={}); R.append(cv2.resize((np.clip(st.grade(st.load('/tmp/c4.exr'),cc,3),0,1)*255).astype('uint8')[...,::-1],(750,840)))
    np.save('/tmp/rv/c4_%s.npy'%c,np.array(R)); L.append(np.vstack(R)); cv2.imwrite('/tmp/rv/cr4.jpg',np.hstack(L),[1,93]); [setattr(o,'hide_render',True) for o in p.tout()]
print('FIN',flush=True)
