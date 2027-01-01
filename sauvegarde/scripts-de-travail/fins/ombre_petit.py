import cv2,numpy as np,glob,os
ref=cv2.imread('/home/claude/envoi/fins/fin-daron.jpg').astype(np.float32); os.makedirs('/tmp/fin/daron2',exist_ok=True); Y,X=np.mgrid[0:1920,0:1080].astype(np.float32)
ze=(1/(1+np.exp(-(Y-1621)/2.2)))*np.clip((X-690)/25,0,1)*np.clip((985-X)/25,0,1)*np.clip((1712-Y)/20,0,1)
q=np.hypot((X-868)/72,(Y-1609)/19); s=np.clip(1.5*(1-q),0,1); s=s*s*(3-2*s); omb=1-.50*s[...,None]*(1-np.float32([.22,.13,.05]))
for f in sorted(glob.glob('/tmp/fin/daron/*.jpg')):
    a=cv2.imread(f).astype(np.float32); b,g,r=a[...,0],a[...,1],a[...,2]; m=(((a.max(2)<74)&(g-np.minimum(b,r)<15))|((r>120)&(g>110)&(b<110))|((r>.93*g)&(g-b<40)&(Y<1642)))&(X>770)&(X<935)&(Y>1585)&(Y<1646); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n_,lb,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); ok=np.unique(lb[1600:1612]); ok=ok[ok>0]; k=np.isin(lb,ok)&(st[:,4]>150)[lb]; k=cv2.GaussianBlur(k.astype(np.float32),(0,0),.8); ze_=ze*(1-np.clip(k*1.3,0,1))
    cv2.imwrite('/tmp/fin/daron2/'+os.path.basename(f),np.uint8(np.clip(a*(1-ze_[...,None])+ref*omb*ze_[...,None],0,255)+.5),[1,97])
L=[]
for i in(4,5,16,17,28,41): L.append(np.vstack([cv2.imread('/tmp/fin/%s/e_banc_%03d.jpg'%(d,i))[1480:1720,650:1050] for d in('daron','daron2')]))
cv2.imwrite('/tmp/fin/z.jpg',np.hstack(L))
