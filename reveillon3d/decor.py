# salon du réveillon : mur, fenêtre sur le city, sapin, guirlande, table dressée, gratin qui monte
RG=np.random.default_rng(4); mt=lambda n,c,**k:B.mat('d_'+n,c,**k)
def tour(nom,P,m,idx,n=36,C=None):
    """objet tourné : profil (rayon, hauteur)"""
    P=np.array(P,float); t=np.linspace(0,2*np.pi,n+1)[:-1]; V=[(r*np.cos(a),r*np.sin(a),z) for r,z in P for a in t]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]; return B.obj(nom,V,F,m,idx,C)
def pose_(o,x,y,z,k=1.,rz=0.,rx=0.): o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(k,4); return o
# --- murs et sol
W_=np.zeros((700,1400,3),np.float32)+(30,74,92)
for x in range(0,1400,56): W_[:,x:x+28]=(26,66,84)
for y in range(20,470,62):
    for x in range(14,1400,56): cv2.circle(W_,(x+(28 if (y//62)%2 else 0),y),4,(214,168,92),-1,cv2.LINE_AA)
W_[470:482]=(240,214,178); W_[482:]=(20,46,64); 
for x in range(0,1400,100): cv2.rectangle(W_,(x+14,512),(x+86,672),(30,62,82),4,cv2.LINE_AA)
quad('mur',[(-34,9,0),(34,9,0),(34,9,30),(-34,9,30)],texmat('mur',np.uint8(W_),rough=.9),141); quad('sol',[(-60,-60,0),(60,-60,0),(60,9,0),(-60,9,0)],mt('sol','#4a2620',rough=.7),142)
# --- fenêtre : le city vide sous les projecteurs (image validée)
im=cv2.imread(D3+'/decors/images/vide.jpg')[...,::-1]; h_,w_=im.shape[:2]; c_=im[int(h_*.18):int(h_*.80)]; X0,X1,Z0,Z1=4.3,10.9,6.4,14.6; c_=c_[:,int(w_*.0):]; r_=(X1-X0)/(Z1-Z0); hh=c_.shape[0]; ww=min(c_.shape[1],int(hh*r_)); x_=(c_.shape[1]-ww)//2; VU=c_[:,x_:x_+ww].copy()
quad('vue',[(X0,8.9,Z0),(X1,8.9,Z0),(X1,8.9,Z1),(X0,8.9,Z1)],texmat('vue',np.zeros_like(VU),em=VU,strength=.95),143)
fb=mt('cadre','#f3e7d3',rough=.6)
for c,q in(((X0-.2,8.7,(Z0+Z1)/2),(.45,.5,Z1-Z0+.8)),((X1+.2,8.7,(Z0+Z1)/2),(.45,.5,Z1-Z0+.8)),(((X0+X1)/2,8.7,Z1+.2),(X1-X0+.8,.5,.45)),(((X0+X1)/2,8.55,Z0-.25),(X1-X0+1.4,.9,.45)),(((X0+X1)/2,8.75,(Z0+Z1)/2),(.2,.35,Z1-Z0)),(((X0+X1)/2,8.75,Z0+(Z1-Z0)*.62),(X1-X0,.35,.2))): boxo('cadre',c,q,fb,144)
# --- cadres au mur : un ballon, un coeur
def tableau(x,z,l,h,c):
    w_,q_=int(l*150),int(h*150); im_=Image.new('RGB',(w_*2,q_*2),c); d=ImageDraw.Draw(im_); X_,Y_=w_,q_
    if l>2:
        r=int(w_*.62); d.ellipse((X_-r,Y_-r,X_+r,Y_+r),fill='#f4f1de',outline='#1a1430',width=14); pent=lambda cx,cy,q,a0:[(cx+q*math.sin(a0+i*2*math.pi/5),cy-q*math.cos(a0+i*2*math.pi/5)) for i in range(5)]; P0=pent(X_,Y_,r*.34,0); d.polygon(P0,fill='#1a1430')
        for i,(a,b) in enumerate(P0): k=2.05; e=(X_+(a-X_)*k,Y_+(b-Y_)*k); d.line([(a,b),e],fill='#1a1430',width=12); an=i*2*math.pi/5; q=[(X_+r*.985*math.sin(an+t),Y_-r*.985*math.cos(an+t)) for t in(-.30,-.1,.1,.30)]; d.polygon([e]+q[::1],fill='#1a1430')
    else:
        r=int(w_*.30); d.ellipse((X_-2*r+8,Y_-r-20,X_+8,Y_+r-20),fill='#e63950'); d.ellipse((X_-8,Y_-r-20,X_+2*r-8,Y_+r-20),fill='#e63950'); d.polygon([(X_-1.86*r,Y_+r*.35-20),(X_+1.86*r,Y_+r*.35-20),(X_,Y_+r*2.3-20)],fill='#e63950')
    quad('toile2',[(x-l/2,8.55,z-h/2),(x+l/2,8.55,z-h/2),(x+l/2,8.55,z+h/2),(x-l/2,8.55,z+h/2)],texmat('tb%d'%int(x*10),np.array(im_),rough=.9),147)
for x,z,l,h,c in((.9,12.6,2.6,3.1,'#d96c4a'),(3.0,11.2,1.3,1.6,'#e9c46a')): boxo('tab',(x,8.8,z),(l+.5,.3,h+.5),mt('tab%d'%int(x*10),'#c99a4b',rough=.5),145); boxo('toile',(x,8.62,z),(l,.1,h),mt('toi%d'%int(x*10),c,rough=.9),146); tableau(x,z,l,h,c)
# --- sapin en 5 étages dentelés, boules, étoile, lumières
def sapin(x,y,k=1.):
    N=64; t=np.linspace(0,2*np.pi,N+1)[:-1]
    for i in range(6):
        zb=2.2+i*1.75; R0=3.7*(1-i/7.); V=[]; 
        for r_,dz,dent in((.03,2.7,0),(.55,1.15,.03),(1.,0.,.13),(.80,.10,.10),(.2,.55,0)): V+=[((R0*r_*(1+dent*np.cos(a*11+i)))*np.cos(a),(R0*r_*(1+dent*np.cos(a*11+i)))*np.sin(a),zb+dz-.30*dent*7*(np.cos(a*11+i)*.5+.5)*.35) for a in t]
        F=[(q*N+j,q*N+(j+1)%N,(q+1)*N+(j+1)%N,(q+1)*N+j) for q in range(4) for j in range(N)]; pose_(B.obj('sapin',V,F,mt('sapin%d'%i,('#1c6b45','#227a4f')[i%2],rough=.95),148+i%2),x,y,0,k)
        for j in range(7-i//2):
            a=j*2*np.pi/(7-i//2)+i*.8+.3; 
            if np.sin(a)>.35: continue
            c=('#ffd34d','#ff4f6d','#4cc9f0','#f4f1de')[(i+j)%4]; r=.33; o=tour('boule',[(r*np.sin(q),-r*np.cos(q)) for q in np.linspace(0,np.pi,12)],mt('bo%d'%((i+j)%4),c,rough=.15,spec=.8),150+(i+j)%3,20); pose_(o,x+k*R0*.93*np.cos(a),y+k*R0*.93*np.sin(a)-.15,k*(zb+.05),k)
            o=tour('led',[(.11*np.sin(q),-.11*np.cos(q)) for q in np.linspace(0,np.pi,7)],mt('led','#ffe9a8',emit=5.),153,10); pose_(o,x+k*R0*.72*np.cos(a+.45),y+k*R0*.72*np.sin(a+.45)-.2,k*(zb+.75),k)
    P=[(q*np.sin(a),q*np.cos(a)) for i in range(10) for q,a in [((1.0 if i%2==0 else .42),i*np.pi/5)]]; V=[(a,-.14,b) for a,b in P]+[(a,.14,b) for a,b in P]; F=[tuple(range(10)),tuple(range(19,9,-1))]+[(i,i+10,(i+1)%10+10,(i+1)%10) for i in range(10)]; pose_(B.obj('etoile',V,F,mt('etoile','#ffd34d',emit=2.2),154),x,y,k*14.0,k); tube([([(x,y,0),(x,y,3.)],.5)],1,mt('tronc','#5a3a2e'),'tronc',155,1)
sapin(-4.9,6.0,.92)
# --- guirlande lumineuse
X=np.linspace(-14,14,120); Z=lambda x:16.3-1.25*np.abs(np.sin((x+14)*np.pi/7.)); tube([(np.c_[X,np.full(120,8.3),Z(X)],.06)],1,mt('fil','#2b3a2f'),'fil',156,1)
for i,x in enumerate(np.linspace(-13.6,13.6,40)): o=tour('amp',[(.19*np.sin(q),-.24*np.cos(q)) for q in np.linspace(0,np.pi,9)],mt('amp%d'%(i%4),('#ffd98a','#ff6b81','#7ce7b0','#7cc7ff')[i%4],emit=4.),157,12); pose_(o,x,8.25,float(Z(x))-.25)
# --- table : nappe rouge à bord blanc, assiettes, verres, bougies, plat, clémentines
ZT=4.35; YA,YB=-6.4,-1.7; Tt=np.zeros((512,1024,3),np.uint8); Tt[:]=(186,28,44)
for y in range(0,512,64):
    for x in range(0,1024,64): cv2.drawMarker(Tt,(x+32,y+32),(214,60,70),cv2.MARKER_TILTED_CROSS,16,4)
Tt[:26]=(250,240,226); Tt[-26:]=(250,240,226); quad('nappe',[(-13,YA,ZT),(13,YA,ZT),(13,YB,ZT),(-13,YB,ZT)],texmat('nappe',Tt,rough=.95),160)
xx=np.linspace(-13,13,160); V=[(x,YA+.10*np.sin(x*2.6)*k-.02,ZT-2.6*k-.16*np.abs(np.sin(x*1.3))*k) for k in(0,.5,1) for x in xx]; F=[(q*160+j,(q+1)*160+j,(q+1)*160+j+1,q*160+j+1) for q in(0,1) for j in range(159)]; C=np.tile(lin('#ba1c2c'),(480,1)); C[320:]=lin('#faf0e2'); B.obj('pan',V,F,B.mat('d_pan',vcol=True,rough=.95),161,C)
def assiette(x,y): return pose_(tour('ass',[(0,.05),(.75,.05),(.95,.10),(1.22,.24),(1.26,.21),(.9,0),(0,0)],mt('ass','#f7f3ea',rough=.25,spec=.6),162),x,y,ZT)
ASS=[assiette(1.55,-3.7),assiette(-3.0,-3.7)]
def verre(x,y,c): o=tour('verre',[(.30,0),(.36,.05),(.42,1.25),(.38,1.25),(.32,.12),(0,.12)],mt('verre'+c[1:],c,rough=.1,spec=.9),163); o2=tour('jus',[(0,.12),(.31,.12),(.36,.85),(0,.86)],mt('jus'+c[1:],c,rough=.2),164); return pose_(o,x,y,ZT),pose_(o2,x,y,ZT)
verre(3.35,-3.0,'#f59e0b'); verre(-5.0,-4.0,'#f59e0b')
def bougie(x,y,h=1.7): pose_(tour('boug',[(0,0),(.55,0),(.6,.12),(.28,.2),(.24,.25),(.24,h),(0,h)],mt('boug','#fff4dd',rough=.5),165),x,y,ZT); pose_(tour('flam',[(0,0),(.12,.16),(.10,.34),(0,.62)],mt('flam','#ffb347',emit=7.),166,14),x,y,ZT+h+.05); l=bpy.data.lights.new('bg','POINT'); l.energy=420; l.color=(1,.62,.28); l.shadow_soft_size=.4; o=bpy.data.objects.new('bg',l); bpy.context.scene.collection.objects.link(o); o.location=(x,y,ZT+h+.8)
bougie(-4.35,-2.4,1.5); bougie(4.55,-2.3,2.0)
pose_(tour('bol',[(0,.1),(.7,.1),(1.2,.7),(1.28,.7),(.75,0),(0,0)],mt('bol','#2f6f8f',rough=.3,spec=.6),167),-6.3,-3.4,ZT)
for i,(x,y,z) in enumerate(((-6.7,-3.5,.75),(-5.95,-3.3,.78),(-6.35,-3.9,.80),(-6.3,-3.4,1.25))): pose_(tour('clem',[(.44*np.sin(q),-.38*np.cos(q)) for q in np.linspace(0,np.pi,12)],mt('clem','#f97316',rough=.55),168,18),x,y,ZT+z)
# --- gratin : 3 hauteurs
def gratin(H,R0,g):
    n=.055; q=B.grid((-R0-.5,-R0-.5,-.1),(R0+.5,R0+.5,H+.6),n); p=q[0]; r=np.random.default_rng(g); d=None
    zc=0.; k=0
    while zc<H:                                                                              # cuillerées empilées de travers
        rr=R0*(1-.42*(zc/max(H,.1)))*r.uniform(.92,1.05); c=(r.uniform(-.16,.16),r.uniform(-.14,.14),zc+.16); e=B.ell(p,c,(rr,rr*.95,.44)); d=e if d is None else B.su(d,e,.13); zc+=.40; k+=1
    d=d+.035*np.sin(p[...,0]*9+p[...,2]*7)*np.sin(p[...,1]*8+1)+.02*np.sin(p[...,0]*21)*np.sin(p[...,2]*19); d=np.maximum(d,-(p[...,2]-.02)); v,f=B.mesh(d,q[1],n); nz=B.ss1(-.1,.5,np.sin(v[:,0]*8+v[:,2]*10)*np.sin(v[:,1]*9)*.5+.5*np.sin(v[:,2]*15.7)); C=lin('#f6d98a')*(1-nz)[:,None]+lin('#e2a640')*nz[:,None]; to=B.ss1(H-.55,H+.05,v[:,2])*(.55+.45*np.sin(v[:,0]*13)*np.sin(v[:,1]*11)); C=C*(1-to*.75)[:,None]+lin('#a4521a')*(to*.75)[:,None]; o=B.obj('gratin%d'%g,v,f,B.mat('d_grat',vcol=True,rough=.6,spec=.4),169,C); return pose_(o,1.55,-3.7,ZT+.08)
GR=[gratin(.35,.80,1),gratin(1.35,1.02,2),gratin(2.75,1.22,3)]
# --- cuillère de mamie, tenue dans la main (repère de la main, poing fermé)
def cuillere():
    P=np.array([(0,-.02,-.30),(.45,-.02,-.34),(.95,-.02,-.38),(1.25,-.02,-.56)]); o=tube([(P,.07)],1,mt('cuil','#d9dee8',rough=.2,spec=.9),'cuil',170,2); q=B.grid((-.75,-.6,-.45),(.75,.6,.6),.04); d=np.maximum(B.ell(q[0],(0,0,0),(.58,.46,.30)),q[0][...,2]-.06); v,f=B.mesh(d,q[1],.04); o2=B.obj('cuilb',v+A(1.62,-.02,-.60),f,bpy.data.materials['d_cuil'],170); e=B.su(B.ell(q[0],(0,0,.10),(.50,.40,.26)),B.ell(q[0],(.1,0,.28),(.30,.28,.18)),.1)+.02*np.sin(q[0][...,0]*17)*np.sin(q[0][...,1]*15); v,f=B.mesh(e,q[1],.04); o3=B.obj('cuilg',v+A(1.62,-.02,-.54),f,mt('cuilg','#eebf5a',rough=.6),171); return [o,o2,o3]
CU=cuillere()
# --- téléphone posé contre le verre et chrono (plan i). L'écran est collé après le style (vraie capture de l'appli)
from telephone import Telephone
TEL=Telephone(B,'carte-lyon.png')
def chrono_tex(k):
    n=900; im=Image.new('RGB',(n,n),'#fffaf0'); d=ImageDraw.Draw(im); c=n/2; f=lambda q:ImageFont.truetype(ANT,q); fin=k>=10; col='#facc15' if fin else '#22c55e'
    d.ellipse((30,30,n-30,n-30),outline='#1a1430',width=12); d.pieslice((58,58,n-58,n-58),-90,-90+36*k,fill=col) if k else None; d.ellipse((190,190,n-190,n-190),fill='#fffaf0',outline='#1a1430',width=8)
    for i in range(10): a=math.radians(i*36-90); d.line([(c+math.cos(a)*348,c+math.sin(a)*348),(c+math.cos(a)*392,c+math.sin(a)*392)],fill='#1a1430',width=12)
    d.text((c,c-34),str(k),font=f(300),fill='#1a1430',anchor='mm'); d.text((c,c+150),'SECONDES' if k>1 else 'SECONDE',font=f(66),fill='#1a1430',anchor='mm'); a=math.radians(k*36-90); d.line([(c+math.cos(a)*250,c+math.sin(a)*250),(c+math.cos(a)*400,c+math.sin(a)*400)],fill='#e11d48',width=26); return np.array(im)
rc_=.27; CHR=[]
Y_=tour('chro',[(0,-.05),(rc_*1.02,-.05),(rc_*1.16,-.02),(rc_*1.16,.05),(rc_*1.0,.075),(rc_*.96,.06)],mt('chro','#d9a92f',rough=.25,spec=.9),172,48); CHR.append(Y_)
for i in range(11):
    t=np.linspace(0,2*np.pi,49)[:-1]; o=B.obj('cadr%d'%i,[(rc_*.97*np.cos(a),rc_*.97*np.sin(a),.062) for a in t],[tuple(range(48))],texmat('cadr%d'%i,chrono_tex(i),em=np.uint8(chrono_tex(i)*.55),strength=.55,rough=.5),173); u=o.data.uv_layers.new(name='u')
    for l in o.data.loops: a=t[l.vertex_index]; u.data[l.index].uv=(.5+.5*np.cos(a),.5+.5*np.sin(a))
    for q in o.data.polygons: q.use_smooth=False
    CHR.append(o)
CHR.append(tube([([(0,rc_*1.1,0),(0,rc_*1.42,0)],.045),([(0,rc_*1.36,0),(0,rc_*1.50,0)],.085)],1,bpy.data.materials['d_chro'],'bout',172,2)); CHR.append(tube([([(rc_*.86,rc_*.86,0),(rc_*1.06,rc_*1.06,0)],.05)],1,bpy.data.materials['d_chro'],'bout2',172,2))
for o in CHR+TEL.O: o.hide_render=True
