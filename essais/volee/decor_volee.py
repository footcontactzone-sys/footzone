"""Décor du coucher de soleil, peint au style encre et points, calé sur la caméra de plans_volee.py. python3 decor_volee.py fond.png"""
import cv2,numpy as np,sys
W,H=1080,1920; CAM=np.array([1.,-19.,2.3]); TO=np.array([.75,0.,5.75]); LENS=31.5; F=LENS/24*H
z=CAM-TO; z/=np.linalg.norm(z); x_=np.cross([0,0,1.],z); x_/=np.linalg.norm(x_); y_=np.cross(z,x_)
def pr(x,y,zz=0.): d=np.array([x,y,zz],float)-CAM; q=-(d@z); return (W/2+d@x_/q*F,H/2-d@y_/q*F)
hexc=lambda h:np.float32([int(h[i:i+2],16)/255 for i in(1,3,5)])
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
Y,X=np.mgrid[0:H,0:W].astype(np.float32); rng=np.random.default_rng(5)
def bruit(sx,sy,g,o=4):
    r=np.random.default_rng(g); a=np.zeros((H,W),np.float32)
    for k in range(o): n=r.normal(0,1,(max(3,int(H/sy*2**k)),max(3,int(W/sx*2**k)))).astype(np.float32); a+=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)*.55**k
    return a/a.std()
HZ=pr(0,1e6,0)[1]; SX,SY=840.,HZ-215
def points(im,m,pas,col,force=.5,a=.5):
    """points de BD : plus gros là où m est fort"""
    c,s=np.cos(a),np.sin(a); u,v=(X*c+Y*s)/pas,(-X*s+Y*c)/pas; u=u+.5*(np.floor(v)%2); d=np.hypot(u%1-.5,v%1-.5); r=.46*np.sqrt(np.clip(m,0,1)); k=np.clip((r-d)*pas/1.1+.5,0,1)*(r>.07)*force; return im*(1-k[...,None])+hexc(col)*k[...,None]
