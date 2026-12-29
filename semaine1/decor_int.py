# appartement du soir : porte d'entrée (à gauche), salon avec canapé et fenêtre (à droite), assiette froide. Relu par atelier.py
from outils import extrude
lin=B.lin; mt=lambda n,c,**k:B.mat('i_'+n,c,**k); rg=np.random.default_rng(4); FA=lambda n:ImageFont.truetype(D3_S+'/polices/Anton-Regular.ttf',int(n))
def arr(nom,c,s_,r,col,idx,h=.12): q=B.grid(tuple(A(*c)-A(*s_)-.4),tuple(A(*c)+A(*s_)+.4),h); v,f=B.mesh(B.box(q[0],c,s_,r),q[1],h); return B.obj(nom,v,f,mt(nom,col,rough=.9),idx)
def tour(nom,P,m,idx,n=40):
    P=np.array(P,float); t=np.linspace(0,2*np.pi,n+1)[:-1]; V=[(r*np.cos(a),r*np.sin(a),z) for r,z in P for a in t]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]; return B.obj(nom,V,F,m,idx)
# --- murs et sol
W_=np.zeros((700,1600,3),np.float32)+(232,170,128); W_[:, ::80]=(226,162,120); W_[:, 1::80]=(226,162,120)
W_[450:462]=(250,240,224); W_[462:]=(120,72,74); 
for x in range(0,1600,100): cv2.rectangle(W_,(x+14,492),(x+86,650),(138,88,88),4,cv2.LINE_AA)
W_[676:]=(250,240,224)
quad('mur',[(-40,9,0),(40,9,0),(40,9,30),(-40,9,30)],texmat('i_mur',np.uint8(W_),rough=.9),141)
SO=np.zeros((512,512,3),np.uint8)+np.uint8((176,112,70))
for i in range(8): SO[i*64:i*64+3]=(140,84,50); SO[i*64:i*64+64,(i*197)%512:(i*197)%512+3]=(140,84,50)
quad('sol',[(-40,-40,0),(40,-40,0),(40,9,0),(-40,9,0)],texmat('i_sol',np.tile(SO,(4,4,1)),rough=.6),142)
# --- porte d'entrée
PX=-12.; bois=mt('porte','#2f6f73',rough=.5); cad=mt('cadre','#f6ecdc',rough=.6)
boxo('porte',(PX,8.85,6.2),(5.6,.35,12.4),bois,143)
for z,h in((9.4,4.2),(3.6,4.6)):
    for x in(-1.25,1.25): boxo('pann',(PX+x,8.62,z),(1.9,.14,h),mt('pann','#3b8388',rough=.5),144)
