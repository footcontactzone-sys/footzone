"""5 vues d'un visage : python3 profils.py DOSSIER cle [--avant]   (--avant : dossier ../_avant)"""
import sys,os,math
AV='--avant' in sys.argv; ici=os.path.dirname(os.path.abspath(__file__))
if AV: sys.path[:]=[os.path.dirname(ici)+'/_avant']+[p for p in sys.path if os.path.abspath(p or '.')!=ici]
from moteur import *; import cv2,expressions
D,cle=sys.argv[1:3]; V=sys.argv[3].split(',') if len(sys.argv)>3 and sys.argv[3][0]!='-' else ['face','34','gauche','droit','enerve']; os.makedirs(D,exist_ok=True); s=scene(16); c=fiche(cle); p=Perso(c,1); k=p.k; st=style(seuils={1:seuil(c)}); z=.80 if c.get('femme') else 1.; dz=-.10 if c.get('femme') else 0
Y=dict(face=0,**{'34':-.78},gauche=-math.pi/2,droit=math.pi/2,enerve=-math.pi/2)
for v in V:
    p.pose(dict(loc=(0,0,0),yaw=Y[v],face=expressions.E['colere_ines' if v=='enerve' else 'neutre'] if 'colere_ines' in expressions.E else expressions.E['colere' if v=='enerve' else 'neutre'],head=(.05,0,0) if v=='enerve' else (0,0,0))); s.camera((0,-7.6*k,9.40*k+dz),(0,0,9.46*k+dz),27*z); s.lights((0,0,9*k),(0,1),.62); T='/tmp/pr%d.exr'%os.getpid(); cc=s.render(T,720,1280,(.23,.77,.31,.69)); cc.update(focus=7.6*k,petit=0.); cv2.imwrite('%s/%s_%s_%s.png'%(D,'avant' if AV else 'apres',cle,v),np.uint8(st.cl(st.grade(st.load(T),cc,3))*255)[640:1280,270:810,::-1])
print('ok')
