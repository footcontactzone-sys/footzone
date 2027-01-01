import cv2,numpy as np,sys
n=int(sys.argv[1]); o=[]
for a in sys.argv[2:]:
    q,x,y,w=a.rsplit(',',3); x,y,w=int(x),int(y),int(w); im=cv2.imread(q if '/' in q else f'/home/claude/footzone/semaine1/rendus/{q}.jpg'); o.append(cv2.resize(im[y:y+w,x:x+w],(640,640),interpolation=2))
while len(o)%n: o.append(o[0]*0)
cv2.imwrite('/tmp/a.png',np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
