import sys; NOM=sys.argv[1]; FICH=sys.argv[2]; SORT=sys.argv[3]; sys.path[:0]=['/tmp/studio/semaine1']; sys.argv=['x','/tmp/fin/rien.mp4']
from moteur import *; import fins as FI
XB,YB=17.2,56.6; cx=XB+1.20
cx=XB+1.80
PL={'e_banc':dict(vue=((cx,YB-32.5,7.8),(cx,YB,7.3),33),coins=[(XB-4.0,59.70,13.0),(XB+7.5,59.70,13.0),(XB+7.5,59.70,8.3),(XB-4.0,59.70,8.3)],tit=haut(("« J'AI FAILLI",'',104),('','SIGNER PRO »',140),y=272,e=1.12),voile=voile(330,540,.36))}
import math; VA=(8.,-2.,-.85)
def trA(x,y,z): c_,s_=math.cos(VA[2]),math.sin(VA[2]); return (VA[0]+c_*x-s_*y,VA[1]+s_*x+c_*y,z)
TF=dict(x0=-11.2,x1=4.6,z0=9.7,z1=15.6,y=29.)
PL['t_part']=dict(tit=haut(("« Y'AVAIT ",'FAUTE ! »',122),y=262),voile=voile(230,430,.38))
PL['c_cintre']=dict(tit=haut(("PLUS QU'",'UN JOUR',140),y=362),voile=voile(280,480,.42),bas=Calque([([('Gratuit, sans achat. Règlement dans l\'appli.',BL)],40)],1846,ombre=.9,maxi=960))
p=PL[NOM]; f=cv2.imread(FICH); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4); f=FI.Bache(p['coins'],p['vue']).pose(f) if 'coins' in p else f; f=pv(f,p['voile']); p['tit'].pose(f); p['bas'].pose(f) if 'bas' in p else None; cv2.imwrite(SORT,f,[1,94])
