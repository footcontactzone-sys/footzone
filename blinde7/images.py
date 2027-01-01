"""Les trois images à valider de « Blindé 7 » : le début, le gardien, la fin.   python3 images.py DOSSIER_FROID SORTIE [température]"""
import sys,os,math; D,S=sys.argv[1:3]; DEG=sys.argv[3] if len(sys.argv)>3 else '1'; ICI7=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICI7+'/../semaine1']; sys.argv=['images.py','/tmp/b7/_.mp4']
from moteur import *; from couleurs_persos import dit; import fins as FI
DEGRES={'0':'ZÉRO DEGRÉ, ','1':'1 DEGRÉ, '}.get(DEG,DEG+' DEGRÉS, ')
TITRE=haut((DEGRES.strip(),'',190),('','CITY BLINDÉ',190),y=462,e=1.20)
PAN=dict(x0=-7.80,x1=.60,z0=4.66,z1=8.16,y=54.3,r=-.022); VUE_FIN=((-3.6,51.6-26.,9.8),(-3.6,51.6,6.3),33)
def coins(m=.10):
    """les quatre coins du panneau (bord compris dans la marge m)"""
    cx,cz=(PAN['x0']+PAN['x1'])/2,(PAN['z0']+PAN['z1'])/2; w,h=(PAN['x1']-PAN['x0'])/2-m,(PAN['z1']-PAN['z0'])/2-m; c,s=math.cos(PAN['r']),math.sin(PAN['r']); return [(cx+a*w*c+b*h*s,PAN['y']-.08,cz-a*w*s+b*h*c) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))]
def lis(n): return cv2.imread('%s/%s.png'%(D,n))
if __name__=='__main__':
    os.makedirs(S,exist_ok=True); w=lambda n,f:cv2.imwrite('%s/%s.jpg'%(S,n),f,[1,94])
    f=pv(lis('b_debut'),VN); f=finit(f,0.,[(0.,9.,TITRE)]); w('blinde-7-image-1-debut',f)
    f=pv(lis('b_gardien'),voile(250,560,.72)); f=finit(f,0.,[(0.,9.,dit('gardien',('JE PLONGE PAS, MOI.',165),y=392))]); w('blinde-7-image-2-gardien',f)
    f=FI.Bache(coins(),VUE_FIN,marge=.085).pose(lis('b_fin')); f=pv(f,voile(330,620,.62)); pop(dit('gardien',('FERMEZ LA CAGE,',150),("Y'A UN COURANT D'AIR.",118),y=262,e=1.10),f,1.); w('blinde-7-image-3-fin',f)
