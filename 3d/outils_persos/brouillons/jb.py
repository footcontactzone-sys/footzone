import sys,os,pickle; D3='/home/claude/footzone/3d'; sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
from voir2 import *; st=style(1080,1920,seuils={1:encre('mehdi')}); D='/tmp/marche/'; I=[]
for i in(0,2,4,6,8,9,10,12): cc=pickle.load(open(D+'%02d.pkl'%i,'rb')); I.append((np.clip(st.grade(st.load(D+'%02d.exr'%i),cc,i),0,1)*255).astype('uint8')[900:1800,200:850,::-1])
cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack(I[:4]),np.hstack(I[4:])]))
