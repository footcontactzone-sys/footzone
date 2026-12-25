# studio promo du concours : rayons rouge-orange-jaune, estrade, confettis, maillots sur cintre, étiquettes, calendriers. Relu par atelier.py
from outils import extrude
mt=lambda n,c,**k:B.mat('c_'+n,c,**k); FT=lambda n:ImageFont.truetype(ANT,n)
def tour(nom,P,m,idx,n=64): P=np.array(P,float); t=np.linspace(0,2*np.pi,n+1)[:-1]; return B.obj(nom,[(r*np.cos(a),r*np.sin(a),z) for r,z in P for a in t],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)],m,idx)
# --- fond en rayons et sol
N_=1600; yy,xx=np.mgrid[0:N_,0:N_].astype(np.float32); cx,cy=N_/2,N_*.56; an=np.arctan2(yy-cy,xx-cx); rr=np.hypot(yy-cy,xx-cx)/N_; k_=(np.sin(an*14)>0).astype(np.float32); k_=cv2.GaussianBlur(k_,(0,0),1.2)[...,None]; C1,C2,C3=[np.float32(q) for q in((239,62,58),(249,115,22),(253,214,71))]; g_=np.clip(1-rr/.42,0,1)[...,None]**1.6; FD=(C1*(1-k_)+C2*k_)*(1-g_*.75)+C3*g_*.75; FD=np.uint8(np.clip(FD,0,255))
quad('fond',[(-26,11,-6),(26,11,-6),(26,11,46),(-26,11,46)],texmat('fond',FD,em=FD,strength=.62,rough=.9),141); quad('sol',[(-60,-60,0),(60,-60,0),(60,11,0),(-60,11,0)],mt('sol','#c2410c',rough=.6),141)
ES=[tour('estrade',[(0,.55),(4.0,.55),(4.12,.50),(4.12,0)],mt('estr','#e11d2e',rough=.35,spec=.5),143),tour('liser',[(4.13,.50),(4.20,.47),(4.20,.34),(4.13,.30)],mt('lis','#fde047',emit=.6),144),tour('estrade2',[(0,.27),(5.3,.27),(5.42,.22),(5.42,0)],mt('estr2','#9f1239',rough=.4,spec=.5),143)]
# --- confettis : ils tombent un peu à chaque dessin
RC=np.random.default_rng(12); CO=[]; COL=['#fde047','#22c55e','#ffffff','#38bdf8','#f472b6']; cmat=[mt('conf%d'%i,c,emit=.35) for i,c in enumerate(COL)]
for i in range(0): o=B.obj('conf',[(-.13,-.07,0),(.13,-.07,0),(.13,.07,0),(-.13,.07,0)],[(0,1,2,3)],cmat[i%5],145); CO.append((o,A(RC.uniform(-9,9),RC.uniform(-7,9),RC.uniform(0,18)),RC.uniform(0,6.28,3),RC.uniform(.5,1.1)))
def confettis(k,on=True,v=1.):
    for o,p0,a0,vz in CO: z=(p0[2]-k*.42*vz*v)%18; o.hide_render=not on; o.matrix_world=Matrix.Translation((p0[0]+.25*math.sin(k*.5+a0[0]),p0[1],z))@Matrix.Rotation(a0[0]+k*.55*vz,4,'X')@Matrix.Rotation(a0[1]+k*.4,4,'Y')
# --- maillots (motifs inventés, aucun logo)
def dessin(c1,c2,motif,num,cn,liser):
    n=1300; u=n/2.6; im=Image.new('RGB',(n,n),c1); d=ImageDraw.Draw(im); X=lambda x:(x+1.3)*u; Z=lambda z:(.35-z)*u
    if motif=='rayures': [d.rectangle((X(x)-.075*u,0,X(x)+.075*u,n),fill=c2) for x in np.arange(-1.2,1.3,.30)]
    else: d.polygon([(X(-1.3),Z(.9)),(X(-.2),Z(.9)),(X(1.6),Z(-2.4)),(X(.42),Z(-2.4))],fill=c2)
    for a in(-1,1): d.polygon([(X(a*1.02),Z(-.95)),(X(a*1.30),Z(-.70)),(X(a*1.36),Z(-.80)),(X(a*1.06),Z(-1.06))],fill=liser)
    d.text((X(0),Z(-.58)),'TON NOM',font=FT(int(.20*u)),fill=cn,anchor='mm',stroke_width=6 if cn=='#111827' else 5,stroke_fill='#ffffff' if cn=='#111827' else '#111827'); d.text((X(0),Z(-1.18)),num,font=FT(int(.86*u)),fill=cn,anchor='mm',stroke_width=9,stroke_fill='#ffffff' if cn=='#111827' else '#111827'); return np.array(im)
