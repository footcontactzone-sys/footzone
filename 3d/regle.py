import sys; from choreo import *
bpy.ops.wm.read_factory_settings(use_empty=True); M=Char(MEHDI); R=Char(RAYAN); m,r,b,rap=prepare(M,R); print(rap)
for pl in PLANS:
    print('PLAN',pl['k'])
    for k in range(*pl['k']):
        L=[]
        for a in(m,r):
            if a is r and 'r' not in pl['qui']: continue
            a.ch.pose(a.P(k),peau=False); h=np.array(a.ch.HD@Vector((0,0,1.3))); L.append(' %s tete(%.2f,%.2f) pied(%.2f,%.2f) d%.0f'%(a.ch.n[0],*projeter(pl,h)[:2],*projeter(pl,A(h[0],h[1],0))[:2],projeter(pl,h)[2]))
        print(k,*L,' ballon(%.2f,%.2f)'%projeter(pl,b.pos(k))[:2])
