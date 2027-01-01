# enlève la petite tache de lumière sur le menton de l'arbitre (a_leve), image par image
import cv2,numpy as np,glob,os,shutil,sys
D='/tmp/fin/par/'; S='/tmp/fin/menton_avant/'; os.makedirs(S,exist_ok=True); L=[]
for i in range(43):
    n='a_leve_%03d.jpg'%i
    if not os.path.exists(S+n): shutil.copy(D+n,S+n)
    f=cv2.imread(S+n); x0,x1,y0,y1=440,506,800,856; w=f[y0:y1,x0:x1].astype(int); ref=np.median(f[815:850,506:540].reshape(-1,3),0); d=np.abs(w-ref).sum(2); Y,X=np.mgrid[y0:y1,x0:x1]
    b=(w[...,1]-ref[1]>13)&(Y>(797 if i>15 and i not in range(24,41) else 804))&(Y<843)&(X<500); q=d*b
    m=np.zeros(f.shape[:2],np.uint8)
    if b.sum()>8:
        cx,cy=(q*X).sum()/q.sum(),(q*Y).sum()/q.sum(); r=np.hypot(X-cx,Y-cy)<30; m[y0:y1,x0:x1]=(b&r)*255; m=cv2.dilate(m,np.ones((9,9),np.uint8)); m[:(794 if i>15 else 800)]=0; m[845:]=0
        # reste dans la peau : à gauche du contour noir on ne touche à rien
        g=f.min(2); 
        for y in range(y0,y1):
            k=[x for x in range(400,x0+30) if g[y,x]<60]; 
            if k: m[y,:max(k)+6]=0
        o=cv2.inpaint(f,m,7,cv2.INPAINT_TELEA); a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.6)[...,None]; s=cv2.GaussianBlur(o,(0,0),4); f=np.uint8(f*(1-a)+s*a+.5)
    cv2.imwrite(D+n,f,[1,95]); c=cv2.resize(f[720:900,380:580],(300,270),interpolation=cv2.INTER_CUBIC); cv2.putText(c,str(i),(5,22),0,.7,(255,255,255),2); L.append(c)
while len(L)<45: L.append(L[0]*0)
cv2.imwrite('/tmp/fin/v.jpg',np.vstack([np.hstack(L[i:i+9]) for i in range(0,45,9)]))
