import commun as _cm, bras as _br
p_=PP['arbitre']; O=[];G={};T_=16/24
[montre_(p,False) for p in PP.values()]; TR[:]=[0.,0.,0.]; a_vu(); bpy.context.view_layer.update()
q_=_cm.objet(p_,'top'); v_=B.getv(q_['o']).astype(float); R_=q_['repos_']; L_=_br.voisins(q_['o'],len(v_),np.arange(len(v_))); d=np.linalg.norm(L_@v_-v_,axis=1); z_=(v_[:,2]>6.1)&(v_[:,2]<6.95)&(np.abs(R_[:,0])<1.25); j=np.where(z_)[0]; j=j[np.argsort(-d[j])][:45]
for i in j: print(i,round(float(d[i]),3),'repos',np.round(R_[i],2),'n',np.round(q_['n'][i],1),'pose',np.round(v_[i],2),'ais',[round(float(x),2) for x in (q_['tissu_'][3][1][i],q_['tissu_'][3][-1][i],q_['dehors_'][i])],flush=True)
c_=a_vu(); print('CAM',tr(*c_['cam']),tr(*c_['to']),flush=True)
