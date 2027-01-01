import commun as _cm
p_=PP['arbitre']; O=[];G={};T_=16/24
[montre_(p,False) for p in PP.values()]; TR[:]=[0.,0.,0.]; a_vu(); bpy.context.view_layer.update()
q_=_cm.objet(p_,'top'); v_=B.getv(q_['o']).astype(float); Mw=np.array(q_['o'].matrix_world); w_=v_@Mw[:3,:3].T+Mw[:3,3]; print('BOITE',w_.min(0),w_.max(0),'Mw',Mw[:3,3],p_.k,flush=True)
me=q_['o'].data; ed=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',ed); ed=ed.reshape(-1,2); R_=q_['repos_']; r=np.linalg.norm(v_[ed[:,0]]-v_[ed[:,1]],axis=1)/(np.linalg.norm(R_[ed[:,0]]-R_[ed[:,1]],axis=1)+.02)
j=np.argsort(-r)[:40]
for e in j: print(round(float(r[e]),1),'repos',np.round(R_[ed[e,0]],2),'n',np.round(q_['n'][ed[e,0]],1),'pose',np.round(v_[ed[e,0]],2),np.round(v_[ed[e,1]],2),flush=True)
