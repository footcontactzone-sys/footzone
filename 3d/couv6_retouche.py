"""retouches de couv6 (image fixe) : bout de doigt qui traverse la manche, peau aux aisselles. python3 couv6_retouche.py HD.jpg SORTIE.jpg"""
import cv2,sys,numpy as np
o=cv2.imread(sys.argv[1]); im=o.astype(np.float32)
def poly(P,ox,oy,dx,dy):
    global im
    m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P)+[ox,oy]],255,cv2.LINE_AA); a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),.9)[...,None]; im=im*(1-a)+np.roll(o,(-dy,-dx),(0,1)).astype(np.float32)*a
poly([(36,21),(52,42),(57,50),(61,52),(54,63),(40,74),(20,77),(9,75),(17,66),(24,44)],130,1490,45,42)
poly([(60,18),(38,46),(33,52),(24,55),(30,67),(50,78),(68,77),(79,67),(81,58)],570,1500,-38,46)
poly([(478,934),(520,934),(532,948),(520,962),(482,958)],0,0,-30,50)
cv2.imwrite(sys.argv[2],np.uint8(np.clip(im,0,255)),[1,97])
