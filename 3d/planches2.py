import sys; from voirt import *
def T(s,t,x,y,z,col='#ffffff',off=4,stroke=6): return text(s,t,x,y,z,col,off,stroke=stroke)
ink=hexc('#0a0626')
for n in('mehdi','rayan'):
    s=np.zeros((H,W,3),np.float32)
    for i,v in enumerate(('face','34','profil')):
        for j,T_ in enumerate(('avant','apres')): s[i*640:i*640+640,j*540:j*540+540]=np.float32(im('%s_%s_%s'%(T_,n,v))[640:1280,270:810])[...,::-1]/255
    s[:,537:543]=ink; s[637:643]=ink; s[1277:1283]=ink; s=T(s,'AVANT',105,52,58); s=T(s,'APRÈS',645,52,58,'#ffd84d'); cv2.imwrite('/home/claude/out/footzone-3d-tetes-%s.jpg'%n,np.uint8(cl(s)*255)[...,::-1],[1,95])
s=np.zeros((H,W,3),np.float32)
for i,n in enumerate(('mehdi','rayan')): s[i*960:i*960+960]=np.float32(im('apres_%s_effort'%n)[480:1440])[...,::-1]/255
s[956:964]=ink; cv2.imwrite('/home/claude/out/footzone-3d-tetes-effort.jpg',np.uint8(cl(s)*255)[...,::-1],[1,95])
cv2.imwrite('/home/claude/out/footzone-3d-tetes-en-pied.jpg',cv2.imread('/tmp/A.jpg'),[1,95])
O=[cv2.resize(cv2.imread('/home/claude/out/footzone-3d-tetes-%s.jpg'%n),(810,1440),interpolation=cv2.INTER_AREA) for n in('mehdi','rayan','effort')]; cv2.imwrite('/tmp/d.jpg',np.hstack(O))
