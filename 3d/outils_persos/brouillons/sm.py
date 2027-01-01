import sys,os; D3='/home/claude/footzone/3d'; sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
from voir2 import *; import encrage
s=scene(8); p=perso('mehdi'); st=style(1080,1080,seuils={1:encre('mehdi')}); I=[]
base=dict(bi=.035,ba=.3,lu=.10,ll=.26,grin=.6)
for v in (dict(mw=.262,cl=.085,cr=.095),dict(mw=.285,cl=.10,cr=.11,grin=.9,ll=.32),dict(mw=.285,mo=.15,ol=1.5,teeth=1,cl=.085,cr=.09,grin=.9,jaw=.3),dict(mw=.29,mo=.12,ol=1.5,teeth=2,cl=.085,cr=.09,grin=.9,jaw=.2)):
    f=dict(p.expr('neutre'),**base,gx=.25); f.update(v); p.pose(dict(handl=(-.46,-.16,-3.12),handr=(.46,-.16,-3.12),elbl=(-.45,1,-.2),elbr=(.45,1,-.2),chest=(-.02,0,.07),head=(-.04,.06,.52),face=f)); s.camera((1.6,-9,9.1),(.15,0,8.95),50); s.lights((0,0,8.5),(-.15,1),.75); cc=s.render('/tmp/sm.exr',640,640); cc.update(focus=10,petit=.9,encrage=dict(scene='nuit'),persos=[encrage.infos(p,f)]); I.append(np.uint8(np.clip(st.grade(st.load('/tmp/sm.exr'),cc,3),0,1)*255)[...,::-1][200:800,240:840])
cv2.imwrite('/tmp/x.jpg',np.hstack(I))
