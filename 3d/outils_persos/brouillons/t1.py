import sys; sys.path.insert(0,'/home/claude/footzone/3d'); import time,numpy as np,cv2; from scene import *; import post
s=Scene(10); s.R.visible(0); s.M.visible(1); s.ball((0,-900,0)); O=[]
def im(E,y=0):
    s.M.pose(dict(loc=(0,0,0),yaw=y,face=E)); s.camera((0,-7.6,9.4),(0,0,9.46),27); s.lights((0,0,9),(0,1),.62); c=s.render('/tmp/t1.exr',540,960,(.23,.77,.31,.69)); c.update(focus=7.6,petit=0.); O.append(np.uint8(post.cl(post.grade(post.load('/tmp/t1.exr'),c,3))*255)[640:1280,270:810,::-1])
X=s.M.expr
t=time.time(); im({}); print('image',time.time()-t); im(dict(clin=.5)); im(dict(clin=1)); im(dict(plis=1)); im(dict(gx=-1)); im(dict(gx=1)); im(dict(gz=1)); im(dict(gz=-1))
for n in('enerve','surprise','content','decu'): im(X(n))
im({},-.7); im(dict(clin=1),-.7); im({},-np.pi/2); im(dict(clin=1),-np.pi/2)
cv2.imwrite('/tmp/t1.jpg',np.vstack([np.hstack(O[i:i+4]) for i in range(0,16,4)]))
