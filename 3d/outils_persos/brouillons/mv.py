import sys; sys.path.insert(0,'/home/claude/footzone/3d'); from choreo import *; from scene import Scene; import cv2,post
s=Scene(8); m,r,b,rap=prepare(s.M,s.R); print(rap); I=[]
for k in eval(sys.argv[1]):
    pl=next(p for p in PLANS if p['k'][0]<=k<p['k'][1]); q=sys.argv[3] if len(sys.argv)>3 else 'm'; a=m if q=='m' else r; o=r if q=='m' else m; a.ch.visible(1); o.ch.visible(0); a.ch.pose(a.P(float(k))); s.E.ball.matrix_world=b.mat(float(k)); H=np.array(a.ch.HD); h=H@[0,-.2,.0,1]; d=unit(H[:3,:3]@A(.25,-1,.05)); to=Vector(h[:3]+A(0,0,-.3)); cam=Vector(h[:3]+d*8)
    s.camera(cam,to,33); s.lights(tuple(to),tuple((to-cam)[:2]),.7); c=s.render('/tmp/mv.exr',540,960,(.1,.9,.27,.73)); c.update(focus=8.,petit=0.); im=np.uint8(post.cl(post.grade(post.load('/tmp/mv.exr'),c,3))*255)[530:1390,110:970,::-1].copy(); im=cv2.resize(im,(430,430),interpolation=3); cv2.putText(im,str(k),(8,28),0,.9,(255,255,255),2); I.append(im); print(k,flush=True)
n=6
while len(I)%n: I.append(np.zeros_like(I[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
