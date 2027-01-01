o=bpy.data.objects['petit_frere_top']; me=o.data; print('OBJ attrs',[(a.name,a.domain,a.data_type) for a in me.attributes],'custom',me.has_custom_normals,len(me.vertices),len(me.polygons),[m.name for m in me.materials],flush=True)
n=len(me.polygons); 
for f in list(me.polygons)[-6:]: print('OBJ',f.index,f.material_index,f.use_smooth,[round(x,2) for x in f.normal],[round(x,2) for x in f.center],[tuple(round(q,2) for q in me.corner_normals[l].vector) for l in f.loop_indices],flush=True)
for a in me.attributes:
    if a.domain=='CORNER' and a.data_type in('FLOAT_COLOR','BYTE_COLOR','FLOAT2'): print('OBJ',a.name,[tuple(round(q,2) for q in (a.data[l].vector if a.data_type=='FLOAT2' else a.data[l].color)) for l in list(me.polygons)[-1].loop_indices],flush=True)
