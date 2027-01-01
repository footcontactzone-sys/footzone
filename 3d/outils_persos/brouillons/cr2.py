import sys; sys.argv=['x','non']; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from course2 import *
B.bpy.ops.wm.read_factory_settings(use_empty=True); p=perso('moussa'); r=Coureur(p,'moussa'); av={}
o0=B.Char.par_dessus
def pd(s,q,out):
    if q['o'].name=='moussa_top': av['a']=out.copy()
    R=o0(s,q,out)
    if q['o'].name=='moussa_top': av['b']=R.copy()
    return R
B.Char.par_dessus=pd
P=r.P(T0+13); p.pose(P); q=next(q for q in p.skinned if q['o'].name=='moussa_top'); v=q['v']; d=v-A(0,.03,0); d[:,2]=0; d/=np.linalg.norm(d,axis=1)[:,None]; ext=(q['n']*d).sum(1)>.5; m=np.where(ext&(abs(v[:,2]-5.115)<.03)&(abs(v[:,0])<1.35))[0]; th=np.degrees(np.arctan2(v[m,1]-.03,v[m,0])); o=np.argsort(th); C=np.linalg.inv(np.array(p.B['pelvis']))
la=lambda X:X@C[:3,:3].T+C[:3,3]
a,b=la(av['a']),la(av['b'])
for i in o[::3]: j=m[i]; print('%4.0f repos %s  avant %s apres %s mg %.2f'%(th[i],v[j].round(2),a[j].round(2),b[j].round(2),q['mg_'][j]))
