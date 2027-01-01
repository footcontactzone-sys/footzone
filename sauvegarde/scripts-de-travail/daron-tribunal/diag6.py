for c_ in('enzo','moussa','arbitre'):
    p_=PP[c_]; print(c_,[(q['o'].name,len(q['v']),[m.name for m in q['o'].data.materials],bool(q['o'].hide_render)) for q in p_.skinned],flush=True); print('   mains',[(k,[o.name for _,o in v]) for k,v in p_.hand.items()],[o.name for o in bpy.data.objects if o.name.startswith(p_.n)],flush=True)
