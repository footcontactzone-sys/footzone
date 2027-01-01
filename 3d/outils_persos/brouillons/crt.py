import sys; sys.path[:0]=['/home/claude/footzone/3d']
import pickle,types,cv2,numpy as np,trait,time
d=pickle.load(open('/tmp/tr.pkl','rb')); cl=lambda x:np.clip(x,0,1)
def shift(a,dx,dy): return cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE)
m=types.SimpleNamespace(**d['m'],hexc=lambda h:np.float32([int(h[i:i+2],16)/255 for i in(1,3,5)]),lum=lambda a:a@np.float32([.2126,.7152,.0722]),shift=shift)
import inspect; src=inspect.getsource(trait.poser).replace("    c['ink']=A;","    globals()['Z']=dict(ex=ex,inn=inn,ki=ki.astype(np.float32),I=I,A=A,zone=zone,la=la,sd=sd,lieu=lieu)\n    c['ink']=A;"); exec(src,trait.__dict__)
im=trait.poser(m,d['s'],d['E'],d['N'],None,d['c'],d['idx'],d['hero'],d['char'],d['TT'],d['MI']); Z=trait.Z
cv2.imwrite('/tmp/cg.png',np.uint8(cl(im)*255)[...,::-1])
x,y,w=map(int,sys.argv[1:4]); f=lambda a:cv2.resize(np.uint8(cl(a[y:y+w,x:x+w] if a.ndim==3 else np.repeat(a[y:y+w,x:x+w,None],3,2))*255),(560,560),interpolation=0)
cv2.imwrite('/tmp/a.png',np.vstack([np.hstack([f(im)[...,::-1],f(Z['ex']),f(Z['inn']),f(Z['ki'])]),np.hstack([f(Z['I']),f(d['E']),f(d['N']),f((d['idx']%100)/90)])]))
