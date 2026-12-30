import sys; sys.path[:0]=['/tmp/studio/semaine1']; import foule as F,cv2,numpy as np,math,fins as FI
from placement import PLACES
VG=(-36.,8.,math.pi/2); PAN=(-3.75,3.75,12.35,14.95); PANR=.03
def tr(x,y,z): c_,s_=math.cos(VG[2]),math.sin(VG[2]); return (VG[0]+c_*x-s_*y,VG[1]+s_*x+c_*y,z)
P=F.Plan('c_cintre',PLACES['c_cintre']); t=float(P.q.t[0]); cx,cz=(PAN[0]+PAN[1])/2,(PAN[2]+PAN[3])/2; w,h=(PAN[1]-PAN[0])/2,(PAN[3]-PAN[2])/2; co=[]
for a,b in((-1,1),(1,1),(1,-1),(-1,-1)): x,z=a*w,b*h; co.append(tr(cx+x*math.cos(PANR)+z*math.sin(PANR),5.5,cz-x*math.sin(PANR)+z*math.cos(PANR)))
f=P.q.fluide(t); W_,H_=f.shape[1],f.shape[0]; sil=cv2.resize(P.silhouette(t),(W_,H_),interpolation=cv2.INTER_CUBIC).clip(0,1); F.W,F.H=W_,H_; P.E=cv2.resize(P.E,(W_,H_)); P.Z=cv2.resize(P.Z,(W_,H_),interpolation=cv2.INTER_NEAREST); P.silhouette=lambda t_:sil
b=FI.Bache(co,(P.cam,P.to,P.lens),W_,H_,marge=.075); f=b.pose(f,sil); cv2.imwrite('/tmp/fin/c_cintre_f.png',P.image(t,f))
