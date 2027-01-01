import sys; D='/home/claude/footzone/3d'; sys.path[:0]=[D+'/scenes',D+'/persos/groupe5',D+'/persos/groupe4',D+'/persos/groupe3',D+'/persos/groupe2',D+'/decors',D+'/objets',D]
sys.argv=['x','bus','/tmp/x.jpg','0']; import math; import recruteur1 as R1; from recruteur1 import *; import importlib,cv2; from mathutils.bvhtree import BVHTree; from mathutils import Vector; from post import load; import mains_poses as MP
from scipy.optimize import minimize
s=scene(8); p=perso('daron',1); M=importlib.import_module('daron'); MP.ajoute(p,'genou',(1,)) if not any(n=='genou' for n,_ in p.hand[1]) else 0; un=MP.un
P0=dict(M.CORPS,loc=(0,0,0),yaw=0.,face={},hip=(-.02,.38,-.92),chest=(.64,.03,.07),head=(-.55,.05,-.12)); P=attrape(p,P0); p.pose(dict(P)); bpy.context.view_layer.update()
V=[];F=[];n=0
for q in p.skinned:
    o=q['o']
    if o.hide_render or 'pant' not in o.name.lower() and 'bas' not in o.name.lower() and 'legs' not in o.name.lower(): continue
    v=np.array([o.matrix_world@x.co for x in o.data.vertices]); V+=[tuple(x) for x in v]; F+=[tuple(i+n for i in f.vertices) for f in o.data.polygons]; n+=len(v); print('jambe',o.name,len(v))
print([q['o'].name for q in p.skinned]); T=BVHTree.FromPolygons(V,F); K=np.array(p.world['k',1]); H=np.array(p.world['h',1]); An=np.array(p.world['a',1]); W0=np.array(next(o for n,o in p.hand[1] if n=='ouverte').matrix_world); print('K',K,'H',H,'A',An,'poignet',W0[:3,3],'Rouv',W0[:3,:3].round(2).tolist(),'echelle',p.k)
k=float(np.linalg.norm(W0[:3,0])); v,f,co,al=MP.gauche(MP.poses()['genou'],.012); v=v[::3]; pal=v[(v[:,1]<.0)]
def dist(X):
    r=[]
    for x in X:
        c,nn,i,d=T.find_nearest(Vector(x)); r.append(d if (Vector(x)-c).dot(nn)>0 else -d)
    return np.array(r)
def Rm(a): d=un(A(a[0],a[1],-1.)); return MP.oriente(d,A(a[2],1,a[3]))
tips=[MP.A(0,0,0)]
def cout(q,dit=False):
    R=Rm(q[3:]); X=q[:3]+(pal[::4]@R.T)*k; d=dist(X)/k; pen=np.clip(-d-.012,0,None); z=pal[::4][:,2]; g=lambda a,b:np.clip(d[(z<b)&(z>a)].min() if ((z<b)&(z>a)).any() else 0,0,None)
    c=40*pen.sum()/len(d)*10+3*(g(-.55,-.35)+g(-.8,-.6)+g(-1.05,-.85))+.4*((q[3]+.22)**2)+.6*((q[0]-K[0]+.02)/k)**2+.5*((q[2]-K[2]-.76*k)/k)**2+.05*(q[5]**2)
    if dit: print('pen max %.3f'%(-d.min()),'contacts',g(-.55,-.35),g(-.8,-.6),g(-1.05,-.85))
    return c
best=None
for y in(-.45,-.35,-.6):
  for t in(-.1,.15,-.3):
    q0=np.r_[K+A(.0,y,.72*k),-.22,t,0,0]; r=minimize(cout,q0,method='Nelder-Mead',options=dict(maxiter=350,initial_simplex=np.vstack([q0]+[q0+np.eye(7)[i]*(.08 if i<3 else .15) for i in range(7)])))
    if best is None or r.fun<best.fun: best=r
    print(round(r.fun,4),r.x.round(3).tolist(),flush=True)
q=best.x; cout(q,True); np.save('/tmp/ge.npy',np.r_[q,K])
def rendu(P,yaw,nom):
    s.camera(*[tuple(x) for x in nom[1]],nom[2]); s.lights((0,0,6),(0,1),.9); s.render('/tmp/ge.exr',560,560); a=load('/tmp/ge.exr'); im=np.clip(a['Combined'][...,:3],0,1)**.45; i=np.round(a['Object Index']); e=cv2.morphologyEx(np.float32(i),cv2.MORPH_GRADIENT,np.ones((2,2)))>0; im[e]=0; return np.uint8(im*255)[...,::-1]
Q=bras(p,dict(P0,mainr='genou') if 0 else {**{a:b for a,b in P0.items() if a!='vers'},'mainr':'genou'},'r',q[:3],Rm(q[3:]),A(1,.75,.1)); print({a:np.round(Q[a],3).tolist() for a in('handr','handdr','paumer','elbr')}); p.pose(dict(Q)); C=np.linalg.inv(np.array(p.B['chest'])); 
C_=C[:3,:3]; print('VERS',np.round((q[:3]-K)/p.k,3).tolist(),'HANDD',np.round(C_@-Rm(q[3:])[:,2]*9,3).tolist(),'HANDX',np.round(C_@-Rm(q[3:])[:,1],3).tolist())
im=[]
for ya in(0,.6,-.7): c=K+A(0,0,.05); d=A(math.sin(ya),-math.cos(ya),.08)*14; im.append(rendu(Q,0,('',(c+d,c),110)))
im.append(rendu(Q,0,('',(A(0,-26,8),A(0,0,5.5)),38)))
cv2.imwrite('/tmp/a.png',np.hstack(im))
