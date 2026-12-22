from choreo import *
bpy.ops.wm.read_factory_settings(use_empty=True); M=Char(MEHDI); R=Char(RAYAN); m,r,b,_=prepare(M,R)
for a,k0 in((m,0),(r,13)):
    X={}
    for k in np.arange(k0-1,36.01,.25):
        a.ch.pose(a.P(float(k)),peau=False); W=lambda q,p:np.array(a.ch.B[q]@Vector(p)); c=W('pelvis',a.ch.J['pelvis']); d={'bassin':c,'tete':np.array(a.ch.HD@Vector((0,0,.3)))-c}
        for sd,n in((-1,'D'),(1,'G')): d['main'+n]=W(('fore',sd),a.ch.J['w',sd])-c; d['coude'+n]=W(('fore',sd),a.ch.J['e',sd])-c; d['genou'+n]=a.ch.world['k',sd]-c; d['chev'+n]=a.ch.world['a',sd]-c
        for q,v in d.items(): X.setdefault(q,[]).append(v)
    print(a.ch.n)
    for q,v in X.items():
        v=np.array(v); s=np.linalg.norm(np.diff(v,axis=0),axis=1)*4; ac=np.linalg.norm(np.diff(v,2,axis=0),axis=1)*16; i=np.argsort(-ac)[:3]; print('  %-7s vitesse max %.1f/img a %.1f | acc max'%(q,s.max(),k0-1+s.argmax()*.25),[(round(k0-1+.25*(j+1),1),round(ac[j],1)) for j in i])
    z=[round(float(v[2]),2) for v in np.array(X['bassin'])[4::4]]; print('  hauteur bassin',z)
