import sys,os,pickle; D3='/tmp/studio/3d'; os.chdir(D3+'/persos/groupe2'); sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos',D3]; sys.argv=['x']
import numpy as np,cv2; from voir2 import *
A=lambda *a:np.array(a,float); st=style(1080,1920,{1:.085,2:.10}); D='/tmp/rv/v3t/'; L=[]
for n in ('A4','B4','Z0'):
    r=[]
    for li,g in ((None,1.),((-.45,.95,.55),1.),((-.45,.95,.55),1.3),((-.35,1.1,.35),1.3)):
        cc=pickle.load(open(D+n+'.pkl','rb')); pp=st.load(D+n+'.exr'); R=cc['cam'][:3,:3]
        if li: cc['lumiere']=li[0]*R[:,0]+li[1]*R[:,2]+A(0,0,li[2])
        i=np.round(pp['Object Index']); m=((i>=10)&(i<30)&(i%10<=1))[...,None]; pp['Combined']=pp['Combined'].copy(); pp['Combined'][...,:3]=np.where(m,pp['Combined'][...,:3]*g,pp['Combined'][...,:3]); im=np.uint8(np.clip(st.grade(pp,cc,5),0,1)*255)[...,::-1]; y=dict(A4=700,B4=430,Z0=560)[n]; r.append(im[y:y+620,240:860])
    L.append(np.hstack(r))
cv2.imwrite('/tmp/rv/PE.jpg',cv2.resize(np.vstack(L),(1984,1488),interpolation=cv2.INTER_AREA))
