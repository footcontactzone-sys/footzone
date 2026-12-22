"""TEST, rien n'est appliqué : Mehdi et Rayan avec les yeux d'Inès. python3 test_yeux.py DOSSIER mehdi,rayan"""
import sys; from visage import *; import cv2,persos as P0
D=sys.argv[1]; os.makedirs(D,exist_ok=True); s=scene(16)
for cle in sys.argv[2].split(','):
    c=dict(dict(mehdi=P0.MEHDI,rayan=P0.RAYAN)[cle])
    for n,cf in(('actuel',c),('test',dict(c,yeux_f={}))):
        p=B.Char(dict(cf)); st=style(seuils={1:.085 if cle=='mehdi' or 1 else 0,2:.026})
        for v,y in(('face',0),('34',-.70),('profil',-np.pi/2)): p.pose(dict(loc=(0,0,0),yaw=y,face={})); s.camera((0,-7.6,9.40),(0,0,9.46),27); s.lights((0,0,9),(0,1),.62); T='/tmp/ty%d.exr'%os.getpid(); cc=s.render(T,720,1280,(.23,.77,.31,.69)); cc.update(focus=7.6,petit=0.); cv2.imwrite('%s/%s_%s_%s.png'%(D,cle,n,v),np.uint8(st.cl(st.grade(st.load(T),cc,3))*255)[640:1280,270:810,::-1])
        p.visible(0); print('ok',cle,n,flush=True)
