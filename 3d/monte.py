from pp import *
def fond(): 
    y=(YY/H)[...,None]; return hexc('#5a35b8')*(1-y)+hexc('#8a3fa8')*y
def T(s,t,x,y,z,col='#ffffff',**k): return text(s,t,x,y,z,col,k.pop('off',4),stroke=k.pop('stroke',5),**k)
q=sys.argv[1]
if 'A' in q: cv2.imwrite('pl/1.jpg',img('A'),[1,95])
if 'B' in q:
    s=fond(); hb=800
    for r_,(n,nom) in enumerate((('mehdi','MEHDI'),('rayan','RAYAN'))):
        y0=110+r_*930; 
        for k in range(4):
            im=np.float32(img('B%s%d'%(n,k)))[...,::-1]/255; import pp; p=load('pl/B%s%d.exr'%(n,k)); a=np.maximum(up(cl(p['Combined'][...,3])),sst(.2,.6,pp.C['ink'])); im=im[:,200:880]; a=a[:,200:880]; w=int(680*hb/1920); im=cv2.resize(im,(w,hb),interpolation=cv2.INTER_AREA); a=cl(cv2.resize(a,(w,hb),interpolation=cv2.INTER_AREA))[...,None]; x=(272,535,722,922)[k]-w//2; w2=min(w,W-x); s[y0:y0+hb,x:x+w2]=s[y0:y0+hb,x:x+w2]*(1-a[:,:w2])+im[:,:w2]*a[:,:w2]
        # règle : 1 graduation = 1 tête
        cam=pickle.load(open('pl/B%s0.pkl'%n,'rb')); sc=cam['lens']/24*hb/60; zy=lambda z:y0+hb/2-(z-5.1)*sc; tet=1.36
        for i in range(9):
            z=10.2-tet*i
            if z<-.01 and i<8: continue
            z=max(z,0) if i<8 else 0; y=int(zy(z)); s[y-1:y+1,120:1060]=s[y-1:y+1,120:1060]*.55+np.float32([1,.85,.3])*.45
            if i<8: s=T(s,('%d'%(i+1)) if i<7 else '½',92,(zy(10.2-tet*i)+zy(max(10.2-tet*(i+1),0)))/2,34,'#ffd84d',off=0,stroke=3)
        s=T(s,nom,600,y0+8,52)
    cv2.imwrite('pl/2.jpg',np.uint8(cl(s)*255)[...,::-1],[1,95])
if 'C' in q:
    s=fond()
    for i,e in enumerate(('effort','provocation','surprise')):
        for j,n in enumerate(('mehdi','rayan')): im=np.float32(img('C%s_%s'%(n,e)))[...,::-1]/255; s[i*640:i*640+640,j*540:j*540+540]=im[640:1280,270:810]
    s[:,537:543]=hexc('#0a0626'); s[637:643]=s[1277:1283]=hexc('#0a0626')
    for i,e in enumerate(('EFFORT','PROVOCATION','SURPRISE')): s=T(s,e,540,i*640+585,64,'#ffd84d')
    cv2.imwrite('pl/3.jpg',np.uint8(cl(s)*255)[...,::-1],[1,95])
