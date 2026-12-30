import sys; sys.path[:0]=['/tmp/studio/semaine1']; import foule as F,cv2,numpy as np,math,fins as FI
from placement import PLACES
VA=(8.,-2.,-.85)
def trA(x,y,z): c_,s_=math.cos(VA[2]),math.sin(VA[2]); return (VA[0]+c_*x-s_*y,VA[1]+s_*x+c_*y,z)
TF=dict(x0=-11.2,x1=4.6,z0=9.7,z1=15.6,y=29.)
P=F.Plan('t_part',PLACES['t_part']); t=23/12; b=FI.Bache([trA(TF[a],TF['y'],TF[c]) for a,c in(('x0','z1'),('x1','z1'),('x1','z0'),('x0','z0'))],(P.cam,P.to,P.lens),810,1440,marge=.125,haut=.055)
f=P.q.fluide(t); f=b.pose(f,P.silhouette(t)); im=P.image(t,f); cv2.imwrite('/tmp/fin/t_part_f.png',im)