for c,q in(((PX-3.05,8.8,6.2),(.6,.6,12.4)),((PX+3.05,8.8,6.2),(.6,.6,12.4)),((PX,8.76,12.75),(6.7,.68,.7))): boxo('cadre',c,q,cad,145)
tube([([(PX+2.2,8.55,6.1),(PX+2.2,8.2,6.1),(PX+1.5,8.15,6.1)],.13)],1,mt('poign','#e7c56a',rough=.25,spec=.9),'poign',146,2)
im=Image.new('RGB',(900,460),(92,58,44)); d=ImageDraw.Draw(im); d.rectangle((24,24,876,436),outline=(232,196,120),width=12); d.text((450,232),'BIENVENUE',font=FA(170),fill=(232,196,120),anchor='mm'); quad('paill',[(PX-2.7,3.4,.05),(PX+2.7,3.4,.05),(PX+2.7,6.6,.05),(PX-2.7,6.6,.05)],texmat('i_paill',np.array(im),rough=.95),147)
# --- portemanteau et horloge
boxo('patere',(PX+7.2,8.75,10.6),(4.2,.3,.7),mt('patere','#7a4a2c',rough=.6),148)
for i,c in enumerate(('#e7c56a','#e7c56a','#e7c56a')): tube([([(PX+5.8+1.4*i,8.55,10.5),(PX+5.8+1.4*i,8.1,10.4),(PX+5.8+1.4*i,8.05,10.75)],.09)],1,mt('croch',c,rough=.3,spec=.8),'croch',149,2)
q=B.grid((PX+4.7,7.2,5.0),(PX+7.0,9.0,10.9),.10); p_=q[0]; dv=B.su(B.cone(p_,(PX+5.8,8.2,10.2),(PX+5.8,8.15,5.6),.42,.86),B.cone(p_,(PX+5.8,8.2,9.8),(PX+5.1,8.1,6.6),.30,.26),.2); dv=np.maximum(dv,5.5-p_[...,2]); v,f=B.mesh(dv,q[1],.10); B.obj('veste',v,f,mt('veste','#35507a',rough=.9),150)
HX,HZ=PX+7.2,14.6; t=np.linspace(0,2*np.pi,49)[:-1]
for r,y,c,i in((1.25,8.80,'#3a2a2a',151),(1.10,8.70,'#fbf6ea',152)): B.obj('horl',[(r*np.cos(a)+HX,y,HZ+r*np.sin(a)) for a in t],[tuple(range(48))[::-1]],mt('ho%d'%i,c,rough=.6),i)
aig=lambda h,l,w:([(HX,8.62,HZ),(HX+l*math.sin(h),8.62,HZ+l*math.cos(h))],w); tube([aig(2*math.pi*22.1/12,.62,.075),aig(2*math.pi*6/60,.92,.055)],1,mt('aig','#1f1a1a'),'aig',153,1)
# --- fenêtre sur le city, canapé, lampe, tapis
CX=9.; vu=cv2.imread(D3_S+'/decors/images/city_vide.jpg')[...,::-1]; h_=vu.shape[0]; X0,X1,Z0,Z1=CX-3.6,CX+3.6,8.6,16.6; c_=vu[int(h_*.05):int(h_*.60)]; ww=int(c_.shape[0]*(X1-X0)/(Z1-Z0)); x_=(c_.shape[1]-min(ww,c_.shape[1]))//2; c_=c_[:,x_:x_+ww].copy(); quad('vue',[(X0,8.9,Z0),(X1,8.9,Z0),(X1,8.9,Z1),(X0,8.9,Z1)],texmat('i_vue',np.zeros_like(c_),em=c_,strength=.9),154)
for c,q in(((X0-.2,8.7,(Z0+Z1)/2),(.45,.5,Z1-Z0)),((X1+.2,8.7,(Z0+Z1)/2),(.45,.5,Z1-Z0)),(((X0+X1)/2,8.66,Z1+.25),(X1-X0+.9,.58,.5)),(((X0+X1)/2,8.55,Z0-.25),(X1-X0+1.4,.9,.45)),(((X0+X1)/2,8.75,(Z0+Z1)/2),(.2,.35,Z1-Z0))): boxo('cadre2',c,q,cad,155)
CAN=[arr('cdos',(CX,6.6,4.2),(5.6,.65,2.5),.55,'#2f5d8a',156,.14),arr('cass',(CX,4.2,1.75),(5.0,2.4,.85),.45,'#3a6fa3',157,.14),arr('cbg',(CX-5.6,4.0,2.5),(.65,2.6,1.75),.5,'#2f5d8a',158,.14),arr('cbd',(CX+5.6,4.0,2.5),(.65,2.6,1.75),.5,'#2f5d8a',158,.14)]
POUF=arr('pouf',(CX,-1.3,1.0),(2.1,1.2,.62),.4,'#c9553f',172,.12)
COU=arr('cous',(0,0,0),(1.1,.38,.95),.34,'#f0b43c',159,.09); COU.matrix_world=Matrix.Translation((CX-3.9,4.9,3.55))@Matrix.Rotation(-.35,4,'X')@Matrix.Rotation(.12,4,'Y')
tour('tapis',[(0,.03),(6.2,.03),(6.2,.10),(0,.10)],mt('tapis','#c9553f',rough=.95),160,64).matrix_world=Matrix.Translation((CX,-1.5,0))@Matrix.Scale(.7,4,(0,1,0))
tube([([(CX+8.2,6.6,0),(CX+8.2,6.6,11.2)],.12)],1,mt('pl','#3a2a2a',rough=.4),'pl',161,1); tour('abat',[(1.0,2.0),(1.6,0),(1.52,0),(.94,1.96)],B.mat('i_abat','#ffd89a',emit=2.2),162).matrix_world=Matrix.Translation((CX+8.2,6.6,10.6))
# --- la table et l'assiette de pâtes gelée (loin du reste : x = 34)
TX=34.; ZT=4.4; MP_=lambda *a:Matrix.Translation(a); TAB=boxo('table',(TX,-2,ZT-.2),(14,9,.4),mt('tab','#8a4f33',rough=.45),163); quad('fondt',[(TX-14,7,-2),(TX+14,7,-2),(TX+14,7,20),(TX-14,7,20)],mt('fondt','#3b4f78',rough=.9),164)
tour('ass',[(0,.10),(1.55,.10),(1.95,.20),(2.35,.42),(2.42,.38),(1.9,.06),(0,0)],mt('ass','#f4f7fb',rough=.2,spec=.7),165,64).matrix_world=MP_(TX,-2.4,ZT)
L=[]
for i in range(150):          # spaghettis
    a0=rg.uniform(0,6.28); r0=rg.uniform(.15,1.35); n=22; t=np.linspace(0,rg.uniform(2.,4.4),n); r=r0+.18*np.sin(t*rg.uniform(1,3)+i); zz=.24+.72*np.exp(-(r/1.05)**2)*rg.uniform(.55,1.05)+.05*np.sin(t*3+i); L.append((np.c_[r*np.cos(a0+t),r*np.sin(a0+t),zz],.050))
