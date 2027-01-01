import sys,os,pickle; D3='/home/claude/footzone/3d'; sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
from voir2 import *
st=style(1080,1920,seuils={1:encre('mehdi')}); st.sky=lambda *a,**k:np.zeros((1920,1080,3),np.float32)+B.lin('#8fa3d8').astype(np.float32); D='/tmp/gestes360/'
for g in('arret','telephone','regard'):
    for i in range(18):
        n=D+'mehdi_%s_%02d'%(g,i); cc=pickle.load(open(n+'.pkl','rb')); r=st.load(n+'.exr'); x=st.cl(st.grade(r,cc,3)); im=cv2.resize(np.uint8(x*255)[...,::-1],(360,640),interpolation=cv2.INTER_AREA); old=cv2.imread(n+'.png'); d=np.abs(im.astype(int)-old).mean(); print(g,i,round(float(d),3)) if d>.02 else 0
        if (np.round(r['Object Index'])==98).any() and g=='telephone': print('ecran',i); continue
        cv2.imwrite(n+'.png',im)
