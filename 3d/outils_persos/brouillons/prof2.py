import sys; sys.path.insert(0,'/home/claude/footzone/3d/persos/groupe5')
from planches5 import *
import bpy
s=scene(4); p=perso('petit_frere'); p.pose(dict(loc=(0,0,0),yaw=0,face=p.expr('neutre'))); print('k',p.k)
B_=p.B['chest']; Bi=np.linalg.inv(np.array(B_))
dg=bpy.context.evaluated_depsgraph_get()
for o in bpy.data.objects:
    if o.type!='MESH' or not o.name.startswith('petit_frere') : continue
    v=np.array([o.matrix_world@q.co for q in o.data.vertices]); v=v/p.k
    m=(v[:,2]>7.5)&(v[:,2]<8.9)
    if m.sum()<30: continue
    print(o.name,o.hide_render,len(v),'z %.2f %.2f'%(v[:,2].min(),v[:,2].max()))
    if any(t in o.name for t in('top','col','skin','cou','peau','head','tete','corps')):
        for z in np.arange(7.5,8.8,.1):
            a=v[abs(v[:,2]-z)<.05]
            if len(a): b=a[abs(a[:,0])<.08]; c=a[abs(a[:,1]-.05)<.08]; print('   %.1f'%z,'av %.2f ar %.2f'%(b[:,1].min(),b[:,1].max()) if len(b) else '-','larg %.2f'%abs(c[:,0]).max() if len(c) else '-', 'min %.2f'%abs(c[:,0]).min() if len(c) else '')
