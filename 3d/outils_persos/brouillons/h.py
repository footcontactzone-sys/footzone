import sys,pickle,numpy as np,cv2
sys.path[:0]=['persos/groupe4','persos/groupe3','decors']
import voir3 as V3,loupe
from voir3 import style
st=style(1080,1920); L=[]
for n in('jordan','lucas','ines','enzo'):
    p=st.load('/tmp/m22/l_%s.exr'%n); h=int(p['Depth'].shape[0]*.30); a=np.clip(p['Combined'][:h,:,:3],0,1)**.45; i=np.round(p['Object Index'])
    if n=='jordan':
        a=a[:,150:500]; q=pickle.load(open('/tmp/m22/l_jordan.pkl','rb')); print(q['b']); r=i[620:700,180:250]; print(np.unique(r,return_counts=True))
        cv2.imwrite('/tmp/c.png',np.uint8(np.clip(p['Combined'][560:760,120:400,:3],0,1)**.45*255)[...,::-1])
    a=cv2.copyMakeBorder(a,0,400-min(400,a.shape[0]),0,8,0)[:400] if a.shape[0]<400 else a[:400]; L.append(a)
cv2.imwrite('/tmp/b.png',np.uint8(np.hstack(L)*255)[...,::-1])
