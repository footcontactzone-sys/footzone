import sys; sys.argv=['x','non']; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from course2 import *
B.bpy.ops.wm.read_factory_settings(use_empty=True)
for c in('lucas','moussa'):
    p=perso(c); r=Coureur(p,c)
    for i in range(12,24): q=r.P(T0+i); print(c,i,'yaw %.2f'%q.get('yaw',0),{k:np.round(q[k],2).tolist() for k in('handl','handr','elbl','elbr') if k in q})
