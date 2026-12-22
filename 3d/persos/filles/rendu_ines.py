"""python3 rendu_ines.py DOSSIER expr:vue,vue …   (expr : neutre determinee contente enervee ; vues : face 34 profil droit ex)"""
import sys; from visage import *; import ines,finition,cv2
D=sys.argv[1]; os.makedirs(D,exist_ok=True); s=scene(16); Y=dict(face=0,**{'34':-.66},profil=-np.pi/2,droit=np.pi/2,ex=-.30,dos=np.pi,q2=.66,qd=-2.35); st=style(seuils={1:1.},doux=(1,))
for a in sys.argv[2:]:
    e,V=a.split(':'); p=Perso(ines.config(e),1); k=p.k
    for v in V.split(','): p.pose(dict(loc=(0,0,0),yaw=Y[v],face={},head=dict(determinee=(.06,0,0),contente=(-.05,.05,0),enervee=(.10,-.03,0)).get(e,(0,0,0)) if v=='ex' else (0,0,0))); s.camera((0,-7.6*k,9.33*k),(0,0,9.39*k),27*.90); s.lights((0,0,9*k),(0,1),.58); T='/tmp/ri%d.exr'%os.getpid(); cc=s.render(T,720,1280,(.23,.77,.31,.69)); cc.update(focus=7.6*k,petit=0.); cv2.imwrite('%s/%s_%s.png'%(D,e,v),np.uint8(finition.styler(st,T,cc)*255)[640:1280,270:810,::-1])
    p.visible(0); print('ok',e,flush=True)
