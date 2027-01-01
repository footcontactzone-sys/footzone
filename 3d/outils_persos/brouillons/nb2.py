exec(open('/tmp/nb.py').read().split('for hx,hy')[0])
from scipy.spatial import cKDTree
res=[]
C=np.array([(x,y,z) for x in np.arange(1.3,2.3,.05) for y in (-.4,-.25,-.1) for z in np.arange(5.0,6.5,.1)])*k
for hx,hy,hz,ex,ey in itertools.product((1.2,1.5,1.8),(-.5,-.2),(-2.1,-2.4,-2.7),(.95,2.),(.75,)):
    P={**b,'handr':(hx,hy,hz),'elbr':(ex,ey,-.1),'mainr':'relax','handdr':(-.72,-.10,-.52),'handxr':(-.30,.42,.80),'yaw':0,'loc':(0,0,0),'face':p.expr('neutre')}; p.pose(P); g=VC.capture(p)
    V=np.vstack([v[::2] for n,v,_ in g['parts']]); d=cKDTree(V).query(C)[0]; H=np.vstack([v for n,v,_ in g['parts'] if n=='main droite']); dh=cKDTree(H).query(C)[0]; i=int(np.argmax(np.minimum(d,.66)-.05*dh)); res.append(((.64-d[i])*17.65,(dh[i]-.64)*17.65,(hx,hy,hz,ex,ey),(C[i]/k).round(2)))
for r in sorted(res,key=lambda r:max(r[0],0)*2+abs(r[1]))[:10]: print(r)
