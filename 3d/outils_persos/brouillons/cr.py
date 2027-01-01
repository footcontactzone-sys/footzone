import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from voir2 import *
import commun
B.bpy.ops.wm.read_factory_settings(use_empty=True); p=perso('moussa'); p.pose(dict(loc=(0,0,0),face={}),True); q=next(q for q in p.skinned if q['o'].name=='moussa_top'); me=q['o'].data; at=me.attributes['rest'].data; R=np.empty(3*len(q['v']),np.float32); at.foreach_get('vector',R); R=R.reshape(-1,3); v=q['v']
n=np.empty(3*len(v),np.float32); me.vertices.foreach_get('normal',n)
th=np.degrees(np.arctan2(v[:,1]-.03,v[:,0])); r=np.hypot(v[:,0],v[:,1]-.03); d=v-A(0,.03,0); d[:,2]=0; d/=np.linalg.norm(d,axis=1)[:,None]; dot=(q['n']*d).sum(1); ext=dot>.3
for a in range(-180,180,10):
    m=(abs(th-a)<5)&(v[:,2]<5.5)&(abs(v[:,0])<1.35); e=m&ext
    print(a,'n',m.sum(),'zmin ext %.2f'%v[e,2].min(),'r ext %.2f..%.2f'%(r[e].min(),r[e].max()),'z change max %.2f'%abs(R[e,2]-v[e,2]).max(), 'xy decal %.2f'%np.abs(R[e,:2]-v[e,:2]).max(),'trous z', np.round(np.diff(np.sort(v[e,2])).max(),3))
print('====')
for i in np.where((abs(v[:,0]+.62)<.16)&(v[:,1]>.45)&(v[:,2]<5.4)&(r>.80))[0][:70]: print('v',v[i].round(2),'rest',R[i].round(2),'dot %.2f'%dot[i])
