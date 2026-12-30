import sys; sys.path[:0]=['/tmp/studio/semaine1']; import foule as F,cv2,numpy as np,math,fins as FI
from placement import PLACES
VG=(-36.,8.,math.pi/2); PAN=(-4.3,4.3,11.35,14.45); PANR=.03
def tr(x,y,z): c_,s_=math.cos(VG[2]),math.sin(VG[2]); return (VG[0]+c_*x-s_*y,VG[1]+s_*x+c_*y,z)
P=F.Plan('c_cintre',PLACES['c_cintre']); t=0.; cx,cz=(PAN[0]+PAN[1])/2,(PAN[2]+PAN[3])/2; w,h=(PAN[1]-PAN[0])/2,(PAN[3]-PAN[2])/2; co=[]
for a,b in((-1,1),(1,1),(1,-1),(-1,-1)): x,z=a*w,b*h; co.append(tr(cx+x*math.cos(PANR)+z*math.sin(PANR),5.5,cz-x*math.sin(PANR)+z*math.cos(PANR)))
b=FI.Bache(co,(P.cam,P.to,P.lens),810,1440,marge=.075); f=b.pose(P.q.fluide(t),P.silhouette(t)); cv2.imwrite('/tmp/fin/c_cintre_f.png',P.image(t,f))
