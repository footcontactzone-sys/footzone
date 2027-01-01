import sys,os; D3='/tmp/studio/3d'; os.chdir(D3); sys.path[:0]=[D3+'/persos/groupe3',D3+'/persos/groupe2',D3+'/persos',D3]
import post,numpy as np,cv2,inspect
P=[n for n in dir(post) if 'load' in n]; print(P)
p=post.load('/tmp/rv/v4b/Z0.exr') if 'load' in P else None
print({k:v.shape for k,v in p.items()}); y0,x0=1260,60; H=p['Depth'].shape[0]; k=H/1920; s=lambda a:a[int(y0*k):int((y0+200)*k),int(x0*k):int((x0+200)*k)]
c=s(p['cou']); n=s(p['Normal'])*.5+.5; e,en,t=post.edges(p,15.6); L=[np.repeat(c[...,None],3,2),n,np.repeat(s(e)[...,None],3,2),np.repeat(s(en)[...,None],3,2)]
cv2.imwrite('/tmp/rv/dg.jpg',np.hstack([cv2.resize(np.uint8(np.clip(q,0,1)*255),(600,600),interpolation=cv2.INTER_NEAREST) for q in L]))
