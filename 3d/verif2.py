import bpy,numpy as np,persos as P,persos_v2 as Q
bpy.ops.wm.read_factory_settings(use_empty=True)
for k in('MEHDI','RAYAN'):
    a=Q.Char(getattr(Q,k)); b=P.Char(getattr(P,k)); b.pose({}); A={p['o'].name:p for p in a.skinned if 'cou' not in p['o'].name}; B={p['o'].name:p for p in b.skinned}
    ok=[n for n,p in A.items() if any(p['v'].shape==q['v'].shape and np.abs(p['v']-q['v']).max()<1e-4 for q in B.values())]; print('V',k,'habits identiques %d/%d'%(len(ok),len(A)),'expressions',P.EXPR==Q.EXPR)
    v=P.getv(b.face.head); nk=[q for q in a.skinned if 'cou' in q['o'].name][0]['v']; f=lambda v,z:v[np.abs(v[:,2]-z)<.012]
    for z in(8.5,8.6): n,o=f(v,z),f(nk,z); m=np.abs(n[:,0])<.6; print('V  z',z,'largeur cou avant %.2f après %.2f'%(np.ptp(o[:,0]),np.ptp(n[:,0])),'profondeur avant %.2f après %.2f'%(np.ptp(o[:,1]),np.ptp(n[n[:,1]>-.42][:,1])))
    c=f(v,9.6); print('V  profondeur tête %.2f'%np.ptp(c[:,1]),'têtes %.2f'%((v[:,2].max())/(v[:,2].max()-(9.49-1.2*P.HS))))
