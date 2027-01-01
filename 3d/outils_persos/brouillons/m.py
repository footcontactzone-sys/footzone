import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from voir2 import *
B.bpy.ops.wm.read_factory_settings(use_empty=True)
for c in('rayan','ines','moussa','lucas','jordan'):
    p=perso(c); q=next(q for q in p.skinned if q['o'].name.split('.')[0].endswith('bras')); v=q['v']; S,E,W=[p.J[k,1] for k in 'sew']; u=B.unit(E-S); t=(v-S)@u; m=v[:,0]>0; r=v-S-np.outer(t,u); f=np.array([0,-1.,0]); h=np.cross(u,f); print(c,len(v),q['o'].name,getattr(p,'k',1),p.c.get('gabarit'),np.linalg.norm(E-S),np.linalg.norm(W-E),[a[0] for a in p.c.get('accessoires',())])
    for a in np.arange(.1,3.1,.25): i=m&(abs(t-a)<.06); print('  %.2f fr %.3f ar %.3f larg %.3f'%(a,(r[i]@f).max(),-(r[i]@f).min(),np.abs(r[i]@h).max()),end='')
    q=next(q for q in p.skinned if q['o'].name.split('.')[0].endswith('top')); v=q['v']; t=(v-S)@u; r=v-S-np.outer(t,u); R=np.linalg.norm(r,axis=1); print(); print('  manche',[(round(a,2),round(R[(abs(t-a)<.05)&(v[:,0]>.95)&(R<.75)].max(),3),round(R[(abs(t-a)<.05)&(v[:,0]>.95)].min(),3)) for a in(.2,.4,.6,.8,1.,1.1)])
