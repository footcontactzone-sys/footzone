import bpy,numpy as np,persos,persos_avant
bpy.ops.wm.read_factory_settings(use_empty=True)
for k in('MEHDI','RAYAN'):
    a=persos_avant.Char(getattr(persos_avant,k)); b=persos.Char(getattr(persos,k)); b.pose({}); D={}
    for p,q in zip(a.skinned,b.skinned):
        n=p['o'].name; same=p['v'].shape==q['v'].shape and np.abs(p['v']-q['v']).max()<1e-4; D[n]='identique' if same else 'modifié'
    print('V',k,D,'expressions',persos.EXPR==persos_avant.EXPR)
    v=persos.getv(b.face.head)*persos.HS; zc=9.49; crown=v[:,2].max(); chin=v[:,2].min(); H=np.array(b.HD); zt=H[2,3]+crown; f=v/persos.HS; ear=np.abs(f[:,0])
    g=persos.MACH|getattr(persos,k).get('machoire',{}); m=(np.abs(f[:,2]-(g['gz']-.06))<.03); jw=2*ear[m].max()*persos.HS; nk=[q for q in b.skinned if 'cou' in q['o'].name][0]['v']; m=np.abs(nk[:,2]-8.62)<.03; nw=2*np.abs(nk[m,0]).max()
    print('V',k,'têtes',round(zt/(crown-chin),2),'cou/mâchoire',round(nw/jw,2))
