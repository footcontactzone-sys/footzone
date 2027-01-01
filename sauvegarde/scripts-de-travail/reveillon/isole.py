exec(open('/tmp/rv/poses.py').read().split("RES={}")[0].replace("OUTD='/tmp/rv/po_'+Q","OUTD='/tmp/rv/is_'+Q")); import bpy
def det(H,vues,L=640):
    V=[]
    for az,el in vues:
        d=A(math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)); s.camera(tuple(H+d*6.5*k),tuple(H),88); s.render('/tmp/pi.exr',320,320); g=np.uint8(np.clip(np.clip(st.load('/tmp/pi.exr')['Combined'][...,:3],0,None)**(1/2.2),0,1)*255)[...,::-1].copy(); g=cv2.resize(g,(L,L),interpolation=cv2.INTER_CUBIC); best=None
        for rot in(None,cv2.ROTATE_180,cv2.ROTATE_90_CLOCKWISE,cv2.ROTATE_90_COUNTERCLOCKWISE):
            for r in sens(g if rot is None else cv2.rotate(g,rot)):
                ce=r[4]@np.array([112,130,1.])
                if np.hypot(*(ce-L/2))<150 and(best is None or r[0]>best[0]): best=r[:3]
        V.append(best); 
    return V
s.S.cycles.samples=3; VU=[(az,el) for az in np.linspace(0,2*np.pi,9)[:-1] for el in(-.35,.1,.5)]
for n,(P,yaw) in POSES.items():
    P=pose_trot() if n=='trot' else dict(DEBOUT,loc=(0,0,0),**BM.prise(p)[0]) if n=='ballon' else dict(P,loc=(0,0,0)); P['yaw']=P.get('yaw',0.)+yaw; P['face']=p.expr('neutre'); p.pose(P); s.ball((0,-900,0)); s.lights((0,0,8*k),(0,1),.7)
    for sd in(-1,1):
        o=[o for m_,o in p.hand[sd] if m_==P.get('main'+('l' if sd<0 else 'r'),'relax')][0]; av={q:q.hide_render for q in bpy.data.objects}
        for q in bpy.data.objects:
            if q.type=='MESH' and q is not o: q.hide_render=True
        W=np.array(o.matrix_world); H=W[:3,3]+W[:3,:3]@A(0,-.05,-.48); V=[v for v in det(H,VU) if v]; att='droite' if sd<0 else 'gauche'; print(Q,n,att,P.get('main'+('l' if sd<0 else 'r'),'relax'),'main seule : %d sur %d, note %+.2f'%(sum(v[1]==att for v in V),len(V),np.mean([(v[2]-.5)*2*(1 if att=='droite' else -1) for v in V])),flush=True)
        for q,h in av.items(): q.hide_render=h
print('FIN',flush=True)
