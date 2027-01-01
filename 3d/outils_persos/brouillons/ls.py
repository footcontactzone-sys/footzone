import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from voir2 import *
B.bpy.ops.wm.read_factory_settings(use_empty=True)
for c in 'mehdi rayan ancien yanis karim theo ines enzo kevin lucas moussa jordan'.split():
    p=perso(c); print('##',c,p.c['type'],p.c.get('carrure',{}).get('br'),[(q['o'].name.replace(p.n,''),q['kind'],len(q['v'])) for q in p.skinned])
    if p.c['type']=='sweat':
        q=next(q for q in p.skinned if q['o'].name.endswith('top')); v=q['v']; S,E=p.J['s',1],p.J['e',1]; u=B.unit(E-S); t=(v-S)@u; r=v-S-np.outer(t,u); R=np.linalg.norm(r,axis=1); d=B.unit(np.array([1.,0,0])-u*u[0]); m=(r@d>.1)&(R<.8); print([(round(a,1),np.percentile(R[m&(abs(t-a)<.06)],[20,50,80]).round(3).tolist()) for a in np.arange(.4,3.3,.2) if (m&(abs(t-a)<.06)).sum()>3],p.J['w',1],(p.J['w',1]-S)@u)
