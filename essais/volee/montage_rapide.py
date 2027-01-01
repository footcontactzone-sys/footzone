import cv2,numpy as np,subprocess
W,H=1080,1920; L=lambda i:cv2.imread('/tmp/k/f%03d.png'%int(np.clip(round(i),1,121))).astype(np.float32)/255
K=np.array([(20,760,1210),(26,795,1235),(31,740,760),(36,690,410),(41,654,160),(47,608,11),(51,580,-10),(56,545,75),(61,520,245),(63,503,332),(66,491,493),(71,520,280),(76,560,80),(81,600,-40),(90,680,-120),(96,725,-60),(101,755,78),(106,795,275),(108,812,373),(111,835,535),(113,855,654),(115.6,880,850),(118,895,965),(121,932,920)],float)
pos=lambda t:np.array([np.interp(t,K[:,0],K[:,1]),np.interp(t,K[:,0],K[:,2])])
S=list(np.arange(20,27,1.5))+list(np.arange(27,66,3.))+list(np.arange(66,98,4.))+list(np.arange(98,117,1.6))+[118,121]
Y,X=np.mgrid[0:H,0:W].astype(np.float32); C=[np.float32(c)/255 for c in((60,140,255),(150,70,255),(255,90,200))]   # BGR : orange, rose, violet
def trainee(im,t,n,coul):
    P=np.array([pos(u) for u in np.linspace(t-n,t,40) if u>=20])
    if len(P)<8 or np.ptp(P,0).max()<60: return im
    for c,k in zip(coul[::-1],(1.,.68,.34)):
        m=np.zeros((H,W),np.uint8); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-6; nn=np.c_[-d[:,1],d[:,0]]; w=98*k*np.linspace(0,1,len(P))[:,None]**.8
        for a in range(len(P)-1): cv2.fillConvexPoly(m,np.int32(np.array([P[a]+nn[a]*w[a],P[a+1]+nn[a+1]*w[a+1],P[a+1]-nn[a+1]*w[a+1],P[a]-nn[a]*w[a]])),255,cv2.LINE_AA)
        a=m/255.; b=pos(t); a=a*(np.hypot(X-b[0],Y-b[1])>101)
        z=np.mod(X*.7+Y*.7,26)/26; z2=np.mod(X*.7-Y*.7,26)/26; r=np.hypot(z-.5,z2-.5); a=cv2.GaussianBlur(np.float32(a),(0,0),1)*(.90 if k<1 else .85*(r<.40)+.0)
        im=im*(1-a[...,None])+c*a[...,None]
    return im
O=[]
for j,t in enumerate(S):
    im=trainee(L(t),t,S[j]-S[j-3] if j>3 else 4,C)
    if 98<t<118: k=(t-98)/20; s=1+.05*k; M=np.float32([[s,0,(1-s)*700],[0,s,(1-s)*950]]); im=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REFLECT)     # la caméra serre un peu
    O.append(im)
F=L(121); b=np.array([932,920.]); R=106; g=F@np.float32([.11,.59,.3])
# flash d'encre : 4 images, noir et blanc, éclats qui partent du ballon
rng=np.random.default_rng(3); an=np.arctan2(Y-b[1],X-b[0]); ds=np.hypot(X-b[0],Y-b[1])
def eclats(n,r0,seed):
    q=np.random.default_rng(seed); th=np.sort(q.uniform(-np.pi,np.pi,n)); w=q.uniform(.012,.05,n); r=q.uniform(.8,1.5,n)*r0; m=np.zeros((H,W),bool)
    for a,ww,rr in zip(th,w,r): dd=np.abs(np.angle(np.exp(1j*(an-a)))); m|=(dd<ww*np.clip((ds-rr)/500,0,1.2))
    return m
ba=ds<R; enc=(g>.42)
for n,(inv,se) in enumerate(((0,1),(1,2),(0,5),(1,7))):
    v=enc^bool(inv); e=eclats(46,170+40*n,se); v=np.where(e,bool(inv)^bool(0),v); im=np.repeat(np.float32(v)[...,None],3,2); im=np.where(im>.5,np.float32([.93,.97,1.]),np.float32([.12,.03,.05])); im=np.where(ba[...,None],F,im); dx,dy=[(14,-10),(-16,8),(10,12),(-6,-6)][n]; O.append(cv2.warpAffine(np.float32(im),np.float32([[1.03,0,dx-16],[0,1.03,dy-28]]),(W,H),borderMode=cv2.BORDER_REFLECT))
# le ballon part vers la caméra
bl=F[int(b[1])-R:int(b[1])+R,int(b[0])-R:int(b[0])+R]; bl=cv2.resize(bl,(1200,1200),interpolation=cv2.INTER_CUBIC); yy,xx=np.mgrid[0:1200,0:1200]; al=np.clip((590-np.hypot(xx-600,yy-600))/6,0,1).astype(np.float32); al=np.where(np.hypot(xx-600,yy-600)>556,al,al)
N=9
for n in range(N):
    u=(n+1)/N; s=np.exp(np.log(1.35)+(np.log(11.5)-np.log(1.35))*u**1.15); c=b+(np.array([540,930])-b)*min(1,u*1.15); im=F.copy(); rr=R*s
    im=im*(1-.25*u); e=(np.abs(np.mod(an*26/np.pi+rng.uniform(),1)-.5)<.10)&(ds>rr*.9); im=np.where(e[...,None],C[0]*.6+np.float32([.4,.4,.4]),im)
    for cc,k in((C[2],1.22),(C[1],1.14),(C[0],1.07)):
        d=np.hypot(X-(c[0]+b[0]*(k-1)*.25-60*(k-1)),Y-c[1]-(b[1]-c[1])*(k-1)); im=np.where((d<rr*k)[...,None],cc,im)
    im=np.where((np.hypot(X-c[0],Y-c[1])<rr*1.02)[...,None],np.float32([.12,.03,.05]),im)
    f=rr/590; M=cv2.getRotationMatrix2D((600,600),-38*u,f); M[:,2]+=c-600; bw=cv2.warpAffine(bl,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); aw=cv2.warpAffine(al,M,(W,H)); im=im*(1-aw[...,None])+bw*aw[...,None]; O.append(im)
import os,shutil; shutil.rmtree('/tmp/k/o',1); os.makedirs('/tmp/k/o')
for i,im in enumerate(O): cv2.imwrite('/tmp/k/o/%03d.png'%i,np.uint8(np.clip(im,0,1)*255+.5))
ti=len(S); tt=next(i for i,t in enumerate(S) if t>=66); print('images',len(O),'duree',len(O)/24,'impact',ti/24,'tete',tt/24)
R_=[cv2.resize(cv2.imread('/tmp/k/o/%03d.png'%i),(200,356)) for i in range(len(O))]
while len(R_)%10: R_.append(R_[0]*0)
cv2.imwrite('/tmp/k/o.jpg',np.vstack([np.hstack(R_[i:i+10]) for i in range(0,len(R_),10)]))
