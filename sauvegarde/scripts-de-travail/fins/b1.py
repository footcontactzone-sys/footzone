PLA='t_part'; QUI='enzo'; TT=1.92
O=[]; G={}; T_=TT; [montre_(p,False) for p in PP.values()]; s.ball((0,-900,0)); TR[:]=[0.,0.,0.]; globals()[PLA](); bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
for o in bpy.data.objects:
    if o.type!='MESH' or o.hide_render or not o.name.startswith(QUI): continue
    e=o.evaluated_get(dg); m=e.to_mesh(); n=len(m.vertices)
    if n<300: continue
    v=np.empty(n*3); m.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world); w=v@M[:3,:3].T+M[:3,3]; i=int(w[:,2].argmin()); print('BAS',o.name,'min z %.2f'%w[i,2],'en',np.round(w[i],2),'max z %.2f'%w[:,2].max(),flush=True)
