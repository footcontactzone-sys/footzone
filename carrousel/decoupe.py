import sys; sys.path[:0]=['/tmp/studio/3d']
import numpy as np,cv2,post,os
S='/tmp/rv/final/'; O='/tmp/studio/carrousel/persos/'; os.makedirs(O,exist_ok=True); el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def coupe(nom,exr,jpg,garde,boite=None,epais=9):
    ix=np.round(post.load(exr)['Object Index']).astype(int); im=cv2.imread(S+jpg+'.jpg'); m=np.uint8(garde(ix))*255; n,l,st,_=cv2.connectedComponentsWithStats(m)
    m=np.uint8(np.isin(l,[k for k in range(1,n) if st[k,4]>900]))*255; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,el(5)); d=cv2.dilate(m,el(epais)); a=cv2.GaussianBlur(d,(0,0),1.1)
    # le liseré de couleur du décor est remplacé par l'encre du contour, juste sur le bord
    bord=np.float32(cv2.GaussianBlur(cv2.subtract(d,cv2.erode(cv2.dilate(m,el(3)),el(3))),(0,0),.8))/255; l_=im.min(2).astype(np.float32); enc=np.float32([28,12,16]); f=np.clip(bord*np.clip((l_-0)/60,0,1)*.0+bord*.85,0,1)[...,None]; im=np.uint8(im*(1-f)+enc*f)
    y,x=np.where(a>8); x0,x1,y0,y1=x.min(),x.max()+1,y.min(),y.max()+1
    if boite: x0,y0,x1,y1=[int(v) for v in (max(x0,boite[0]),max(y0,boite[1]),min(x1,boite[2]),min(y1,boite[3]))]
    cv2.imwrite(O+nom+'.png',np.dstack([im,a])[y0:y1,x0:x1]); print(nom,(x0,y0,x1,y1))
coupe('mehdi-maillots','/tmp/rv/ms/Z0.exr','s/Z0',lambda i:((i>=11)&(i<=17))|((i>=146)&(i<=148)))
coupe('mehdi-bras-leves','/tmp/rv/ms/L24.exr','s/L24',lambda i:(i>=11)&(i<=17))
coupe('karim','/tmp/rv/mc/K9.exr','c/K9',lambda i:(i>=20)&(i<=29))
coupe('potes','/tmp/rv/mc/R40.exr','c/R40',lambda i:(i>=11)&(i<=69))
def moussa(i):
    return ((i>=41)&(i<=49))|(i==97)
coupe('moussa-ballon','/tmp/rv/mc/A2.exr','c/A2',moussa)
