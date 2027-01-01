import commun as _cm
from scipy.spatial import cKDTree as _KD
p_=PP['arbitre']; q_=_cm.objet(p_,'top'); O=[];G={};T_=16/24
[montre_(p,False) for p in PP.values()]; TR[:]=[0.,0.,0.]; a_vu(); bpy.context.view_layer.update()
v_=B.getv(q_['o']).astype(float); Mw=np.array(q_['o'].matrix_world); w_=v_@Mw[:3,:3].T+Mw[:3,3]; R_=q_['repos_']
for c0 in((-.98,6.62),(-.94,6.42)):
    for y_ in(None,):
        m=np.where(np.hypot(w_[:,0]-c0[0],w_[:,2]-c0[1])<.07)[0]; m=m[np.argsort(w_[m,0])][:14]
        for i in m: print(c0,i,'monde',np.round(w_[i],2),'repos',np.round(R_[i],2),'n',np.round(q_['n'][i],1),flush=True)
