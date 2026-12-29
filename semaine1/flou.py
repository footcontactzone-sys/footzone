"""flou.py IMAGE.jpg CALCUL_base.exr D0 D1 SORTIE.jpg [sigma] : décor un peu flou derrière l'objet (net jusqu'à D0, flou complet à partir de D1, en unités de la scène)"""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../3d']
import cv2,numpy as np,OpenEXR
im=cv2.imread(sys.argv[1]).astype(np.float32); d0,d1=float(sys.argv[3]),float(sys.argv[4]); sg=float(sys.argv[6]) if len(sys.argv)>6 else 8.
Z=next(v.pixels for q in OpenEXR.File(sys.argv[2]).parts for k,v in q.channels.items() if 'Depth' in k).astype(np.float32); Z=Z[...,0] if Z.ndim>2 else Z; h,w=im.shape[:2]; Z=cv2.resize(np.minimum(Z,900),(w,h),interpolation=0); u=w/810
w_=np.clip((Z-d0)/(d1-d0),0,1); w_=w_*w_*(3-2*w_); net=cv2.dilate((w_<.02).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(7*u)|1,)*2)); w_=w_*(1-net); k=(w_>0).astype(np.float32); s=sg*u
for q in(.5,1.):          # deux passages : le flou grandit avec la distance
    B=cv2.GaussianBlur(im*k[...,None],(0,0),s*q)/np.maximum(cv2.GaussianBlur(k,(0,0),s*q),1e-3)[...,None]; a=np.clip(w_*2 if q==.5 else w_*2-1,0,1)[...,None]; o=im*(1-a)+B*a if q==.5 else o*(1-a)+B*a
m=cv2.GaussianBlur(k,(0,0),1.1*u)[...,None]; o=im*(1-m)+o*m; cv2.imwrite(sys.argv[5],np.uint8(np.clip(o,0,255)+.5),[1,96]); print(sys.argv[5])
