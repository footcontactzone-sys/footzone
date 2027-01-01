import sys,cv2,numpy as np
D,O,W,C=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); L=[]
for n in sys.argv[5:]: i=cv2.resize(cv2.imread(D+'/%s.jpg'%n),(W,W*16//9),interpolation=cv2.INTER_AREA); cv2.putText(i,n,(6,22),0,.7,(255,255,255),2,cv2.LINE_AA); L.append(i)
while len(L)%C: L.append(L[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(L[i:i+C]) for i in range(0,len(L),C)]))
