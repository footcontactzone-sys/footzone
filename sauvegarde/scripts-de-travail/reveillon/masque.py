import sys; sys.path[:0]=['/tmp/studio/3d']
import numpy as np,cv2,post
S='/tmp/rv/final/'; T=[]
for d,exr,jpg in (('ms','Z0','s/Z0'),('ms','L10','s/L10'),('ms','P0','s/P0'),('mc','A2','c/A2'),('mc','R40','c/R40'),('mc','K70','c/K70')):
    p=post.load('/tmp/rv/%s/%s.exr'%(d,exr)); ix=np.round(p['Object Index']).astype(int); im=cv2.imread(S+jpg+'.jpg'); u,c=np.unique(ix,return_counts=True); print(exr,ix.shape,dict(zip(u.tolist(),c.tolist())))
    np.save('/tmp/rv/ix_%s.npy'%exr,ix); v=np.uint8((ix*67%255)); T.append(np.hstack([cv2.resize(im,(270,480)),cv2.applyColorMap(cv2.resize(v,(270,480),interpolation=cv2.INTER_NEAREST),cv2.COLORMAP_HSV)]))
cv2.imwrite('/tmp/rv/v.jpg',np.hstack(T))
