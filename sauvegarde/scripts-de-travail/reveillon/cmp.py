import cv2,numpy as np,subprocess,sys
a,b=[cv2.VideoCapture(p) for p in sys.argv[1:3]]; D=[]
while True:
    x,i=a.read(); y,j=b.read()
    if x!=y: print('durées différentes')
    if not(x and y): break
    D.append(float(np.abs(cv2.resize(i,(270,480)).astype(int)-cv2.resize(j,(270,480))).mean()))
D=np.array(D); c=D>1.; t=np.where(np.diff(np.r_[0,c.astype(int),0]))[0]; print(len(D),'images ; zones changées (s) :',[(round(p/24,2),round(q/24,2)) for p,q in zip(t[::2],t[1::2])],'; ailleurs max',round(D[~c].max(),2))
l=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
p,q=l(sys.argv[1]),l(sys.argv[2]); n=min(len(p),len(q)); print('son, écart max',round(float(np.abs(p[:n]-q[:n]).max()),4))
