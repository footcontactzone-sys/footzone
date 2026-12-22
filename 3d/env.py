import os
import bpy,numpy as np,math,cv2
from mathutils import Matrix,Vector
from PIL import Image,ImageDraw,ImageFont
from vieux import mat,obj,tube,lin
from sdf import *
ANT=os.path.dirname(os.path.abspath(__file__))+'/polices/Anton-Regular.ttf'
R=np.random.default_rng(11)
GY=-52; GW=8.6; GH=10.6
def teximg(name,arr):
    p='/tmp/tex_%s.png'%name; Image.fromarray(arr).save(p); return bpy.data.images.load(p)
def texmat(name,arr,em=None,strength=1,rough=.8,alpha=False):
    m=mat(name,rough=rough); nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=teximg(name,arr); nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if alpha: nt.links.new(t.outputs[1],b.inputs['Alpha'])
    if em is not None: e=nt.nodes.new('ShaderNodeTexImage'); e.image=teximg(name+'e',em); nt.links.new(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=strength
    return m
def quad(name,P,m,idx,uv=((0,0),(1,0),(1,1),(0,1))):
    o=obj(name,P,[(0,1,2,3)],m,idx); u=o.data.uv_layers.new(name='u')
    for l in o.data.loops: u.data[l.index].uv=uv[l.vertex_index]
    for q in o.data.polygons: q.use_smooth=False
    return o
def boxo(name,c,s,m,idx):
    c=np.array(c);s=np.array(s)/2; V=[c+s*np.array([a,b,d]) for a in(-1,1) for b in(-1,1) for d in(-1,1)]; o=obj(name,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,idx)
    for q in o.data.polygons: q.use_smooth=False
    return o
def facade(i,nx,nz,base):
    cw,ch=44,52; W,H=nx*cw,nz*ch; im=Image.new('RGB',(W,H),base); d=ImageDraw.Draw(im); em=Image.new('RGB',(W,H),(0,0,0)); e=ImageDraw.Draw(em)
    for z in range(nz):
        d.rectangle([0,z*ch,W,z*ch+3],fill=tuple(int(c*.72) for c in base))
        for x in range(nx):
            a=(x*cw+11,z*ch+13,x*cw+33,z*ch+41); on=R.random()<.36; col=[(255,196,92),(255,170,70),(120,220,255),(255,120,190)][R.choice(4,p=[.55,.25,.12,.08])]
            d.rectangle([a[0]-3,a[1]-3,a[2]+3,a[3]+3],fill=tuple(int(c*.6) for c in base)); d.rectangle(a,fill=col if on else (24,26,52))
            if on:
                e.rectangle(a,fill=col)
                if R.random()<.4: e.rectangle([a[0],a[1],a[0]+8,a[3]],fill=tuple(int(c*.45) for c in col))
                if R.random()<.15: e.ellipse([a[0]+9,a[1]+8,a[0]+17,a[1]+16],fill=(30,15,30)); e.rectangle([a[0]+6,a[1]+16,a[0]+20,a[3]],fill=(30,15,30))
            d.line([(a[0]+11,a[1]),(a[0]+11,a[3])],fill=(20,20,40),width=2)
            if (x+i)%3==0:
                d.rectangle([a[0]-6,a[3]-9,a[2]+6,a[3]+5],outline=(18,18,40),width=2)
                for q in range(a[0]-4,a[2]+6,5): d.line([(q,a[3]-9),(q,a[3]+5)],fill=(18,18,40))
    return np.array(im),np.array(em)
class Env:
    def __init__(s):
        # terrain
        N=2048; t=np.zeros((N,N,3),np.uint8); hw=62.;  # demi-taille monde
        px=lambda v:int((v+hw)/(2*hw)*N)
        for k in range(16): t[k*N//16:(k+1)*N//16]=(24,122,66) if k%2 else (18,102,56)
        n=cv2.resize(R.normal(0,1,(512,512)).astype(np.float32),(N,N)); t=np.clip(t*(1+.10*n[...,None]),0,255).astype(np.uint8)
        L=lambda a,b,w=9: cv2.line(t,(px(a[0]),N-px(a[1])),(px(b[0]),N-px(b[1])),(236,246,240),w,cv2.LINE_AA)
        for a,b in (((-34,-52),(34,-52)),((-34,52),(34,52)),((-34,-52),(-34,52)),((34,-52),(34,52)),((-34,6),(34,6))): L(a,b)
        cv2.circle(t,(px(0),N-px(6)),int(11/(2*hw)*N),(236,246,240),9,cv2.LINE_AA); cv2.ellipse(t,(px(0),N-px(-52)),(int(20/(2*hw)*N),)*2,0,180,360,(236,246,240),9,cv2.LINE_AA)
        m=texmat('turf',t,rough=.75); quad('turf',[(-hw,-hw,0),(hw,-hw,0),(hw,hw,0),(-hw,hw,0)],m,90)
        quad('sol',[(-400,-400,-.05),(400,-400,-.05),(400,400,-.05),(-400,400,-.05)],mat('sol','#20223c',rough=.5),91)
        # but
        pm=mat('poteau','#f8fafc',rough=.3); s.goal=[tube([([(-GW,GY,0),(-GW,GY,GH),(GW,GY,GH),(GW,GY,0)],.24)],1,pm,'but',92),tube([([(x,GY,GH),(x,GY-3,GH-.3),(x,GY-5.5,0)],.12) for x in(-GW,GW)],1,pm,'but2',92)]
        s.gx=np.linspace(-GW,GW,24); s.gu=np.linspace(0,1,16); paths=[(np.zeros((16,3)),.035) for _ in s.gx]+[(np.zeros((24,3)),.035) for _ in s.gu]; s.net=tube(paths,1,mat('filet','#dbeafe',emit=.25),'filet',93,1); s.setnet((0,0,0),0)
        # poteau d'en face
        tube([([(-GW,52,0),(-GW,52,GH),(GW,52,GH),(GW,52,0)],.24)],1,pm,'but3',92)
        # grillage
        g=np.zeros((256,256,4),np.uint8); g[...,:3]=(150,190,205)
        for k in range(-256,512,32):
            cv2.line(g,(k,0),(k+256,256),(150,190,205,255),3,cv2.LINE_AA); cv2.line(g,(k,256),(k+256,0),(150,190,205,255),3,cv2.LINE_AA)
        gm=texmat('grillage',g,alpha=True)
        for a,b in (((-42,-60),(42,-60)),((42,-60),(42,60)),((42,60),(-42,60)),((-42,60),(-42,-60))):
            l=math.dist(a,b)/4; gq=quad('grille',[(*a,0),(*b,0),(*b,15),(*a,15)],gm,94,((0,0),(l,0),(l,4),(0,4)))
            if a[1]==b[1]==-60: s.back=[gq]
            nn=int(math.dist(a,b)/14); fm=mat('fer','#1b3b52',rough=.4)
            tube([([(a[0]+(b[0]-a[0])*k/nn,a[1]+(b[1]-a[1])*k/nn,0),(a[0]+(b[0]-a[0])*k/nn,a[1]+(b[1]-a[1])*k/nn,15.4)],.16) for k in range(nn+1)]+[([(*a,15.2),(*b,15.2)],.14)],1,fm,'pot',94,1)
        # immeubles
        B=[(-92,112,46,70),(-38,120,40,98),(12,116,44,76),(62,122,42,108),(106,108,40,64),(-104,-112,48,92),(-48,-122,42,70),(4,-118,46,104),(56,-122,44,74),(106,-112,42,98),(-122,40,60,84),(-126,-36,56,68),(124,40,60,76),(126,-34,54,102)]
        cols=[(116,92,140),(92,100,150),(150,104,118),(84,120,140),(134,112,150)]
        for i,(x,y,w,h) in enumerate(B):
            side=abs(x)>115; nx=int(w/5.2); nz=int(h/6.2); a,e=facade(i,nx,nz,cols[i%5]); fm=texmat('fac%d'%i,a,e,2.6); d=26
            dark=mat('mur%d'%i,'#3a3560',rough=.9)
            if side: sg=1 if x>0 else -1; boxo('imm',(x+sg*d/2+sg*.2,y,h/2),(d,w,h),dark,100+i); q=[(x,y-w/2,0),(x,y+w/2,0),(x,y+w/2,h),(x,y-w/2,h)]
            else: sg=1 if y>0 else -1; boxo('imm',(x,y+sg*d/2+sg*.2,h/2),(w,d,h),dark,100+i); q=[(x-w/2,y,0),(x+w/2,y,0),(x+w/2,y,h),(x-w/2,y,h)]
            quad('facade',q,fm,100+i); boxo('toit',(x+(sg*d/2 if side else 0),y+(0 if side else sg*d/2),h+.8),((d if side else w)+2,(w if side else d)+2,1.6),mat('toit','#2a2750'),100+i)
            boxo('edic',(x+(sg*d/2 if side else 6),y+(0 if side else sg*d/2),h+4),(8,8,6),dark,100+i)
        # snack
        im=Image.new('RGB',(900,150),(20,12,30)); dr=ImageDraw.Draw(im); dr.text((450,72),'SNACK DU CITY',font=ImageFont.truetype(ANT,112),fill=(255,190,40),anchor='mm'); a=np.array(im)
        for (cx,cy,sg) in ((-26,72,-1),(30,-74,1)):
            boxo('snack',(cx,cy-sg*4,5),(26,8,10),mat('snk','#5b2a4a'),120); quad('ens',[(cx-13,cy+sg*.3,10),(cx+13,cy+sg*.3,10),(cx+13,cy+sg*.3,14.3),(cx-13,cy+sg*.3,14.3)] if sg<0 else [(cx+13,cy+.3,10),(cx-13,cy+.3,10),(cx-13,cy+.3,14.3),(cx+13,cy+.3,14.3)],texmat('ens',a,a,3.),121)
            boxo('vit',(cx,cy+sg*.1,5.2),(21,.3,5.5),mat('vit','#ffd27a',emit=3.),122)
            for k in range(10): boxo('store',(cx-11.7+k*2.6,cy+sg*2,9.2),(2.6,4,.35),mat('st%d'%(k%2),'#e11d48' if k%2 else '#fff7ed'),123)
        # arbres
        tm=[mat('ar%d'%k,c,rough=.9) for k,c in enumerate(('#1f7a4d','#2a8f63','#176347'))]
        for i,(x,y) in enumerate([(-60,74),(-48,78),(8,76),(50,74),(66,80),(-66,-76),(-20,-76),(4,-78),(62,-72),(-62,20),(62,10),(-64,-30),(64,-40)]):
            tube([([(x,y,0),(x,y,9)],.7)],1,mat('tronc','#5a3a2e'),'tr',130,1); p,lo,h=grid((-10,-10,-10),(10,10,10),.7); d=9
            for k in range(7): c=R.normal(0,2.4,3); d=su(d,np.linalg.norm(p-np.float32(c),axis=-1)-R.uniform(2.4,3.8),.8) if k else np.linalg.norm(p,axis=-1)-3.6
            v,f=mesh(d,lo,h); obj('feuil',v*1.15+np.array([x,y,14]),f,tm[i%3],131+i%3)
        # projecteurs
        s.pj=[]
        for (x,y) in ((-40,58),(40,58),(-40,-58),(40,-58)):
            tube([([(x,y,0),(x,y,34)],.35)],1,mat('mat','#26304f'),'mat',95,1); s.pj.append(boxo('proj',(x,y,35),(7,1.6,4),mat('pj','#fff3d0',emit=14),96))
        # ballon
        phi=(1+5**.5)/2; ic=np.array([v for a in(-1,1) for b in(-phi,phi) for v in((0,a,b),(a,b,0),(b,0,a))]); ic=ic/np.linalg.norm(ic[0]); do=[]
        for a in range(12):
            for b in range(a):
                for c in range(b):
                    q=ic[[a,b,c]]
                    if min(q[0]@q[1],q[1]@q[2],q[0]@q[2])>.4: z=q.sum(0); do.append(z/np.linalg.norm(z))
        do=np.array(do); p,lo,h=grid((-.75,)*3,(.75,)*3,.0125); v,f=mesh(np.linalg.norm(p,axis=-1)-.64,lo,h); u=v/np.linalg.norm(v,axis=1)[:,None]
        A=np.arccos(np.clip(u@ic.T,-1,1)).min(1)/.3485; BB=np.arccos(np.clip(u@do.T,-1,1)); BB.sort(1); hexd=BB[:,1]-BB[:,0]; a1=np.arccos(np.clip(u@ic.T,-1,1)).min(1); pent=a1-BB[:,0]*.86+.0; isp=a1<BB[:,0]*.86+.045
        e=BB[:,0]*.86+.045-a1; k=np.clip(.5+e/.03,0,1)[:,None]; col=lin('#f4f7fb')*(1-k)+lin('#0d1122')*k; sm=np.clip(1.4-np.where(e>0,9,hexd)/.022,0,1)[:,None]; col=col*(1-sm)+lin('#3b4260')*sm; s.ball=obj('ballon',v,f,mat('ballon',vcol=True,rough=.35),97,col); s.ic=ic; s.do=do
    def setnet(s,c,amp):
        k=0; f=lambda x,u:(x,GY-5.5+ (5.0*(u**1.6) if u>.0 else 0)-amp*math.exp(-(((x-c[0])/3.0)**2+((u*GH-c[2])/2.6)**2)),u*(GH-.1))
        for sp,x in zip(s.net.data.splines[:24],s.gx):
            for p,u in zip(sp.points,s.gu): p.co=(*f(x,u),1)
        for sp,u in zip(s.net.data.splines[24:],s.gu):
            for p,x in zip(sp.points,s.gx): p.co=(*f(x,u),1)
def light(name,loc,to,e,col,size=6):
    l=bpy.data.lights.new(name,'AREA'); l.energy=e; l.color=col; l.size=size; o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); aim(o,loc,to); return o
def aim(o,loc,to,roll=0):
    o.matrix_world=Matrix.Translation(loc)@(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')
