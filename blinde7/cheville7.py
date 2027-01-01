"""Enlève la petite tache rouge à la cheville du gardien (fin) : retouche 2D sur film/a_fin_net.   python3 cheville7.py DOSSIER_NET"""
import cv2,numpy as np,glob,sys
for p in sorted(glob.glob(sys.argv[1]+'/*.png')):
    f=cv2.imread(p); y0,y1,x0,x1=1514,1562,517,537; R=f[y0:y1,x0:x1]; q=R.astype(int); b,g,r=q[...,0],q[...,1],q[...,2]
    m=((r-b>14)&(r-g>18)&(g<105))|((q.min(2)>120)&(np.arange(x0,x1)>530)&(r>b-10)); m=cv2.dilate(np.uint8(m),np.ones((3,3),np.uint8)); blue=(b-r>40); m[blue]=0
    S=f[1538:1560,505:518].reshape(-1,3); c=np.median(S[S.sum(1)<330],0) if (S.sum(1)<330).any() else np.array((66,52,62)); c=c*.86
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; a[blue]=0; R[:]=np.uint8(R*(1-a)+c*a); cv2.imwrite(p,f,[16,2])
