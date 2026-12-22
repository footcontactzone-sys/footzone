"""python3 rendu.py DOSSIER A,B,C face,34,profil [largeur]"""
import sys; from visage import *; import fiches,cv2
D,L,V=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(','); w=int(sys.argv[4]) if len(sys.argv)>4 else 720; os.makedirs(D,exist_ok=True); s=scene(16); Y=dict(face=0,**{'34':-.66},profil=-np.pi/2,droit=np.pi/2,q2=.70)
for l in L:
    c=fiches.config(l); p=Perso(c,1); k=p.k; st=style(seuils={1:seuil(c)},doux=(1,))
    for v in V: p.pose(dict(loc=(0,0,0),yaw=Y[v],face={})); s.camera((0,-7.6*k,9.33*k),(0,0,9.39*k),27*.90); s.lights((0,0,9*k),(0,1),.58); T='/tmp/rf%d.exr'%os.getpid(); cc=s.render(T,w,w*16//9,(.23,.77,.31,.69)); cc.update(focus=7.6*k,petit=0.,lisse=1.); cv2.imwrite('%s/%s_%s.png'%(D,l,v),np.uint8(st.cl(st.grade(st.load(T),cc,3))*255)[640:1280,270:810,::-1])
    p.visible(0); print('ok',l,flush=True)
