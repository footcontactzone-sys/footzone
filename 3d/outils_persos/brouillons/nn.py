import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from voir2 import *
B.bpy.ops.wm.read_factory_settings(use_empty=True); p=perso('moussa'); q=next(q for q in p.skinned if q['o'].name.startswith('moussa_top')); v=q['v']; n=q['n']; m=(v[:,2]>5.05)&(v[:,2]<5.3)&(abs(v[:,0])<1.3); d=v[m]-[0,.03,0]; d[:,2]=0; r=np.linalg.norm(d,axis=1); s_=(n[m]*d).sum(1)/r; f=abs(d[:,0])<.2; print(np.linalg.norm(n,axis=1)[:5]); print([(round(a,2),round(b,2)) for a,b in zip(r[f][:30],s_[f][:30])]); print((s_<-.35).sum(),(s_>.35).sum())
at=q['o'].data.attributes['rest'].data; R=np.empty(3*len(v),np.float32); at.foreach_get('vector',R); print(np.abs(R.reshape(-1,3)-v).max(0), len(R)//3,len(v))
