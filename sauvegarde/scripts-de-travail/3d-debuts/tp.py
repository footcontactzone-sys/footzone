import sys,pickle,cv2,numpy as np,time
from post import *
ims=[]
for t in sys.argv[1].split(','):
    a=time.time(); c=pickle.load(open('/tmp/p_%.2f.pkl'%float(t),'rb')); r=make('/tmp/p_%.2f.exr'%float(t),c,int(float(t)*12)); cv2.imwrite('/tmp/q_%s.jpg'%t,r); ims.append(cv2.resize(r,(486,864),interpolation=cv2.INTER_AREA)); print(t,time.time()-a)
n=int(sys.argv[2]); 
while len(ims)%n: ims.append(ims[0]*0)
cv2.imwrite('/tmp/c.jpg',np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]))
