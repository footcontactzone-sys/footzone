import sys,pickle,glob,os; ARG=sys.argv[:]; from post import *; import post
D=ARG[1]; VR='/tmp/vr/'; Z=1.32; CX,CY=175.,330.; H_=np.load(VR+'H6.npy')
def filmee(k):
    im=cv2.imread(VR+'pl6/%03d.jpg'%(int(np.clip(round(k),0,len(H_)-1))+1)); e=im.shape[1]/1080; x,y,w_,h_=CX*e,CY*e,1080/Z*e,1920/Z*e; im=im[int(y):int(y+h_),int(x):int(x+w_)]; im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255
    g=lum(im)[...,None]; im=g+(im-g)*1.22; return cl((im-.5)*1.06+.49)             # un peu plus de couleur : la pelouse grise s'accorde aux persos
def net(p): p={a:v.astype(np.float32) for a,v in p.items()}; p['Object Index']=cv2.medianBlur(np.round(p['Object Index']),3); return p
CACHE={}
def persos(n):
    if n not in CACHE:
        CACHE.clear(); P,c,om,i=pickle.load(open('%s/%03d.pkl'%(D,n),'rb')); s=grade(net(P),c,n); A_=cv2.resize(cl(P['Combined'][...,3].astype(np.float32)),(W,H),interpolation=cv2.INTER_CUBIC); k=(c['hero']>.3).astype(np.uint8); k=cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.); CACHE[n]=(s,k,om,i)
    return CACHE[n]
def image(n,k):
    """n : dessin ; k : image filmée. Le dessin suit la pelouse entre deux dessins"""
    s,a,om,i=persos(n); B=filmee(k); q=lambda z:np.array([[Z,0,-CX*Z],[0,Z,-CY*Z],[0,0,1.]])@z@np.linalg.inv(np.array([[Z,0,-CX*Z],[0,Z,-CY*Z],[0,0,1.]])); f=lambda u:H_[int(np.clip(u,0,len(H_)-1))]
    M=q(np.linalg.inv(f(k))@f(i['k'])); wp=lambda x:cv2.warpPerspective(x,M,(W,H),flags=cv2.INTER_LINEAR)
    s,a,om=wp(s.astype(np.float32)),wp(a)[...,None],wp(om); ombre=1-cl(om[...,:1]*.50+om[...,1:]*.30); B=B*(ombre*np.float32([1,1,1])+(1-ombre)*np.float32([.02,.05,.06])); return B*(1-a)+s*a
if __name__=='__main__':
    for n in [int(x) for x in ARG[2].split(',')]: P=pickle.load(open('%s/%03d.pkl'%(D,n),'rb'))[3]; cv2.imwrite('%s/i%03d.jpg'%(D,n),(image(n,P['k'])[...,::-1]*255+.5).clip(0,255).astype(np.uint8),[1,93]); print(n)
