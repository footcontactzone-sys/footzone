import sys; NOM=sys.argv[1]; FICH=sys.argv[2]; SORT=sys.argv[3]; sys.path[:0]=['/tmp/studio/semaine1']; sys.argv=['x','/tmp/fin/rien.mp4']
from moteur import *; import fins as FI
XB,YB=17.2,56.6; cx=XB+1.20
PL={'e_banc':dict(vue=((cx,YB-29.5,7.6),(cx,YB,7.15),33),coins=[(XB-4.6,59.70,12.95),(XB+6.9,59.70,12.95),(XB+6.9,59.70,8.35),(XB-4.6,59.70,8.35)],tit=haut(("« J'AI FAILLI",'',98),('','SIGNER PRO »',132),y=322,e=1.06),voile=voile(300,520,.42))}
p=PL[NOM]; f=cv2.imread(FICH); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4); f=FI.Bache(p['coins'],p['vue']).pose(f); f=pv(f,p['voile']); p['tit'].pose(f); SIG.pose(f); MENTION.pose(f); cv2.imwrite(SORT,f,[1,94])
