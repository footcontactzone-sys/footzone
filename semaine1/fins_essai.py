import sys; NOM=sys.argv[1]; FICH=sys.argv[2]; SORT=sys.argv[3]; sys.path[:0]=['/tmp/studio/semaine1']; sys.argv=['x','/tmp/fin/rien.mp4']
from moteur import *; import fins as FI
XB,YB=17.2,56.6; cx=XB+1.20
cx=XB+1.80
PL={'e_banc':dict(vue=((cx,YB-32.5,7.8),(cx,YB,7.3),33),coins=[(XB-4.0,59.70,13.0),(XB+7.5,59.70,13.0),(XB+7.5,59.70,8.3),(XB-4.0,59.70,8.3)],tit=haut(("« J'AI FAILLI",'',104),('','SIGNER PRO »',140),y=272,e=1.12),voile=voile(330,540,.36))}
import math; VA=(8.,-2.,-.85)
def trA(x,y,z): c_,s_=math.cos(VA[2]),math.sin(VA[2]); return (VA[0]+c_*x-s_*y,VA[1]+s_*x+c_*y,z)
TF=dict(x0=-11.2,x1=4.6,z0=9.7,z1=15.6,y=29.)
PL['t_part']=dict(tit=haut(("« Y'AVAIT ",'FAUTE ! »',122),y=262),voile=voile(230,430,.38))
PL['c_cintre']=dict(tit=haut(("PLUS QU'",'UN JOUR',124),y=262),voile=voile(230,430,.38),bas=[Calque([([(v,BL)],36)],y,cx=627,ombre=1.) for v,y in(('Gratuit, sans achat.',1428),('Règlement dans l\'appli.',1478))])
p=PL[NOM]; f=cv2.imread(FICH); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4); f=FI.Bache(p['coins'],p['vue']).pose(f) if 'coins' in p else f; f=pv(f,p['voile'])
if NOM=='c_cintre':          # un voile doux derrière la mention, dans le vide entre le petit frère et Nassim
    y_,x_=np.mgrid[0:H,0:W].astype(np.float32); a_=.62*np.exp(-(np.abs((x_-630)/185)**4+np.abs((y_-1448)/78)**4)); sil=cv2.resize(np.float32(np.unpackbits(np.load('/tmp/studio/semaine1/masques/c_cintre.npz')['m'][0])[:810*1440].reshape(1440,810)),(W,H)); a_=(a_*(1-cv2.GaussianBlur(sil,(0,0),1.5)))[...,None]; f=np.uint8(f*(1-a_)+np.float32([48,34,14])*a_)
p['tit'].pose(f); [b_.pose(f) for b_ in p.get('bas',[])]; cv2.imwrite(SORT,f,[1,94])
