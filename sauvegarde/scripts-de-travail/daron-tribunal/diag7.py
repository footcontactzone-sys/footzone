import commun as _cm, mathutils
p_=PP['moussa']; O=[];G={};T_=36/24
[montre_(p,False) for p in PP.values()]; TR[:]=[0.,0.,0.]; c_=m_score(); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
q_=_cm.objet(p_,'top'); R_=np.asarray(q_['repos_'],float); at=q_['o'].data.attributes['rest'].data; A2=np.empty(3*len(R_),np.float32); at.foreach_get('vector',A2); A2=A2.reshape(-1,3); S=p_.J['s',-1]; E_=p_.J['e',-1]; u=B.unit(E_-S); me=q_['o'].data
from mathutils.bvhtree import BVHTree
xs=B.getv(q_['o']).astype(float); print('BOITE',xs.min(0),xs.max(0),flush=True); BV=BVHTree.FromPolygons([tuple(a) for a in xs],[tuple(f.vertices) for f in me.polygons])

for px in(-1.36,):
    for pz in np.arange(7.42,7.22,-.015):
        o_=mathutils.Vector(tr(*c_['cam'])); d_=(mathutils.Vector(tr(px,0.,pz))-o_).normalized(); q0=o_; L_=[]
        for _ in range(3):
            loc,nor,fi,di=BV.ray_cast(q0,d_)
            if loc is None: break
            k=me.polygons[fi].vertices[0]; t=(R_[k]-S)@u; r=R_[k]-S-t*u; L_.append(('t',round(float(t),2),'L',round(float(np.linalg.norm(r)),2),'dd',round(float(q_['n'][k]@r/np.linalg.norm(r)),1),'face',round(nor.dot(d_),1),'rest',[round(float(x),2) for x in A2[k]],'dist',round((loc-o_).length,2))); q0=loc+d_*.004
        print(px,round(float(pz),2),L_,flush=True)
