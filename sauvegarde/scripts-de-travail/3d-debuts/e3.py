exec(open('essai1.py').read())
import cv2
I=[]
for C,x in((M,-2.2),(R_,2.2)):
    L=[]
    for e in('neutre','concentration','effort','provocation','surprise','joie'):
        C.pose(dict(loc=(x,0,0),head=(0,0,-.25 if x<0 else .25),face=EXPR[e])); shot('x',(x+(-.6 if x<0 else .6),-5.5,9.5),(x,0,9.42),82,(400,440)); L.append(cv2.imread('/tmp/x.png'))
    I.append(np.hstack(L))
cv2.imwrite('/tmp/c.jpg',np.vstack(I))
