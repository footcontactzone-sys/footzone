import sys; sys.path[:0]=['/tmp/studio/3d/persos/groupe2','/tmp/studio/3d/persos/filles','/tmp/studio/3d/persos/v2']
from garcons import *; import numpy as np,time
s=scene(4); p=perso(sys.argv[1]); t=time.time(); p.pose(dict(p.c.get('pose0',{}),loc=(0,0,0),yaw=0.)); c=p.cordons[0]; print('pose',time.time()-t); V,N=c.tissu(); print(len(V),V.min(0),V.max(0)); print(np.round(c.C[::8],2)); print('marge',c.marge,getattr(c,'marge_bout',None))
for q in p.skinned: print(q['o'].name,q['kind'],len(q['v']),q['v'].min(0).round(2),q['v'].max(0).round(2),q['o'].hide_render)
