"""têtes brutes : python3 tetes_calc.py DOSSIER clé…   (clé mehdi / rayan : base officielle avec les nouveaux yeux). Avec --avant : version d'avant (dossier parent)"""
import sys,os,math
AV='--avant' in sys.argv; A_=[a for a in sys.argv[1:] if a!='--avant']; ici=os.path.dirname(os.path.abspath(__file__))
if AV: sys.path[:]=[os.path.dirname(ici)]+[p for p in sys.path if os.path.abspath(p or '.')!=ici]
import moteur; from moteur import *; import cv2,persos as P0
D=A_[0]; os.makedirs(D,exist_ok=True); s=scene(16); w,h=720,1280
for cle in A_[1:]:
    if cle in('mehdi','rayan'): c=dict(dict(mehdi=P0.MEHDI,rayan=P0.RAYAN)[cle]); p=(P0 if AV else moteur.B).Char(dict(c)); k=1.; se={1:.085,2:.026}
    else: c=fiche(cle); p=Perso(c,1); k=p.k; se={1:seuil(c)}
    st=style(seuils=se); z=.80 if cle=='ines' else .94 if cle=='theo' else 1.
    for v,y in(('face',0),('34',-.78),('profil',-math.pi/2)):
        p.pose(dict(loc=(0,0,0),yaw=y,face={})); dz=-.10 if cle=='ines' else 0; s.camera((0,-7.6*k,9.40*k+dz),(0,0,9.46*k+dz),27*z); s.lights((0,0,9*k),(0,1),.62); T='/tmp/tc%d.exr'%os.getpid(); cc=s.render(T,w,h,(.23,.77,.31,.69)); cc.update(focus=7.6*k,petit=0.); im=np.uint8(st.cl(st.grade(st.load(T),cc,3))*255)[640:1280,270:810,::-1]; cv2.imwrite('%s/%s_%s_%s.png'%(D,'avant' if AV else 'apres',cle,v),im)
    p.visible(0); print('ok',cle,flush=True)
