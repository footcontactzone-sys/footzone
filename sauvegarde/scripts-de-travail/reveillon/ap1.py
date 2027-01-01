exec(open('/tmp/rv/ap.py').read()); exec(open('/tmp/rv/quali.py').read()); s=scene(4); t=time.time()
for c in AR[1:]:
    p=perso(c); I=planche(p); [(p.pose(dict(P,face={})),print('QUAL',c,n,quali(p))) for n,P in POSES.items()]; cv2.imwrite(AR[0]+'_%s.jpg'%c,I); print(c,p.c['type'],round(time.time()-t),[ (q['o'].name,q['kind'],len(q['v'])) for q in p.skinned],flush=True); [setattr(o,'hide_render',True) for o in p.tout()]
