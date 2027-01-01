from scipy.spatial import cKDTree
def _pts(c):
    L=[]; dg=bpy.context.evaluated_depsgraph_get()
    for o in bpy.data.objects:
        if o.name.startswith(c) and o.type=='MESH' and not o.hide_render:
            e=o.evaluated_get(dg); m=np.array(e.matrix_world); v=np.empty(len(e.data.vertices)*3); e.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)@m[:3,:3].T+m[:3,3]; v=v[v[:,2]<1.5]
            if len(v): L.append(v)
    return np.vstack(L)
_c0=chemin_arbitre
import fins as FI_
for x_,y_ in((2.45,-.3),(2.6,.4)):
    globals()['chemin_arbitre']=lambda t,v,x_=x_,y_=y_:_c0(t,v,x1=x_,y1=y_); L=[]
    for t in(1.17,1.25,1.33,1.5,1.67,1.83,1.92,1.96):
        T_=t; O=[]; G={}; TR[:]=[0.,0.,0.]; [montre_(p,False) for p in PP.values()]; c=t_part(); bpy.context.view_layer.update(); a,b=_pts('arbitre_'),_pts('enzo_'); d,_=cKDTree(b).query(a); vue=(tr(*c['cam']),tr(*c['to']),33); pa=np.array([FI_.proj(v,*vue,1080,1920) for v in a[::7]]); pb=np.array([FI_.proj(v,*vue,1080,1920) for v in b[::7]]); e,_=cKDTree(pb).query(pa); L.append((t,round(float(d.min()),2),'écran',int(e.min()),[(q[2],q[3]) for q in VC.verifie(dict(G),dit=False)] or 'ok'))
    print('OMB',x_,y_,L,flush=True)
print('OMBFIN2',flush=True)
