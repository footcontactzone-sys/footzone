import sys; from voirt import *
T,V=sys.argv[1].split(','),sys.argv[2].split(','); R=[]
for n in('mehdi','rayan'): R.append(np.hstack([im('%s_%s_%s'%(t,n,v))[640:1280,270:810] for v in V for t in T]))
cv2.imwrite('/tmp/t.jpg',np.vstack(R))
