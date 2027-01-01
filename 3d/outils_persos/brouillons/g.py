import numpy as np,cv2
L=[]
for n,x in(('jordan',150),('lucas',0),('ines',100),('enzo',50)): a=np.load('/tmp/m22/l_%s_g.npy'%n)[:380,x:x+460]; L.append(cv2.copyMakeBorder(a,0,0,0,468-a.shape[1],0))
cv2.imwrite('/tmp/b.png',np.hstack(L)[...,::-1])