tube(L,1,mt('pates','#f2cf73',rough=.45,spec=.4),'pates',166,2).matrix_world=MP_(TX,-2.4,ZT)
q=B.grid((-1.2,-1.2,.4),(1.2,1.2,1.75),.045); p_=q[0]; an=np.arctan2(p_[...,1],p_[...,0]); dv=np.sqrt((p_[...,0]/1.0)**2+(p_[...,1]/1.0)**2+((p_[...,2]-.72)/.42)**2)-(.80+.09*np.sin(an*5+.5)+.05*np.sin(an*9)); v,f=B.mesh(dv*.5,q[1],.045); B.obj('sauce',v,f,mt('sauce','#c8322a',rough=.3,spec=.6),167).matrix_world=MP_(TX,-2.4,ZT)
for x,y,z,r in((-.42,-.32,1.13,.30),(.36,-.42,1.10,.31),(.05,.32,1.18,.29)):
    q=B.grid((-.45,)*3,(.45,)*3,.035); g_=q[0]; dv=np.linalg.norm(g_,axis=-1)-r-.018*np.sin(g_[...,0]*22)*np.sin(g_[...,1]*19)*np.sin(g_[...,2]*21); v,f=B.mesh(dv,q[1],.035); B.obj('boul',v,f,mt('boul','#7b3f25',rough=.6),168).matrix_world=MP_(TX+x,-2.4+y,ZT+z)
gl=mt('glace','#d8f1ff',rough=.12,spec=.9)
for i in range(30):          # glaçons et cristaux
    a=rg.uniform(0,6.28); r=rg.uniform(.2,2.2); k=rg.uniform(.10,.26); z=.34+.75*math.exp(-(r/1.05)**2)+.10
    if i<9: o=boxo('glacon',(0,0,0),(k*2.1,k*2.1,k*1.9),gl,169); o.matrix_world=MP_(TX+r*math.cos(a),-2.4+r*math.sin(a),ZT+z+.06)@Matrix.Rotation(rg.uniform(0,3),4,'Z')@Matrix.Rotation(rg.uniform(-.5,.5),4,'X')
    else: o=tour('crist',[(0,0),(k*.35,.05),(k*.30,k*1.6),(0,k*2.6)],gl,170,6); o.matrix_world=MP_(TX+r*math.cos(a),-2.4+r*math.sin(a),ZT+z-.08)@Matrix.Rotation(rg.uniform(0,3),4,'Z')@Matrix.Rotation(rg.uniform(-.6,.6),4,'X')