def fond():
    t=np.clip(Y/HZ,0,1); S=[(0.,'#4a2c78'),(.28,'#8a3b86'),(.52,'#e0566f'),(.74,'#ff8450'),(.90,'#ffb35a'),(1.,'#ffd684')]; im=np.stack([np.interp(t,[a for a,_ in S],[hexc(c)[k] for _,c in S]) for k in range(3)],-1).astype(np.float32)
    d=np.hypot(X-SX,(Y-SY)); im=im+(hexc('#ffe9a8')-im)*(np.exp(-(d/260)**1.3)*.75)[...,None]
    # nuages en coups de pinceau, bord net côté soleil
    b=bruit(620,90,3)+.35*bruit(160,30,4,3)+.9*np.sin(Y/150+bruit(900,300,8,2)*1.2)
    for lo,co,cl,f in((.95,'#7b347f','#ff9a6a',.62),(1.75,'#5a2a73','#ffc27a',.70)):
        m=ss(lo,lo+.16,b)*ss(HZ-60,HZ-420,Y)*ss(0,140,Y+140); e=ss(lo,lo+.10,b)*ss(lo+.34,lo+.16,b)*ss(HZ-60,HZ-420,Y); bas=ss(.35,1.,t)[...,None]; c=hexc(co)*(1-bas)+hexc('#d9486a')*bas; im=im*(1-.0*m[...,None])+(c-im)*(m*f)[...,None]; im=im+(hexc(cl)-im)*(e*.55)[...,None]
    im=points(im,ss(.55,0.,t)*.55+.0*b,15,'#2f1a5c',.34); im=points(im,ss(1.2,2.6,b)*.5*ss(HZ-60,HZ-420,Y),11,'#3a1d63',.42,.9)
    k=ss(1.5,-1.5,d-78); im=im*(1-k[...,None])+hexc('#fff3c9')*k[...,None]; an=ss(3.2,1.2,np.abs(d-96)); im=im+(hexc('#ffe7a0')-im)*(an*.5)[...,None]
    # immeubles du quartier en ombres, fenêtres allumées, deux profondeurs
    for dist,col,g,h0,h1,f in((260,'#b04a6c',1,26,62,.10),(150,'#6b2c63',2,22,46,.30)):
        r=np.random.default_rng(g); xx=-95.
        while xx<100:
            w=r.uniform(14,26)*dist/150; h=r.uniform(h0,h1); 
            if dist==150 and abs(pr(xx+w/2,dist)[0]-SX)<150: h=r.uniform(7,11)
            if dist==260 and abs(pr(xx+w/2,dist)[0]-SX)<110: h=r.uniform(8,14)
            a,bb=pr(xx,dist,h),pr(xx+w,dist,-2); p0,p1=(int(a[0]),int(a[1])),(int(bb[0]),int(HZ+40)); cv2.rectangle(im,p0,p1,hexc(col).tolist(),-1); cv2.line(im,p0,(p1[0],p0[1]),(hexc('#ffb067')*.95).tolist(),3)
            if r.random()<.6: q=int(p0[0]+(p1[0]-p0[0])*r.uniform(.2,.7)); cv2.rectangle(im,(q,p0[1]-int(r.uniform(10,24))),(q+int(r.uniform(14,30)),p0[1]),hexc(col).tolist(),-1); cv2.line(im,(q+6,p0[1]-50),(q+6,p0[1]),hexc(col).tolist(),2)
            px=(p1[0]-p0[0])/w; 
            for j in range(int(h/3.3)):
                for i in range(int(w/3)):
                    u=r.random()
                    if u<f: x0=int(p0[0]+(i*3+.9)*px); y0=int(p0[1]+(j*3.3+1.1)*px); cv2.rectangle(im,(x0,y0),(x0+int(1.25*px),y0+int(1.5*px)),hexc('#ffcf7a' if u<f*.7 else '#ff9a5c').tolist(),-1)
            xx+=w*r.uniform(1.,1.12)
    # brume chaude à l'horizon
    im=im+(hexc('#ff9c5e')-im)*(np.exp(-((Y-HZ)/85)**2)*.42)[...,None]
    # pylône et projecteurs
    for px_,py_ in((-22,62),(30,66)):
        a,bb=pr(px_,py_,0),pr(px_,py_,27); cv2.line(im,tuple(int(v) for v in a),tuple(int(v) for v in bb),hexc('#2c1642').tolist(),6,cv2.LINE_AA); c=(int(bb[0]),int(bb[1])); cv2.rectangle(im,(c[0]-34,c[1]-26),(c[0]+34,c[1]+6),hexc('#2c1642').tolist(),-1); [cv2.circle(im,(c[0]-22+j*22,c[1]-10),8,hexc('#ffe3a6').tolist(),-1,cv2.LINE_AA) for j in range(3)]
    # sol du city : herbe chauffée par le soleil, tonte, lignes, traînée de lumière
    yy=(Y-HZ); so=yy>0; dy=2.3*F/np.maximum(yy,.5); gx=CAM[0]+(X-W/2)/F*dy; gy=-19+dy; u=ss(4,90,dy); ba=(np.floor(gy/6)%2)[...,None]; g=hexc('#1f5a48')*(.94+.12*ba); g=g*(1-u[...,None]*.55)+hexc('#b3593f')*u[...,None]*.55; n=bruit(40,9,12,3); g=g*(1+.05*n)[...,None]
    tr=np.exp(-((X-SX-(Y-HZ)*-.10)/(70+yy*.42))**2)*ss(620,0,yy)*.62; g=g+(hexc('#ffb45e')-g)*tr[...,None]; im=np.where(so[...,None],g,im).astype(np.float32)
    im=np.where(so[...,None],points(im,(ss(HZ+120,H,Y)*.62),17,'#0c2a33',.42),im).astype(np.float32)
    def ligne(a,b,l=.16,col='#ffe9d0',al=.85):
        a,b=np.array(a,float),np.array(b,float); n_=np.array([-(b-a)[1],(b-a)[0]]); n_=n_/np.linalg.norm(n_)*l; P=[pr(*(a+n_)),pr(*(b+n_)),pr(*(b-n_)),pr(*(a-n_))]; m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32(np.array(P)*16)],1.,cv2.LINE_AA,4); return m*al,hexc(col)
    for a,b in(((-60,12),(60,12)),((-9,-12),(-9,12)),): m,c=ligne(a,b); im=im+(c-im)*m[...,None]
    C=[pr(14+9*np.cos(t_),12+9*np.sin(t_)) for t_ in np.linspace(0,-np.pi,60)]; cv2.polylines(im,[np.int32(np.array(C)*16)],False,hexc('#ffe0c0').tolist(),5,cv2.LINE_AA,4)
    # public en ombres derrière la main courante : nos persos, liseré de soleil
    Z=np.load('/home/claude/footzone/essais/volee/silhouettes.npz'); N=sorted(Z.files); r=np.random.default_rng(9)
    for dist,col,lis,n_,x0,x1 in((38,'#4a2156','#ff9d5c',13,-11.5,15.5),(33,'#2a1240','#ffc071',10,-10.,13.5)):
        vis=['mehdi0','karim0','sofiane0','enzo1','moussa0','ibrahim0','rayan0','mehdi1','sofiane0','moussa0','karim1'] if dist==33 else ['rayan0','moussa0','mehdi0','ibrahim0','sofiane0','enzo0','karim0']
        for j in range(n_):
            m=Z[vis[j%len(vis)]].astype(np.float32); ys,xs=np.where(m>0); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[:,::-1] if r.random()<.5 else m; cx=x0+(x1-x0)*(j+.5)/n_+r.uniform(-.35,.35); ht=r.uniform(.94,1.05); b=pr(cx,dist,0); k=(F/(dist+19))*10.2*ht/620.; m2=cv2.resize(m,None,fx=k*1.0,fy=k*1.0,interpolation=cv2.INTER_AREA); h_,w_=m2.shape; X0,Y0=int(b[0]-w_/2),int(b[1]-h_); a=np.zeros((H,W),np.float32); xa,xb=max(0,X0),min(W,X0+w_)
            if xb<=xa: continue
            a[Y0:Y0+h_,xa:xb]=m2[:,xa-X0:xb-X0]; a=np.clip(a,0,1); sg=1 if SX>b[0] else -1; M=np.float32([[1,0,-3.2*sg],[0,1,2.4]]); rim=np.clip(a-cv2.warpAffine(a,M,(W,H)),0,1); g_=ss(b[1],b[1]-h_,Y); c=hexc(col)*(1-.10*g_[...,None])+hexc('#a03c5c')*.10*g_[...,None]; im=im*(1-a[...,None])+c*a[...,None]; im=im+(hexc(lis)-im)*(rim*.9)[...,None]
        if dist==38: pass
    # main courante et filet du city, devant le public
    yb=30.; 
    for zz,l in((3.6,7),(.25,5)): cv2.line(im,tuple(int(v) for v in pr(-40,yb,zz)),tuple(int(v) for v in pr(40,yb,zz)),hexc('#1d0d33').tolist(),l,cv2.LINE_AA)
    cv2.line(im,tuple(int(v) for v in pr(-40,yb,3.72)),tuple(int(v) for v in pr(40,yb,3.72)),hexc('#ffb76e').tolist(),2,cv2.LINE_AA)
    P=np.array([pr(-40,yb,3.5),pr(40,yb,3.5),pr(40,yb,.3),pr(-40,yb,.3)]); m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32(P)],1.); pan=hexc('#2b1444'); im=im+(pan-im)*(m*.86)[...,None]; im=np.where(m[...,None]>0,points(im,np.full((H,W),.22,np.float32),10,'#e0566f',.35),im).astype(np.float32)
    for i in range(-12,13): a,b=pr(i*3.2,yb,0),pr(i*3.2,yb,3.7); cv2.line(im,tuple(int(v) for v in a),tuple(int(v) for v in b),hexc('#1d0d33').tolist(),5,cv2.LINE_AA)
    return np.clip(im,0,1)
if __name__=='__main__': cv2.imwrite(sys.argv[1],np.uint8(fond()[...,::-1]*255+.5))