def maillot(nom,img,cou):
    p,lo,h=B.grid((-1.35,-.36,-2.30),(1.35,.36,.20),.022); x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.abs(x); w=.70+.05*B.ss1(-1.2,-2.2,z)
    q=np.stack([ax,y,z],-1); d=B.box(p*np.float32([1,1,1])/np.stack([w/.70,1+0*w,1+0*w],-1),(0,0,-1.18),(.70,.155,.98),.14); d=B.su(d,B.cone(q,(.10,0,-.16),(.74,0,-.38),.150,.165),.10); u_=(q-np.float32([.70,0,-.40]))@np.float32([.691,0,-.723]); d=B.su(d,np.maximum(B.cone(q,(.70,0,-.40),(1.14,0,-.86),.200,.225),u_-.60),.08); d=np.maximum(d,-z-2.12)
    d=d+.016*np.sin(z*5.2+x*3.1+1.3*np.sin(x*2.4))*B.ss1(-.7,-1.2,z)+.012*np.sin(x*9+z*4)*B.ss1(-1.0,-1.9,z); d=np.maximum(d,-B.ell(p,(0,-.05,.02),(.27,.40,.185))); v,f=B.mesh(d,lo,h); m=texmat('m_'+nom,img,rough=.75); o=B.obj('maillot',v,f,m,146); uv=o.data.uv_layers.new(name='u'); L=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',L); uv.data.foreach_set('uv',np.c_[(v[L,0]+1.3)/2.6,(v[L,2]+2.25)/2.6].astype(np.float32).ravel())
    t=np.linspace(0,2*np.pi,40); col=tube([(np.c_[.262*np.cos(t),-.05+.17*np.sin(t),-.045-.085*np.abs(np.sin(t))-.055*(np.sin(t)<0)*np.abs(np.sin(t))],.034)],1,mt('col'+nom,cou,rough=.7),'col',147,2)
    ci=tube([([(-.62,0,-.20),(0,0,.12),(.62,0,-.20)],.045),([(0,0,.12),(0,0,.36),(.05,0,.47),(.14,0,.50),(.21,0,.43),(.20,0,.33)],.030)],1,mt('cintre','#1f2937',rough=.35,spec=.7),'cintre',148,2); return [o,col,ci]
MA=[maillot('A',dessin('#1d3b8f','#b3202e','rayures','10','#fde047','#fde047'),'#fde047'),maillot('B',dessin('#f8fafc','#dc2626','bande','7','#111827','#dc2626'),'#dc2626')]
def pend(L,x,y,z,k=1.,bal=0.,rz=0.,on=True):
    """accroche un maillot par son crochet au point (x,y,z)"""
    M_=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(bal,4,'Y')@Matrix.Scale(k,4)@Matrix.Translation((-.12,0,-.50))
    for o in L: o.hide_render=not on; o.matrix_world=M_
# --- étiquette « 50 € » barrée et étoile « 0 € »
def plaque(nom,P,ep,m,img,b,idx):
    o=extrude(nom,P,0,ep,m,idx); x0,x1,z0,z1=b; f=quad(nom+'f',[(x0,-.012,z0),(x1,-.012,z0),(x1,-.012,z1),(x0,-.012,z1)],texmat(nom+'f',img,em=np.uint8(img*.45),strength=.6,rough=.6),idx); return [o,f]
def arr(l,h,r,n=8): return [(cx_+r*math.cos(a),cz+r*math.sin(a)) for cx_,cz,a0 in((l/2-r,h/2-r,0),(-l/2+r,h/2-r,90),(-l/2+r,-h/2+r,180),(l/2-r,-h/2+r,270)) for a in np.radians(np.linspace(a0,a0+90,n))]
im=Image.new('RGB',(700,420),'#ffffff'); d=ImageDraw.Draw(im); d.text((350,205),'50 €',font=FT(300),fill='#111827',anchor='mm'); d.line((60,330,640,90),fill='#dc2626',width=34); ET50=plaque('et50',arr(1.62,1.0,.16),.10,mt('et','#ffffff'),np.array(im),(-.75,.75,-.45,.45),149)
im=Image.new('RGB',(700,700),'#fde047'); d=ImageDraw.Draw(im); d.text((350,290),'0 €',font=FT(412),fill='#dc2626',anchor='mm'); d.text((350,565),'GRATUIT',font=FT(138),fill='#dc2626',anchor='mm'); ET0=plaque('et0',[((1.18 if i%2 else .98)*math.cos(i*math.pi/18),(1.18 if i%2 else .98)*math.sin(i*math.pi/18)) for i in range(36)],.14,mt('eto','#fde047',emit=.25),np.array(im),(-.67,.67,-.67,.67),149)                    # plaque du texte entièrement dans l'étoile : aucun coin carré ne dépasse
# --- calendriers
def cal(nom,j,mo):
    im=Image.new('RGB',(600,660),'#f8fafc'); d=ImageDraw.Draw(im); d.rectangle((0,0,600,170),fill='#dc2626'); d.text((300,88),mo,font=FT(130),fill='#ffffff',anchor='mm'); d.text((300,410),j,font=FT(380),fill='#111827',anchor='mm'); return plaque(nom,arr(2.3,2.5,.14),.5,mt('cal','#e5e7eb'),np.array(im),(-1.08,1.08,-1.18,1.18),150)
CA=[cal('ca%d'%i,j,m_) for i,(j,m_) in enumerate((('26','DÉC'),('04','JANV')))]
def pose_l(L,x,y,z,k=1.,rx=0.,ry=0.,rz=0.,on=True):
    for o in L: o.hide_render=not on; o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(ry,4,'Y')@Matrix.Scale(k,4)
# --- téléphone et chrono : les mêmes que dans les autres vidéos
t_=open(ICI0+'/../reveillon3d/decor.py').read(); exec(t_[t_.index('from telephone import Telephone'):].replace("mt('chro'","B.mat('d_chro'"))
RAIL=tube([([(-3.6,.35,0),(3.6,.35,0)],.09)],1,mt('rail','#e5e7eb',rough=.25,spec=.9),'rail',151,2)