fm=mt('fourch','#cfd6e3',rough=.2,spec=.9); tube([([(TX+3.05,-4.2,ZT+.10),(TX+3.05,-1.9,ZT+.12)],.085)]+[([(TX+3.05+x,-1.9,ZT+.12),(TX+3.05+x,-1.0,ZT+.10)],.045) for x in(-.18,0,.18)]+[([(TX+2.85,-1.9,ZT+.12),(TX+3.25,-1.9,ZT+.12)],.07)],1,fm,'fourch',171,2)
# --- maillots sur cintre (motifs inventés, aucun logo), étoile « 0 € »
FT=FA
def dessin(c1,c2,motif,num,cn,liser):
    n=1300; u=n/2.6; im=Image.new('RGB',(n,n),c1); d=ImageDraw.Draw(im); X=lambda x:(x+1.3)*u; Z=lambda z:(.35-z)*u
    if motif=='rayures': [d.rectangle((X(x)-.075*u,0,X(x)+.075*u,n),fill=c2) for x in np.arange(-1.2,1.3,.30)]
    else: d.polygon([(X(-1.3),Z(.9)),(X(-.2),Z(.9)),(X(1.6),Z(-2.4)),(X(.42),Z(-2.4))],fill=c2)
    for a in(-1,1): d.polygon([(X(a*1.02),Z(-.95)),(X(a*1.30),Z(-.70)),(X(a*1.36),Z(-.80)),(X(a*1.06),Z(-1.06))],fill=liser)
    d.text((X(0),Z(-.58)),'TON NOM',font=FT(int(.20*u)),fill=cn,anchor='mm',stroke_width=6 if cn=='#111827' else 5,stroke_fill='#ffffff' if cn=='#111827' else '#111827'); d.text((X(0),Z(-1.18)),num,font=FT(int(.86*u)),fill=cn,anchor='mm',stroke_width=9,stroke_fill='#ffffff' if cn=='#111827' else '#111827'); return np.array(im)
def maillot(nom,img,cou):
    p,lo,h=B.grid((-1.35,-.36,-2.30),(1.35,.36,.20),.022); x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.abs(x); w=.70+.05*B.ss1(-1.2,-2.2,z)
    q=np.stack([ax,y,z],-1); d=B.box(p*np.float32([1,1,1])/np.stack([w/.70,1+0*w,1+0*w],-1),(0,0,-1.18),(.70,.155,.98),.14); d=B.su(d,B.cone(q,(.10,0,-.16),(.74,0,-.38),.150,.165),.10); u_=(q-np.float32([.70,0,-.40]))@np.float32([.691,0,-.723]); d=B.su(d,np.maximum(B.cone(q,(.70,0,-.40),(1.14,0,-.86),.200,.225),u_-.60),.08); d=np.maximum(d,-z-2.12)
    d=d+.016*np.sin(z*5.2+x*3.1+1.3*np.sin(x*2.4))*B.ss1(-.7,-1.2,z)+.012*np.sin(x*9+z*4)*B.ss1(-1.0,-1.9,z); d=np.maximum(d,-B.ell(p,(0,-.05,.02),(.27,.40,.185))); v,f=B.mesh(d,lo,h); m=texmat('i_m_'+nom,img,rough=.75); o=B.obj('maillot',v,f,m,146); uv=o.data.uv_layers.new(name='u'); L=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',L); uv.data.foreach_set('uv',np.c_[(v[L,0]+1.3)/2.6,(v[L,2]+2.25)/2.6].astype(np.float32).ravel())
    t=np.linspace(0,2*np.pi,40); col=tube([(np.c_[.262*np.cos(t),-.05+.17*np.sin(t),-.045-.085*np.abs(np.sin(t))-.055*(np.sin(t)<0)*np.abs(np.sin(t))],.034)],1,mt('col'+nom,cou,rough=.7),'col',147,2)
    ci=tube([([(-.62,0,-.20),(0,0,.12),(.62,0,-.20)],.045),([(0,0,.12),(0,0,.36),(.05,0,.47),(.14,0,.50),(.21,0,.43),(.20,0,.33)],.030)],1,mt('cintre','#1f2937',rough=.35,spec=.7),'cintre',148,2); return [o,col,ci]
MAI=maillot('C',dessin('#0f766e','#f59e0b','bande','9','#ffffff','#f59e0b'),'#f59e0b')
def pend(L,x,y,z,k=1.,bal=0.,rz=0.):
    M_=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(bal,4,'Y')@Matrix.Scale(k,4)@Matrix.Translation((-.12,0,-.50))
    for o in L: o.matrix_world=M_
