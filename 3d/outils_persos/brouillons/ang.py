import sys; sys.argv=['x','non']; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from course2 import *
import os; sys_al=os.environ.get('ALLURE','sprint')
B.bpy.ops.wm.read_factory_settings(use_empty=True)
def ang(p,q):
    p.pose(dict(q,face={}),False); C=np.array(p.B['chest'])[:3,:3]; P=np.array(p.B['pelvis'])[:3,:3]; up=C@[0,0,1]; u2=P@[0,0,1]; a=lambda u:np.degrees(np.arctan2(-u[1],u[2]))
    S=np.array(p.B['neck']); n=S[:3,:3]@p.J['neck']+S[:3,3]; h=P@p.J['pelvis']+np.array(p.B['pelvis'])[:3,3]; d=n-h; hd=np.array(p.HD)[:3,:3]@[0,0,1.]
    return a(u2),a(up),a(d),a(hd)
for c in('lucas','moussa'):
    p=perso(c); r=Coureur(p,c,sys_al)
    for i in range(0,8): q=r.P(T0+i); print(c,i,'bassin %.0f thorax %.0f ligne hanche-cou %.0f tete %.0f'%ang(p,q),'hipr',np.round(q['hipr'],2),'chest',np.round(q['chest'],2),'head',np.round(q.get('head',(0,0,0)),2),'hip',np.round(q['hip'],2),q.get('mainr'))
