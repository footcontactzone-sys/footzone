import sys; sys.path[:0]=['/tmp/studio/3d']; import mains_repos as M,numpy as np
v,f,k,a=M.gauche(.012); V=v[(v[:,2]<-.05)]; r=.64; best=[]
def pose(cx,cz):
    lo,hi=.3,1.2
    for _ in range(26):
        t=(lo+hi)/2; d=np.linalg.norm(V-[cx,-t,cz],axis=1).min(); lo,hi=(t,hi) if d<r else (lo,t)
    return hi
Z=[('paume',(V[:,2]>-.5)&(np.abs(V[:,0])<.2)),('doigts1',(V[:,2]<-.55)&(V[:,2]>-.72)&(V[:,0]<.24)),('bouts',(V[:,2]<-.74)&(V[:,0]<.24)),('pouce',V[:,0]>.27)]
for cx in(-.10,-.05,0,.05,.1):
    for cz in np.arange(-.75,-.2,.05):
        t=pose(cx,cz); d=np.linalg.norm(V-[cx,-t,cz],axis=1)-r; best.append((sum(min(.12,d[m].min()) for _,m in Z),cx,round(cz,2),round(t,3),[round(float(d[m].min()),3) for _,m in Z]))
for b in sorted(best,key=lambda b:b[0])[:6]: print(b)
