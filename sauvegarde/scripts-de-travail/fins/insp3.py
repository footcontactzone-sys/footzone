import bmesh
def boucles(o):
    b=bmesh.new(); b.from_mesh(o.data); vu=set(); L=[]
    for e in b.edges:
        if not e.is_boundary or e in vu: continue
        pile=[e]; vu.add(e); g=[]
        while pile:
            x=pile.pop(); g.append(x)
            for v in x.verts:
                for y in v.link_edges:
                    if y.is_boundary and y not in vu: vu.add(y); pile.append(y)
        L.append((len(g),[round(float(q),2) for q in np.mean([list(v.co) for x in g for v in x.verts],0)]))
    n=(len(b.verts),len(b.faces)); b.free(); return n,sorted(L,reverse=True)
o=bpy.data.objects['petit_frere_top']; print('OBJ A',boucles(o),flush=True)
O=[]; G={}; T_=.1667; TR[:]=[0.,0.,0.]; e_banc(); bpy.context.view_layer.update(); print('OBJ B',boucles(o),flush=True)
