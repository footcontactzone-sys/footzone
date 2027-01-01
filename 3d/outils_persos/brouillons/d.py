import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/filles']; from garcons import *; import persos_base as PB
B.bpy.ops.wm.read_factory_settings(use_empty=True); p=perso('lucas'); f=PB.Char.coudes
for av in(1,0):
    PB.Char.coudes=(lambda s,q,v,out,Mx,b:out) if av else f
    p.pose(dict(loc=(0,0,0),handr=(.35,-.75,-.55),elbr=(1,.1,-1)))
    q=next(q for q in p.skinned if q['o'].name.split('.')[0]==p.n+'bras'); J=p.J; u=B.unit(J['e',1]-J['s',1]); d=q['v']-J['e',1]; t=d@u; r0=np.linalg.norm(d-np.outer(t,u),axis=1); m=(abs(t)<.10)&(r0<.6)&(q['v'][:,0]>.6); U=np.array(p.B['up',1]); F=np.array(p.B['fore',1]); E=U[:3,:3]@J['e',1]+U[:3,3]; E2=F[:3,:3]@J['e',1]+F[:3,3]; v=B.getv(q['o']); r=np.linalg.norm(v[m]-E,axis=1)/np.linalg.norm(d[m],axis=1); print(m.sum(),E,E2,np.percentile(r,[1,3,20,50,80,99]).round(2)); i=q['B'].index(('up',1)); print(J['e',1],q['W'][m][:,[i,q['B'].index(('fore',1))]][:4])
print('---'); import inspect; o=PB.Char.coudes
def tr(s,q,v,out,Mx,b):
    a=out.copy(); r=o(s,q,v,out,Mx,b); print(q['o'].name,q['B'],np.abs(r-a).max(),b['e',1]); return r
PB.Char.coudes=tr; p.pose(dict(loc=(0,0,0),handr=(.35,-.75,-.55),elbr=(1,.1,-1)))
q=next(q for q in p.skinned if q['o'].name.split('.')[0]==p.n+'bras'); print(q['W'].sum(1).min())
print('===='); U=np.array(p.B['up',1])[:3,:3]; F=np.array(p.B['fore',1])[:3,:3]; R=F@U.T; print(R.round(3),np.trace(R)); print('pole effect')