pend(MAI,PX+13.4,6.9,14.2,2.9)
im=Image.new('RGB',(700,700),'#fde047'); d=ImageDraw.Draw(im); d.text((350,290),'0 €',font=FT(412),fill='#dc2626',anchor='mm'); d.text((350,565),'À GAGNER',font=FT(120),fill='#dc2626',anchor='mm')
ETO=extrude('etoile',[((1.18 if i%2 else .98)*math.cos(i*math.pi/18),(1.18 if i%2 else .98)*math.sin(i*math.pi/18)) for i in range(36)],0,.14,mt('eto','#fde047',emit=.25),173); ETF=quad('etoilef',[(-.67,-.012,-.67),(.67,-.012,-.67),(.67,-.012,.67),(-.67,-.012,.67)],texmat('i_eto',np.array(im),em=np.uint8(np.array(im)*.45),strength=.6,rough=.6),173)
for o in(ETO,ETF): o.matrix_world=Matrix.Translation((PX+15.05,5.4,8.0))@Matrix.Rotation(-.12,4,'Y')@Matrix.Scale(1.35,4)
# --- boîte de crampons neufs, étiquette encore accrochée (x = -34)
BX=-34.; quad('fondb',[(BX-14,9,-2),(BX+14,9,-2),(BX+14,9,20),(BX-14,9,20)],mt('fondb','#8a5fb8',rough=.9),174); env.light('fondbl',(BX,2,13),(BX,9,10),900,(1,.85,.95),6).visible_camera=False; ca=mt('carton','#c8925a',rough=.85); ci_=mt('carton2','#b07c48',rough=.9)
for c,q in(((0,0,.05),(4.6,3.2,.1)),((0,-1.58,.75),(4.6,.08,1.5)),((0,1.58,.75),(4.6,.08,1.5)),((-2.28,0,.75),(.08,3.2,1.5)),((2.28,0,.75),(.08,3.2,1.5))): boxo('boite',(BX+c[0],c[1],c[2]),q,ca,175)
cv_=boxo('couv',(0,0,0),(4.8,.10,3.4),ci_,176); cv_.matrix_world=Matrix.Translation((BX,2.35,1.75))@Matrix.Rotation(-.22,4,'X')
im=Image.new('RGB',(900,420),(176,124,72)); d=ImageDraw.Draw(im); d.text((450,205),'CRAMPONS',font=FT(170),fill=(70,40,20),anchor='mm'); d.text((450,335),'POINTURE 43 · NEUFS',font=FT(64),fill=(70,40,20),anchor='mm'); q_=quad('cvt',[(-1.7,-.07,-.8),(1.7,-.07,-.8),(1.7,-.07,.8),(-1.7,-.07,.8)],texmat('i_cvt',np.array(im),rough=.9),176); q_.matrix_world=cv_.matrix_world@Matrix.Translation((0,0,.55))
u_=np.linspace(-2.2,2.2,60); v_=np.linspace(-1.5,1.5,42); V=[(x,y,.62+.16*math.sin(x*3.1+y*2)+.12*math.sin(y*5.3-x*1.7)+.05*rg.normal()) for y in v_ for x in u_]; F=[(j*60+i,j*60+i+1,(j+1)*60+i+1,(j+1)*60+i) for j in range(41) for i in range(59)]; pa=B.obj('papier',V,F,mt('papier','#fbfaf6',rough=.95),177); pa.matrix_world=Matrix.Translation((BX,0,0))
def crampons():
    """copie des crampons de Yanis (perso validé), posés dans la boîte"""
    p=P_('yanis'); L=[]
    for sd,(x,y,z,rz,rx) in((-1,(-.85,.10,1.72,.20,.0)),(1,(.95,.05,1.72,-.18,.0))):
        for o,v0 in p.foot[sd]:
            q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q); q.data.vertices.foreach_set('co',np.float32(v0).ravel()); q.data.update(); q.hide_render=False; q.parent=None; q.matrix_world=Matrix.Translation((BX+x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(1.45,4); q.pass_index={'shoe':178,'sole':179,'trait':179,'lacets':180,'cramp':179}.get(o.name.split('.')[0][len(p.n):],179); L.append(q)
    return L
BOOTS=crampons()
im=Image.new('RGB',(620,900),(253,224,71)); d=ImageDraw.Draw(im); d.ellipse((280,40,340,100),fill=(90,60,20)); d.text((310,300),'NEUFS',font=FT(190),fill=(20,20,30),anchor='mm'); d.text((310,520),'JAMAIS',font=FT(150),fill=(220,38,38),anchor='mm'); d.text((310,700),'PORTÉS',font=FT(150),fill=(220,38,38),anchor='mm')
TG=[boxo('etiq',(0,0,0),(1.16,.05,1.68),mt('etiq','#fde047',rough=.7),181),quad('etiqf',[(-.56,-.035,-.82),(.56,-.035,-.82),(.56,-.035,.82),(-.56,-.035,.82)],texmat('i_etiq',np.array(im),em=np.uint8(np.array(im)*.35),strength=.5,rough=.7),181)]
for o in TG: o.matrix_world=Matrix.Translation((BX+.55,-1.80,.78))@Matrix.Rotation(-.16,4,'Y')@Matrix.Rotation(.10,4,'X')@Matrix.Scale(.84,4)
tube([([(BX+.45,-1.84,1.40),(BX+.52,-1.70,1.75),(BX+.72,-1.25,2.10),(BX+.92,-.80,2.05)],.022)],1,mt('ficelle','#f8fafc',rough=.8),'ficelle',182,2)
# --- feux d'artifice dans la fenêtre (soir du 31)
fe=np.zeros((900,810,3),np.float32); g_=np.random.default_rng(8); vue_=cv2.resize(c_,(810,900)).astype(np.float32); vue_[:470]=vue_[:470]*.45
for x,y,r,co in((230,190,150,(255,214,92)),(560,130,120,(255,92,140)),(600,330,105,(96,220,255)),(330,390,80,(150,255,150))):
    for a in np.linspace(0,2*np.pi,27)[:-1]:
        r_=r*g_.uniform(.82,1.08); cv2.line(fe,(int(x+.25*r_*math.cos(a)),int(y+.25*r_*math.sin(a))),(int(x+r_*math.cos(a)),int(y+r_*math.sin(a)+.10*r_)),co,5,cv2.LINE_AA); cv2.circle(fe,(int(x+r_*math.cos(a)),int(y+r_*math.sin(a)+.10*r_)),8,(255,255,255),-1,cv2.LINE_AA)
fv=np.uint8(np.clip(vue_+fe+.7*cv2.GaussianBlur(fe,(0,0),14),0,255)); FEUX=quad('vue2',[(X0,8.86,Z0),(X1,8.86,Z0),(X1,8.86,Z1),(X0,8.86,Z1)],texmat('i_vue2',np.zeros_like(fv),em=fv,strength=1.),154)
# --- CUISINE derrière l'assiette (demande de Kilyan, 29/12) : meubles bas, four, plan de travail, carrelage, meubles hauts, cocotte, bouilloire, bouteilles, frigo
for o in list(bpy.data.objects):
    if o.name.split('.')[0]=='fondt': bpy.data.objects.remove(o)
cm=lambda n,c,**k:mt('cu_'+n,c,**k); Cq=lambda n,x0,x1,y0,y1,z0,z1,m,i:boxo('cui_'+n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,i)
CA=np.zeros((720,1200,3),np.uint8)+np.uint8((246,238,224))
for i in range(0,1200,60): CA[:,i:i+4]=(206,190,170)
for j in range(0,720,60): CA[j:j+4]=(206,190,170)
for i,j in((3,4),(9,2),(14,6),(6,8),(17,4),(11,9),(2,10)): cv2.rectangle(CA,(i*60+4,j*60+4),(i*60+59,j*60+59),(120,176,170),-1)
quad('cui_mur',[(TX-9,8.4,4.),(TX+9,8.4,4.),(TX+9,8.4,14.8),(TX-9,8.4,14.8)],texmat('i_cui_mur',CA,rough=.35),120); quad('cui_sol',[(TX-14,-14,-.02),(TX+14,-14,-.02),(TX+14,8.4,-.02),(TX-14,8.4,-.02)],cm('sol','#b98a62',rough=.7),121)
bas,poi,pla,inox=cm('bas','#2f7a78',rough=.45),cm('poi','#e7c56a',rough=.25,spec=.9),cm('pla','#e9c793',rough=.4),cm('inox','#c3cad6',rough=.22,spec=.9)
Cq('bas',TX-9,TX+3.4,5.5,8.4,0,4.6,bas,122); Cq('plan',TX-9,TX+3.5,5.2,8.4,4.6,4.95,pla,123)
for x in(-6.6,.0,1.75): Cq('porte',TX+x,TX+x+1.6,5.40,5.5,.4,3.2,cm('bas2','#398b88',rough=.45),124); Cq('tiroir',TX+x,TX+x+1.6,5.40,5.5,3.45,4.4,cm('bas2','#398b88',rough=.45),124); Cq('poi',TX+x+.45,TX+x+1.15,5.25,5.36,3.85,3.98,poi,125)
Cq('four',TX-3.9,TX-.3,5.35,5.5,.3,4.45,cm('four','#1c2029',rough=.25,spec=.8),126); Cq('vitre',TX-3.5,TX-.7,5.28,5.36,1.0,3.1,cm('vitre','#ff9b45',emit=1.0),127); Cq('barre',TX-3.6,TX-.6,5.1,5.25,3.45,3.60,inox,128)
for i in range(4): Cq('bout',TX-3.4+.75*i,TX-3.15+.75*i,5.2,5.36,3.95,4.2,inox,128)
Cq('plaque',TX-3.8,TX-.4,5.6,8.0,4.95,5.02,cm('plaque','#14171e',rough=.2,spec=.8),126)
co=cm('cocotte','#d8412f',rough=.28,spec=.7)
tour('cui_coc',[(0,0),(1.02,0),(1.10,.15),(1.10,1.05),(1.0,1.10),(0,1.10)],co,129,40).matrix_world=MP_(TX-2.2,6.8,5.02); tour('cui_couv',[(1.12,0),(1.05,.12),(.6,.34),(.18,.42),(.18,.55),(.26,.60),(.24,.70),(0,.74)],co,130,40).matrix_world=MP_(TX-2.2,6.8,6.12)
for s_ in(-1,1): Cq('anse',TX-2.2+s_*1.12-.16,TX-2.2+s_*1.12+.16,6.55,7.05,5.75,5.90,co,130)
bl=cm('bouil','#f2ead8',rough=.25,spec=.7); tour('cui_boui',[(0,0),(.62,0),(.66,.1),(.56,1.25),(.36,1.45),(0,1.5)],bl,131,36).matrix_world=MP_(TX+.55,7.0,4.95); tube([([(TX+1.1,7.,5.2),(TX+1.45,7.,5.5),(TX+1.4,7.,6.1),(TX+1.0,7.,6.2)],.09)],1,cm('anse','#2a2d36',rough=.4),'cui_anse',132,2)
for x,h,c,i in((1.95,1.7,'#3c7a3a',133),(2.45,1.45,'#d9a13a',134),(2.9,1.25,'#7b2f3a',135)): tour('cui_bout%d'%i,[(0,0),(.22,0),(.24,.1),(.24,h*.62),(.09,h*.80),(.09,h),(0,h)],cm('b%d'%i,c,rough=.2,spec=.7),i,24).matrix_world=MP_(TX+x,7.3,4.95)
fr=cm('frigo','#e9edf2',rough=.3,spec=.6); Cq('fri',TX+3.6,TX+7.6,4.9,8.4,0,11.6,fr,136); Cq('frj',TX+3.62,TX+7.6,4.86,4.92,7.35,7.45,cm('frj','#9aa3b0',rough=.5),137); Cq('frp',TX+3.85,TX+4.0,4.6,4.86,4.6,7.0,inox,128); Cq('frp',TX+3.85,TX+4.0,4.6,4.86,7.8,9.4,inox,128)
for x,z,c,w,h in((4.6,6.2,'#ffd24a',.55,.7),(5.3,5.4,'#ff7a59',.6,.45),(4.5,8.6,'#7fd1ff',.6,.6)): Cq('note',TX+x,TX+x+w,4.82,4.86,z,z+h,cm('n'+c[1:],c,rough=.9),138)
Cq('haut',TX-9,TX+3.4,6.7,8.4,8.7,12.5,cm('haut','#f3e7d2',rough=.5),139)
for x in(-6.6,-3.9,-2.15,-.4,1.6): Cq('hp',TX+x,TX+x+1.6,6.62,6.7,8.95,12.2,cm('haut2','#fbf3e4',rough=.5),140); Cq('hpoi',TX+x+.72,TX+x+.88,6.5,6.62,9.2,9.5,poi,125)
Cq('led',TX-6,TX+3.2,6.9,7.1,8.60,8.68,cm('led','#ffe2b0',emit=3.),119)
env.light('cuil',(TX-1,3.2,12.5),(TX-.5,8,5.),620,(1,.84,.62),5).visible_camera=False; env.light('cuil2',(TX,7.0,8.5),(TX,7.4,5.),130,(1,.86,.64),3).visible_camera=False
# --- la boîte de crampons, posable dans le salon
BOI=[]
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.type in('MESH','CURVE') and o.name.split('.')[0]!='fondb':
        c_=[o.matrix_world@Vector(v) for v in o.bound_box]; x_=[v.x for v in c_]
        if max(x_)<BX+9 and min(x_)>BX-9 and o not in s.R.tout() if hasattr(s,'R') and hasattr(s.R,'tout') else max(x_)<BX+9 and min(x_)>BX-9: BOI.append((o,o.matrix_world.copy()))
