import os,pickle,time,sys
from shots import *
os.makedirs('fr',exist_ok=True); s=Show(); a=time.time(); k=0
L=[n for n in range(0,312) if n%2==0 or 4.15<=n/24<5.6 or 6.75<=n/24<8.0]
for n in L:
    f='fr/%03d'%n
    if os.path.exists(f+'.pkl'): continue
    t=n/24+1e-4; c=s.set(t,(n//2)/12+1e-4); s.render('/home/claude/w/v3d/'+f+'.exr',504,896); c.update(VP=s.VP,cam=np.array(s.cam.matrix_world),ball=s.bp,lens=s.cam.data.lens); pickle.dump(c,open(f+'.tmp','wb')); os.rename(f+'.tmp',f+'.pkl'); k+=1
    if k%10==0: print('RR',n,len(L),round((time.time()-a)/k,1),flush=True)
print('RR FIN',flush=True)
