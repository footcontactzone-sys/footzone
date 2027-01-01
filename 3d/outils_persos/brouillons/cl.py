import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']; from voir2 import *
R=[]
for c in GROUPE2:
    s=scene(6); p=perso(c); st=style(seuils={1:encre(c)}); L=[]
    for e in(dict(clin=.5),dict(clin=1.),dict(gx=-1.),dict(gx=1.)): L.append(cv2.resize(vue(s,p,st,'face',P=dict(face=dict(p.expr('neutre'),**e)))[180:640,130:590],(300,300)))
    R.append(np.hstack(L))
cv2.imwrite('/tmp/cl.jpg',np.vstack(R)); print('ok')
