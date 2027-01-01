import cv2,numpy as np,sys
# image x y w ... -> planche
L=[]
for a in sys.argv[2:]:
    q,x,y,w=a.split(','); x,y,w=int(x),int(y),int(w); im=cv2.imread('/tmp/r1_%s.jpg'%q); L.append(cv2.resize(im[y:y+w,x:x+w],(700,700),interpolation=cv2.INTER_CUBIC))
n=int(sys.argv[1]); L+=[L[0]*0]*((-len(L))%n); cv2.imwrite('/tmp/a.png',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
