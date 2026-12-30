import sys; sys.path[:0]=['/tmp/studio/semaine1']; import foule as F,cv2,numpy as np,math,fins as FI
from placement import PLACES
VA=(8.,-2.,-.85)
def trA(x,y,z): c_,s_=math.cos(VA[2]),math.sin(VA[2]); return (VA[0]+c_*x-s_*y,VA[1]+s_*x+c_*y,z)
TF=dict(x0=-11.2,x1=4.6,z0=9.7,z1=15.6,y=29.)
P=F.Plan('t_part',PLACES['t_part']); t=23/12; f=P.q.fluide(t); w,h=f.shape[1],f.shape[0]
sil=cv2.resize(P.silhouette(t),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1); F.W,F.H=w,h; P.E=cv2.resize(P.E,(w,h)); P.Z=cv2.resize(P.Z,(w,h),interpolation=cv2.INTER_NEAREST); P.silhouette=lambda t_:sil
TX=dict(TF,x1=2.0)          # le logo à gauche de la tête de l'arbitre, jamais dessous
b=FI.Bache([trA(TX[a],TF['y'],TF[c]) for a,c in(('x0','z1'),('x1','z1'),('x1','z0'),('x0','z0'))],(P.cam,P.to,P.lens),w,h,marge=.10,haut=.10)
f=b.pose(f,sil); im=P.image(t,f); cv2.imwrite('/tmp/fin/t_part_f.png',im)
if len(sys.argv)>1:          # repérage : le nom de chacun
    for g in P.L:
        u,d=P.ou(g,t); V=(P.C[0]+P.G[0]*d+P.R[0]*u,P.C[1]+P.G[1]*d+P.R[1]*u,0.); x,y,p,e=F.proj(V,P.cam,P.to,P.lens,w,h); print(g['c'],round(u,1),round(d,1),'x',int(x),'y',int(y)); cv2.putText(im,g['c'][2:],(int(x)-30,int(y)-int(e*3)),0,.8,(0,0,255),2)
    cv2.imwrite('/tmp/fin/rep.jpg',im[480:1500])
