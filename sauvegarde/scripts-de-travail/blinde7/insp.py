R={}
for o in bpy.data.objects:
    n=o.name.split('.')[0]; X=[]
    if o.type=='MESH' and len(o.data.vertices): v=np.empty(3*len(o.data.vertices),np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3]; X=v
    elif o.type=='CURVE': X=np.array([q.co[:3] for w in o.data.splines for q in w.points])
    if len(X) and np.median(X[:,1])>45: R.setdefault(n,[]).append((X.min(0).round(1).tolist(),X.max(0).round(1).tolist(),o.type,o.pass_index,o.hide_render))
for n,L in R.items(): print('INS',n,len(L),L[:3])
print('INS goal',[o.name for o in s.E.goal],s.E.net.name,[(l.name,l.type) for l in bpy.data.lights][:20]); print('INS net',dir(s.E)[-20:])
