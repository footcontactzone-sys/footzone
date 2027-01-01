import commun as _cm, mathutils
from bpy_extras.object_utils import world_to_camera_view as WC
p_=PP['moussa']; O=[];G={};T_=36/24
[montre_(p,False) for p in PP.values()]; TR[:]=[0.,0.,0.]; c_=m_score(); cam_,to_=tr(*c_['cam']),tr(-1.3,0,7.15); s.S.render.resolution_x=810; s.S.render.resolution_y=1440; s.camera(cam_,to_,240,0); bpy.context.view_layer.update(); C_=s.S.camera
q_=_cm.objet(p_,'top'); me=q_['o'].data; R_=np.asarray(q_['repos_'],float); at=me.attributes['rest'].data; A2=np.empty(3*len(R_),np.float32); at.foreach_get('vector',A2); A2=A2.reshape(-1,3); S=p_.J['s',-1]; E_=p_.J['e',-1]; u=B.unit(E_-S); xs=B.getv(q_['o']).astype(float); Mw=np.array(q_['o'].matrix_world); print('MW',np.round(Mw,2).tolist(),flush=True); xs=xs@Mw[:3,:3].T+Mw[:3,3]
print('CAMERA',C_.data.lens,C_.data.sensor_width,C_.data.sensor_fit,list(C_.location),cam_,flush=True)
P2=np.array([tuple(WC(s.S,C_,mathutils.Vector(a))) for a in xs]); px=np.c_[P2[:,0]*810,(1-P2[:,1])*1440]
for a in((330,530),(250,440),(330,600),(100,380),(560,560),(420,440)):
    d=np.hypot(*(px-np.array(a)).T); j=np.where(d<26)[0]; j=j[np.argsort(P2[j,2])][:7]
    for k in j: t=(R_[k]-S)@u; r=R_[k]-S-t*u; print(a,k,'prof',round(float(P2[k,2]),2),'t',round(float(t),2),'L',round(float(np.linalg.norm(r)),2),'repos',np.round(R_[k],2),'rest',np.round(A2[k],2),'n',np.round(q_['n'][k],1),flush=True)
