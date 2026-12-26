# salle de classe : tableau vert couvert de calculs, murs, horloge, table d'écolier, feuille coloriée, feutres, téléphone. Relu par atelier.py
from outils import extrude
mt=lambda n,c,**k:B.mat('s_'+n,c,**k); FA=lambda n:ImageFont.truetype(ANT,int(n)); FH=lambda n:ImageFont.truetype(ICI0+'/hand.ttf',int(n)); FM=lambda n:ImageFont.truetype(ICI0+'/marker.ttf',int(n))
# --- murs et sol
W_=np.zeros((700,1400,3),np.float32)+(246,214,150); W_[430:]=(74,150,158); W_[424:436]=(250,240,220); W_[668:]=(44,92,104)
quad('mur',[(-34,9,0),(34,9,0),(34,9,30),(-34,9,30)],texmat('smur',np.uint8(W_),rough=.9),141); SO=np.zeros((512,512,3),np.uint8)+np.uint8((196,132,84)); SO[::64]=(150,92,56); SO[:,::128]=(150,92,56); quad('sol',[(-60,-60,0),(60,-60,0),(60,9,0),(-60,9,0)],mt('sol','#b9774a',rough=.7),142)
# --- tableau : 20 x 9,4 unités, 120 points par unité
UX,UZ=20.,9.6; TX0,TZ0=-9.,4.9; Q_=120; CR=(242,240,228); JC=(255,221,104); RC_=(255,120,120); BC_=(140,214,255); VC=(150,240,170)
def craie(d,P,c,w): d.line([tuple(p) for p in P],fill=c,width=int(w),joint='curve'); [d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=c) for p in(P[0],P[-1])]
def tableau_img(vide):
    n,m=int(UX*Q_),int(UZ*Q_); rg=np.random.default_rng(5); g=cv2.GaussianBlur(rg.normal(0,1,(m//8,n//8)).astype(np.float32),(0,0),9); g=cv2.resize(g/np.abs(g).max(),(n,m)); b=np.float32((30,86,66))+g[...,None]*13; im=Image.fromarray(np.uint8(np.clip(b,0,255)))
    if vide: return np.array(im)
    d=ImageDraw.Draw(im); X=lambda x:(x-TX0)*Q_; Z=lambda z:(TZ0+UZ-z)*Q_
    T=lambda x,z,t,c,f,a='lm':d.text((X(x),Z(z)),t,font=f,fill=c,anchor=a)
    # 1. le sondage
    T(-.75,13.35,'SONDAGE',JC,FM(104)); craie(d,[(X(-.75),Z(12.86)),(X(1.6),Z(12.93)),(X(3.15),Z(12.85))],JC,7)
    for i,(t,v,c) in enumerate((('chaud ?',2,VC),('peut-être',3,BC_),('« vu »',9,RC_))):
        z=12.28-.66*i; T(-.75,z,t,CR,FH(74)); d.rectangle((X(1.45),Z(z+.20),X(1.45+v*.25),Z(z-.20)),fill=c); T(1.62+v*.25,z,str(v),CR,FH(72))
    # 2. le tableau
    x0,z1,cw,ch=-.75,9.95,.98,.60; T(x0,10.32,'TABLEAU',JC,FM(80)); 
    for i in range(5): craie(d,[(X(x0),Z(z1-.12-i*ch)),(X(x0+5*cw),Z(z1-.12-i*ch))],CR,5)
    for i in range(6): craie(d,[(X(x0+i*cw),Z(z1-.12)),(X(x0+i*cw),Z(z1-.12-4*ch))],CR,5)
    for j,q in enumerate(('','sam','dim','lun','mar')): T(x0+(j+.5)*cw,z1-.12-.5*ch,q,JC,FH(62),'mm')
    for i,(nm,L_) in enumerate((('Karim','?x?x'),('Enzo','x?xx'),('Rayan','xx??'))):
        T(x0+.5*cw,z1-.12-(i+1.5)*ch,nm,CR,FH(50),'mm')
        for j,q in enumerate(L_): T(x0+(j+1.5)*cw,z1-.12-(i+1.5)*ch,q,RC_ if q=='x' else BC_,FM(56),'mm')
    # 3. trois graphiques
    z0=5.35; H_=1.55
    for i,x in enumerate((-.70,1.02,2.80)): 
        if i!=1: craie(d,[(X(x),Z(z0+H_)),(X(x),Z(z0)),(X(x+1.36),Z(z0))],CR,7)
    for i,(h_,c) in enumerate(((.35,VC),(.8,BC_),(1.25,JC),(.55,RC_))): d.rectangle((X(-.60+i*.31),Z(z0+h_),X(-.60+i*.31+.23),Z(z0+.03)),fill=c)
    c_=(X(1.72),Z(z0+.74)); r=.70*Q_; d.pieslice((c_[0]-r,c_[1]-r,c_[0]+r,c_[1]+r),-90,55,fill=BC_); d.pieslice((c_[0]-r,c_[1]-r,c_[0]+r,c_[1]+r),55,205,fill=RC_); d.pieslice((c_[0]-r,c_[1]-r,c_[0]+r,c_[1]+r),205,270,fill=JC)
    u=np.linspace(0,1,30); craie(d,[(X(2.88+1.2*q),Z(z0+1.42-1.28*q**.7+.10*math.sin(q*14))) for q in u],RC_,12)
    for x,t in((-.05,'réponses'),(1.72,'excuses'),(3.45,'motivation')): T(x,7.12,t,CR,FH(56),'mm')
    # 4. la conclusion
    # à gauche : formules
    for x,z,t,k in((-8.3,13.3,'Σ joueurs = ?',88),(-8.3,12.3,'x² + 3 absents',82),(-8.3,11.3,'P(match) = 2/14',86),(-8.3,10.2,'si pluie : -5',80),(-8.3,9.2,'∫ retard dt',84),(-8.3,8.1,'n = 10 - 9',84)): T(x,z,t,CR,FH(k))
    for x,z,t,k in((5.2,13.2,'hypothèse 1 :',86),(5.2,12.2,'Karim arrive',86),(5.2,11.0,'hypothèse 2 :',86),(5.2,10.0,'faut pas rêver',86)): T(x,z,t,CR,FH(k))
    # poussière de craie : le trait n'est pas parfaitement plein
    a=np.float32(im); k=np.clip(1-.20*np.clip(rg.normal(.2,.9,(m,n)),0,2),.55,1).astype(np.float32); f=np.abs(a-b).sum(2)>40; a[f]=b[f]*(1-k[f][:,None])+a[f]*k[f][:,None]; return np.uint8(np.clip(a,0,255))
TB=[]
for i in(0,1): q=tableau_img(i); cv2.imwrite('/tmp/rv/tableau%d.jpg'%i,q[...,::-1]); TB.append(quad('tableau%d'%i,[(TX0,8.72-.004*i,TZ0),(TX0+UX,8.72-.004*i,TZ0),(TX0+UX,8.72-.004*i,TZ0+UZ),(TX0,8.72-.004*i,TZ0+UZ)],texmat('stab%d'%i,q,em=np.uint8(q*.55),strength=.5,rough=.95),143))
bo=mt('bois','#c98b4a',rough=.55); cx_,cz_=TX0+UX/2,TZ0+UZ/2
for c,q in(((cx_,8.75,TZ0+UZ+.18),(UX+.8,.35,.38)),((cx_,8.62,TZ0-.18),(UX+.8,.62,.38)),((TX0-.18,8.75,cz_),(.38,.35,UZ+.2)),((TX0+UX+.18,8.75,cz_),(.38,.35,UZ+.2))): boxo('cadre',c,q,bo,144)
for i,(x,c) in enumerate(((-1.6,'#f8fafc'),(-1.2,'#fde047'),(3.2,'#f8fafc'),(3.7,'#f472b6'))): boxo('craie',(x,8.40,TZ0+.09),(.34,.13,.13),mt('cr%d'%i,c,rough=.9),145)
boxo('eponge',(1.2,8.42,TZ0+.16),(.9,.36,.26),mt('ep','#4c6fbf',rough=.95),146)
# --- horloge
t=np.linspace(0,2*np.pi,49)[:-1]; HO=[]
for r,y,c,i in((1.02,8.70,'#1f2937',147),(.90,8.62,'#f8fafc',148)): B.obj('horl',[(r*np.cos(a)+3.5,y,16.6+r*np.sin(a)) for a in t],[tuple(range(48))[::-1]],mt('ho%d'%i,c,rough=.6),i)
tube([([(3.5,8.55,16.6),(3.5,8.55,17.15)],.055),([(3.5,8.55,16.6),(3.92,8.55,16.42)],.055)],1,mt('aig','#111827'),'aig',149,1)
# --- table d'écolier
ZT=4.35; TA=[boxo('table',(0,-3.6,ZT-.13),(8.6,4.0,.26),mt('table','#e2a866',rough=.5),150),boxo('chant',(0,-3.6,ZT-.33),(8.3,3.7,.16),mt('chant','#7a4a25',rough=.6),151)]+[boxo('pied',(x,y,ZT/2-.2),(.24,.24,ZT-.4),mt('pied','#475569',rough=.4,spec=.7),152) for x in(-3.9,3.9) for y in(-5.3,-1.9)]
SAC=bpy.data.objects.new('paquet_table',[o for n,o in KV.hand[-1] if 'paquet' in o.name][0].data); bpy.context.scene.collection.objects.link(SAC); SAC.pass_index=157          # le paquet posé sur la table
m_=SAC.data.copy(); v=np.empty(len(m_.vertices)*3,np.float32); m_.vertices.foreach_get('co',v); v=v.reshape(-1,3); zt=v[:,2].max(); d=np.sqrt((.75*(v[:,0]-.0))**2+(v[:,2]-zt+.02)**2); k=np.clip((d-.26)/.46,0,1); k=k*k*(3-2*k); v[:,1]=-.03+(v[:,1]+.03)*(.10+.90*k); v[:,2]-=zt; v[:,1]+=.03; m_.vertices.foreach_set('co',v.ravel()); m_.update()
SAP=bpy.data.objects.new('paquet_pince',m_); bpy.context.scene.collection.objects.link(SAP); SAP.pass_index=157          # le même, pincé en haut : tenu entre le pouce et les doigts (origine au milieu du bord du haut)
# --- la feuille : un terrain colorié au feutre
def feuille(k):
    """k : part coloriée"""
    n,m=1500,1040; im=Image.new('RGB',(n,m),'#fffdf5'); d=ImageDraw.Draw(im); rg=np.random.default_rng(9); G=Image.new('RGB',(n,m),'#fffdf5'); e=ImageDraw.Draw(G); x0,y0,x1,y1=90,170,1410,970
    P=[]; 
    for j in range(46):                                                             # va-et-vient de feutre, bande par bande
        x=x0-30+j*31; P+=[(x+rg.uniform(-9,9),y0-22+rg.uniform(-26,30)),(x+22+rg.uniform(-9,9),y1+18+rg.uniform(-30,26))]
    P=P[:max(2,int(len(P)*k))]; e.line(P,fill='#35b558',width=34,joint='curve'); e.line([(a+12,b) for a,b in P],fill='#2aa24c',width=9,joint='curve'); im=G; d=ImageDraw.Draw(im); L='#1f2937'; w=9
    d.rectangle((x0,y0,x1,y1),outline=L,width=w); d.line((750,y0,750,y1),fill=L,width=w); d.ellipse((750-135,570-135,750+135,570+135),outline=L,width=w); d.ellipse((738,558,762,582),fill=L); d.rectangle((x0,400,x0+200,740),outline=L,width=w); d.rectangle((x1-200,400,x1,740),outline=L,width=w)
    d.ellipse((40,24,150,134),fill='#facc15',outline='#d97706',width=6); [d.line((95+72*math.cos(a),79+72*math.sin(a),95+98*math.cos(a),79+98*math.sin(a)),fill='#d97706',width=8) for a in np.linspace(0,2*np.pi,11)[:-1]]
    d.text((800,84),'MON CITY',font=FM(120),fill='#e11d48',anchor='mm')
    for x,y,c in((430,440,'#ef4444'),(980,700,'#3b82f6'),(1090,380,'#3b82f6'),(560,800,'#ef4444')):                     # bonshommes bâtons
        d.ellipse((x-24,y-72,x+24,y-24),fill='#fcd9b6',outline=L,width=6); d.line((x,y-24,x,y+44),fill=c,width=16); d.line((x-36,y+2,x+36,y-14),fill=c,width=10); d.line((x,y+42,x-26,y+92),fill=L,width=9); d.line((x,y+42,x+30,y+88),fill=L,width=9)
    d.ellipse((800,610,838,648),fill='#ffffff',outline=L,width=7); return np.array(im)
FE=quad('feuille',[(-1.50,-1.04,0),(1.50,-1.04,0),(1.50,1.04,0),(-1.50,1.04,0)],texmat('feuille',feuille(.80),em=np.uint8(feuille(.80)*.30),strength=.5,rough=.95),153); cv2.imwrite('/tmp/rv/feuille.jpg',feuille(.8)[...,::-1])
FT_=[]
for i,(x,y,a,c) in enumerate(((2.75,-3.3,.5,'#ef4444'),(3.15,-3.9,.9,'#3b82f6'),(2.65,-4.5,-.3,'#facc15'),(3.35,-4.8,.2,'#a855f7'))):
    o=tube([([(-.42,0,0),(.12,0,0)],.085),([(.12,0,0),(.46,0,0)],.098)],1,mt('fe%d'%i,c,rough=.35,spec=.5),'feutre',154+i%2,2); o.matrix_world=Matrix.Translation((x,y,ZT+.10))@Matrix.Rotation(a,4,'Z'); FT_.append(o)
STY=[]                                                                                # deux vrais feutres (corps blanc, bouchon de couleur avec agrafe) pour le plan de dessus
for i,c in enumerate(('#ef4444','#2563eb')):
    L=[]; add=lambda P,r,m,ix: L.append(tube([(P,r)],1,m,'stylo%d'%i,ix,2)); mb=mt('stb%d'%i,'#f4f1ea',rough=.45,spec=.4); mc=mt('stc%d'%i,c,rough=.35,spec=.5)
    add([(-.40,0,0),(.08,0,0)],.030,mb,154); add([(.06,0,0),(.34,0,0)],.034,mc,155); add([(-.42,0,0),(-.37,0,0)],.032,mc,155); add([(.10,0,.036),(.30,0,.036)],.009,mc,155); STY.append(L)
# --- chips : une dans la main, des miettes sur la table
def chip(nom,k=1.):
    r_=np.linspace(0,1,9); th=np.linspace(0,2*np.pi,37)[:-1]; V=[]; 
    for y in(0,1): V+=[(.30*k*r*np.cos(a)*(1+.05*np.sin(5*a+1)),(.105*(r*np.cos(a))**2-.075*(r*np.sin(a))**2)*k+.022*y,.23*k*r*np.sin(a)*(1+.05*np.cos(4*a))) for r in r_ for a in th]
    n=36; F=[]
    for y in(0,1):
        o_=y*9*n
        for i in range(8): F+=[((o_+i*n+j,o_+(i+1)*n+j,o_+(i+1)*n+(j+1)%n,o_+i*n+(j+1)%n) if y==0 else (o_+i*n+(j+1)%n,o_+(i+1)*n+(j+1)%n,o_+(i+1)*n+j,o_+i*n+j)) for j in range(n)]
    F+=[(8*n+j,17*n+j,17*n+(j+1)%n,8*n+(j+1)%n) for j in range(n)]; return B.obj(nom,V,F,mt('chip','#fbbf24',rough=.55,spec=.3),156)
CH=chip('chip'); MI=[]
rg=np.random.default_rng(3)
for i in range(9): o=chip('miette',rg.uniform(.16,.34)); x,y=rg.uniform(-3.0,-1.9),rg.uniform(-5.3,-4.7); o.matrix_world=Matrix.Translation((x,y,ZT+.05))@Matrix.Rotation(rg.uniform(0,6),4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); MI.append(o)
# --- téléphone posé sur la table (BOIS : le plateau vu de près, avec les veines du bois)
from telephone import Telephone
TEL=Telephone(B,ICI0+'/cap/chat1.png',idx=96)
def bois():
    g=np.random.default_rng(5); h,w=1500,1000; im=np.zeros((h,w,3),np.float32)+np.float32((226,168,102)); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=xx+16*np.sin(yy/310+.6)+7*np.sin(yy/120); a=cv2.GaussianBlur(np.float32(g.normal(0,1,(1,1100))),(0,0),5)[0]; a/=a.std(); n=a[np.clip(u.astype(int)+40,0,1099)]; im+=n[...,None]*np.float32((9,9,8))
    im-=(n>1.35)[...,None]*np.float32((20,22,20)); return np.uint8(np.clip(cv2.GaussianBlur(im,(0,0),1.4),0,255))
BOIS=quad('bois',[(-1.0,-5.45,ZT+.003),(1.0,-5.45,ZT+.003),(1.0,-2.45,ZT+.003),(-1.0,-2.45,ZT+.003)],texmat('bois',bois(),em=np.uint8(bois()*.2),strength=.4,rough=.6),150)
