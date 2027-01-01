import sys; D3='/tmp/studio/3d'; sys.path[:0]=[D3+'/objets',D3+'/persos/groupe2',D3+'/persos/filles',D3+'/persos/v2',D3]
from voir2 import *; from telephone import Telephone; import bpy
s=scene(6)
for o in list(bpy.data.objects):
    if o.type not in('CAMERA','LIGHT') and o is not s.E.ball: bpy.data.objects.remove(o)
s.sun.data.energy=0; s.sun2.data.energy=0
T=Telephone(B,'/tmp/studio/stmg3d/cap/chat1.png',idx=96); T.main_fine(); T.poser(np.eye(4)); B.obj('fond',[(-9,6,-9),(9,6,-9),(9,6,9),(-9,6,9)],[(0,1,2,3)],B.mat('fond','#2f8f6a',rough=.9),143)
st=style(1080,1920,{1:encre('kevin')}); L=[]
for i,(cam,to) in enumerate((((0,-1.95,.10),(0,0,-.02)),((1.2,-1.4,.10),(.05,0,-.05)))):
    s.S.cycles.samples=6; s.lights((0,1.,0),(0,1),1.0); s.key.data.color=(1,.96,.90); s.r1.data.energy*=.12; s.r2.data.energy*=.0; s.camera(cam,to,34); cc=s.render('/tmp/rv/tv.exr',540,960); cc.update(focus=2.,petit=.6,lisse=0.,encrage=dict(scene='jour')); pp=st.load('/tmp/rv/tv.exr'); R=cc['cam'][:3,:3]; cc['lumiere']=-.35*R[:,0]+1.0*R[:,2]+A(0,0,.5); i_=np.round(pp['Object Index']); m_=(i_==11)[...,None]; q_=pp['Combined'].copy(); q_[...,:3]=np.where(m_,q_[...,:3]*1.35,q_[...,:3]); pp['Combined']=q_; im=np.clip(st.grade(pp,cc,3),0,1).astype(np.float32); import style_peau; im=style_peau.chaude(im,cv2.resize(np.float32(i_==11),(1080,1920)),'#dda07c'); T.cap=cv2.imread('/tmp/studio/stmg3d/cap/chat1.png'); pp=st.load('/tmp/rv/tv.exr'); im=T.coller(np.clip(im,0,1).astype(np.float32),pp['Object Index'],cc,1080,1920); L.append(np.uint8(np.clip(im,0,1)*255)[...,::-1])
cv2.imwrite(sys.argv[1],cv2.resize(np.hstack(L),None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA),[1,92])
