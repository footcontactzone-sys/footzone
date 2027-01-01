import sys; sys.path.insert(0,'/home/claude/footzone/3d/persos/filles'); from garcons import *; import finition,cv2
s=scene(12); p=perso('ines'); st=style(seuils={1:1.},doux=(1,)); O=[]; k=getattr(p,'k',1.); X=p.expr
def im(E,y,cz=9.35,f=38):
    p.pose(dict(loc=(0,0,0),yaw=y,face=X(E))); s.camera((0,-7.6*k,cz*k),(0,0,cz*k),f); s.lights((0,0,9*k),(0,1),.60); T='/tmp/q.exr'; c=s.render(T,540,960,(.0,1.,.25,.75)); c.update(focus=7.6*k,petit=0.); O.append(np.uint8(finition.styler(st,T,c)*255)[480:1440,:,::-1])
for y in(0,-.66,-1.57,2.6): im('neutre',y)
cv2.imwrite('/tmp/q.jpg',cv2.resize(np.vstack([np.hstack(O[:2]),np.hstack(O[2:4])]),None,fx=.9,fy=.9,interpolation=3)); np.save('/tmp/q.npy',np.array(O)); print(O[0].shape)
