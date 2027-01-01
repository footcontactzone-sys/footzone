import cv2,numpy as np,math,sys; sys.path.insert(0,'/tmp/studio/concours3d'); sys.path.insert(0,'/tmp/studio/3d')
doux=lambda u:(lambda u:u*u*u*(10-15*u+6*u*u))(min(1.,max(0.,u)))
for k in range(52,85):
    w=(k-51)/24.; e=doux((w+.045)/.17)*(1+.10*math.sin(min(1,max(0,w)/.34)*math.pi)); s=max(.05,e)*.84*.67*2600/14.7; cx,cy=761.1,1633.6; p='/tmp/rv/final/s/P%d.jpg'%k; i=cv2.imread(p); m=np.zeros(i.shape[:2],np.uint8); q=max(2,int(round(6*e)))
    cv2.rectangle(m,(int(cx-s),int(cy-s)),(int(cx+s),int(cy+s)),255,2*q+1); y0,y1,x0,x1=int(cy-s-40),int(cy+s+40),int(cx-s-40),int(cx+s+40); i[y0:y1,x0:x1]=cv2.inpaint(i[y0:y1,x0:x1],m[y0:y1,x0:x1],7,cv2.INPAINT_TELEA)
    cv2.imwrite(p,i,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
L=[cv2.imread('/tmp/rv/final/s/P%d.jpg'%i)[1360:1880,520:1000] for i in(52,53,54,58,84)]; cv2.imwrite('/tmp/rv/v.jpg',np.hstack(L),[1,94])
