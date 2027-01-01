import sys; sys.path[:0]=['/tmp/studio/3d/persos/groupe2','/tmp/studio/3d/persos/filles','/tmp/studio/3d/persos/v2']
from voir2 import *
s=scene(6); L=[]
for cle in sys.argv[2:]:
    p=perso(cle); st=style(seuils={1:encre(cle)}); k=getattr(p,'k',1.); R=[]
    for y,P in((0,{}),(-.8,{}),(np.pi,{}),(0.25,dict(chest=(.14,.05,.10),handr=(.7,-1.3,-.9),elbr=(1,.3,-.4),mainr='ouverte'))):
        p.pose(attrape(p,dict(dict(p.c.get('pose0',{}),loc=(0,0,0),yaw=y,face=p.expr('neutre')),**P))); s.camera((0,-10.5*k,8.3*k),(0,0,7.75*k),32); s.lights((0,0,8*k),(0,1),.7); cc=s.render('/tmp/rv/cv.exr',540,960); cc.update(focus=10*k,petit=.2); im=(st.cl(st.grade(st.load('/tmp/rv/cv.exr'),cc,3))*255).astype('uint8')[...,::-1]; R.append(cv2.resize(im[420:1560],(620,int(1140*620/1080)),interpolation=cv2.INTER_AREA)); print(cle,y,'marge',p.cordons[0].marge,p.cordons[0].marge_bout,flush=True)
    p.visible(0); L.append(np.hstack(R))
cv2.imwrite(sys.argv[1],np.vstack(L),[1,92])
