import bmesh
O=[]; G={}; T_=.1667; TR[:]=[0.,0.,0.]; [montre_(p,False) for p in PP.values()]; e_banc(); bpy.context.view_layer.update(); p=P_('petit_frere')
C=np.array([22.6,25.,6.6])
for o in bpy.data.objects:
    if o.type!='MESH' or o.hide_render or not (30<=o.pass_index<40): continue
    b=bmesh.new(); b.from_mesh(o.data); E_=[e for e in b.edges if e.is_boundary]; vu=set(); L=[]
    for e in E_:
        if e in vu: continue
        pile=[e]; vu.add(e); g=[]
        while pile:
            x=pile.pop(); g.append(x)
            for v in x.verts:
                for y in v.link_edges:
                    if y.is_boundary and y not in vu: vu.add(y); pile.append(y)
        c=np.mean([list(o.matrix_world@v.co) for x in g for v in x.verts],0); L.append((len(g),[round(float(q),2) for q in c]))
    if L or len(o.data.vertices)>5000: print('OBJ',o.name,o.pass_index,len(o.data.vertices),sorted(L,reverse=True)[:8],flush=True)
    b.free()
