# pose chaque photo dans le vrai écran TikTok de l'enregistrement (interface reprise par différence avec la photo publiée)
import cv2,numpy as np
s=cv2.imread('/tmp/rv/en/feed.png'); old=cv2.imread('/home/claude/envoi/photos-tiktok/tiktok-photo-1.png'); k=1170/1080
o=cv2.warpAffine(old,np.float32([[k,0,0],[0,k,-119]]),(1170,2532)); d=cv2.GaussianBlur(np.abs(s.astype(int)-o).max(2).astype(np.float32),(0,0),1.2); ui=np.clip((d-16)/26,0,1); ui[:141]=1; ui[1701:]=1
L=[]
for i in range(1,6):
    p=cv2.imread('/tmp/rv/carv/p%d.png'%i); assert p.shape[:2]==(1440,1080); f=np.zeros_like(s); f[141:1701]=cv2.resize(p,(1170,1560),interpolation=cv2.INTER_AREA); a=ui[...,None]; e=np.uint8(s*a+f*(1-a)); L.append(cv2.resize(e[:2000],(585,1000),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/rv/v.jpg',np.hstack(L),[1,92])
