import numpy as np,cv2,sys
L=[]
for n in sys.argv[2:]:
    z=np.load('/tmp/m22/l_%s_l.npz'%n); a=z['a'].astype(np.float32)[...,None]; im=z['im'].astype(np.float32)*a+np.float32([.15,.55,.3])*(1-a); im=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); im=cv2.copyMakeBorder(im,0,max(0,1300-im.shape[0]),0,10,0)[:1300]; L.append(im)
cv2.imwrite(sys.argv[1],np.uint8(np.clip(np.hstack(L),0,1)*255)[...,::-1])
