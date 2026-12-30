"""etiquette.py DOSSIER : 1re image de « 2027 » (30/12) : l'étiquette nette (k_etiq, avec sa ficelle) et tout le reste flou (k_etiq0, calculé sans l'étiquette) -> rendus/k_etiq_net.png et rendus/k_etiq_flou.jpg"""
import sys,os; ICE=os.path.dirname(os.path.abspath(__file__)); import cv2,numpy as np,OpenEXR; D=sys.argv[1]
n=cv2.imread(D+'/k_etiq_000.jpg'); f=cv2.imread(D+'/k_etiq0_000.jpg'); h,w=n.shape[:2]; f=cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC)
I=next(v.pixels for q in OpenEXR.File(D+'/k_etiq_base.exr').parts for k,v in q.channels.items() if 'Object Index' in k).astype(np.float32); I=I[...,0] if I.ndim>2 else I; I=np.round(I)
print('indices',[(int(a),int(b)) for a,b in zip(*np.unique(I,return_counts=True)) if b>2000])
m=np.isin(I,(181,182)).astype(np.uint8); m=cv2.resize(m,(w,h),interpolation=0); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1)
# l'ombre de l'étiquette sur la boîte reste, plus douce ; le flou est fort (grande ouverture)
S=np.float32(n)*(1-m[...,None])+np.float32(f)*m[...,None]; k=np.float32(1-m); b=lambda i,s:cv2.GaussianBlur(i,(0,0),s); F=b(S*k[...,None],17.)/np.maximum(b(k,17.),1e-3)[...,None]; q=np.clip(b(k,17.)*1.6,0,1)[...,None]; F=F*q+b(np.float32(f),17.)*(1-q); F=b(F,8.)
cv2.imwrite(ICE+'/rendus/k_etiq_flou.jpg',np.uint8(np.clip(F,0,255)+.5),[1,95]); P=np.dstack([np.float32(n)*a[...,None],a*255]); y=np.arange(h,dtype=np.float32)[:,None]*np.ones(w,np.float32); f_=np.isin(cv2.resize(I,(w,h),interpolation=0),(181,)).any(1).argmax(); k1=np.clip((f_+10-y)/160,0,1)[...,None]; k2=np.clip((f_-140-y)/230,0,1)[...,None]; P=P*(1-k1)+b(P,3.5)*k1; P=P*(1-k2)+b(P,10.)*k2; A_=np.clip(P[...,3:],0,255); N_=np.uint8(np.clip(np.dstack([P[...,:3]/np.maximum(A_/255,1e-3),A_]),0,255)+.5)
cv2.imwrite(ICE+'/rendus/k_etiq_net.png',N_); print('ok',w,h)
