"""python3 compose.py DOSSIER SORTIE : pose les deux Yanis détourés sur le même décor, lumière du soleil couchant, ombres au sol"""
import cv2,numpy as np,sys; from decor_volee import *
D,S=sys.argv[1:3]; CROCHETS=dict(v_lever=[(325,885,366,945)],v_volee=[(232,1028,268,1062)]); B=fond()
for nom,sortie,pieds,bal in(('v_lever','image-1-debut',[(-.35,-.1),(1.8,-1.9)],(1.9,-2.6)),('v_volee','image-2-volee',[(-.37,.3)],(3.2,-3.6))):
    q=cv2.imread(D+'/%s_000.webp'%nom,-1).astype(np.float32)/255; a=q[...,3]; c=q[...,2::-1]; im=B.copy()
    for x0,y0,x1,y1 in CROCHETS[nom]: z=a[y0-20:y1+20,x0-20:x1+20]; a[y0:y1,x0:x1]=np.minimum(a[y0:y1,x0:x1],cv2.GaussianBlur(cv2.morphologyEx(z,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),(0,0),.6)[20:-20,20:-20])          # petites pointes noires au bord du maillot
    # ombre au sol : la silhouette couchée vers la caméra, à l'opposé du soleil
    ys,xs=np.where(a>.5); yb=pr(pieds[0][0],pieds[0][1],0)[1]; xb=pr(pieds[0][0],pieds[0][1],0)[0]; k=.40; M=np.float32([[1,.42,-.42*yb],[0,-k,yb*(1+k)]]); sh=cv2.warpAffine(a,M,(W,H)); sh=cv2.GaussianBlur(sh,(0,0),3)*ss(HZ+150,HZ+190,Y)*(.62-.25*ss(yb,H,Y)); 
    for (x,y) in pieds[:1]: u=pr(x,y,0); sh=np.maximum(sh,.75*np.exp(-(((X-u[0])/95)**2+((Y-u[1]+4)/17)**2)**1.3))
    im=im*(1-sh[...,None])+hexc('#150b2c')*sh[...,None]
    # lumière : chaude du côté du soleil, violette de l'autre ; liseré
    L=(c@np.float32([.3,.59,.11]))[...,None]; g=ss(150,950,X)[...,None]; c=np.clip(c*(hexc('#e9b8d2')*(1-g)+hexc('#ffd9b0')*g)*1.03,0,1)
    f=cv2.GaussianBlur(a,(0,0),5); gx,gy=cv2.Sobel(f,cv2.CV_32F,1,0),cv2.Sobel(f,cv2.CV_32F,0,1); n=np.hypot(gx,gy)+1e-4; cote=np.clip(-(gx*.86-gy*.25)/n,0,1); d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); rim=ss(15,6,d)*ss(3.4,5.,d)*ss(.25,.7,cote); rim=cv2.GaussianBlur(rim,(0,0),.9); enc=ss(.10,.28,L[...,0]); c=c+(hexc('#ffc777')-c)*(rim*enc*.80)[...,None]
    im=im*(1-a[...,None])+c*a[...,None]; gl=np.exp(-((X-SX)**2+(Y-SY)**2)/(2*330**2))[...,None]*.13; im=1-(1-np.clip(im,0,1))*(1-hexc('#ff9a4a')*gl)
    cv2.imwrite(S+'/%s.png'%sortie,np.uint8(np.clip(im,0,1)[...,::-1]*255+.5))
