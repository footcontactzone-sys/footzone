"""Persos 3D FootZone — proportions sportives (environ 6,8 têtes), visage animable, tissus. Unités : 10.2 = 1,80 m. Face vers -Y, pieds à z=0."""
import bpy,numpy as np,math
from mathutils import Matrix,Vector
from scipy.ndimage import map_coordinates
from scipy.sparse import coo_matrix,diags
from sdf import *
import yeux as YX                 # paupières mobiles et regard (clé « yeux » du perso) ; ancienne version : persos_anciens_yeux.py
HS=.555*1.12                  # échelle de la tête (+12 % le 22/12, cheveux compris)
ss1=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def lin(h):
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
A=lambda *a:np.array(a,float)
unit=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
# ------------------------------------------------------------------ matières
def mat(name,col=None,rough=.6,emit=0,vcol=False,spec=.3,tissu=None,k=1.):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    c=lin(col) if col else A(.5,.5,.5); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec
    if vcol:
        a=N('ShaderNodeVertexColor'); a.layer_name='Col'; L(a.outputs[0],b.inputs['Base Color']); bw=N('ShaderNodeRGBToBW'); L(a.outputs[0],bw.inputs[0]); k_=N('ShaderNodeMath'); k_.operation='MULTIPLY'; L(bw.outputs[0],k_.inputs[0]); k_.inputs[1].default_value=26; k2=N('ShaderNodeMath'); k2.operation='MINIMUM'; L(k_.outputs[0],k2.inputs[0]); k2.inputs[1].default_value=spec; L(k2.outputs[0],b.inputs['Specular IOR Level'])       # cheveux rasés : pas de brillance
        ao=N('ShaderNodeOutputAOV'); ao.aov_name='cou'; L(a.outputs[1],ao.inputs['Value'])
    if not vcol: ao=N('ShaderNodeOutputAOV'); ao.aov_name='cou'; ao.inputs['Value'].default_value=1
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    if tissu:
        at=N('ShaderNodeAttribute'); at.attribute_name='rest' if tissu=='cotes' else 'patron'
        def math_(op,x,y=None):
            n=N('ShaderNodeMath'); n.operation=op
            for i,v in enumerate((x,y)):
                if v is None: continue
                if isinstance(v,(int,float)): n.inputs[i].default_value=v
                else: L(v,n.inputs[i])
            return n.outputs[0]
        sp=N('ShaderNodeSeparateXYZ'); L(at.outputs['Vector'],sp.inputs[0]); x,y,z=sp.outputs
        def noise(sc,stretch=(1,1,1),det=2):
            mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; L(at.outputs['Vector'],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; L(mp.outputs[0],n.inputs['Vector']); return n.outputs[0]
        if tissu=='molleton':   # sweat / jogging : maille chinée + fines côtes en biais
            f=noise(11*k,(3.6,.8,1)); w=math_('SINE',math_('MULTIPLY',math_('ADD',y,math_('MULTIPLY',x,.6)),105*k)); h=math_('ADD',math_('MULTIPLY',f,1.7),math_('MULTIPLY',w,.13))
        elif tissu=='mesh':     # maillot : petits trous d'aération réguliers
            q=math_('MULTIPLY',math_('COSINE',math_('MULTIPLY',x,58*k)),math_('COSINE',math_('MULTIPLY',y,58*k))); h=math_('SUBTRACT',1.,math_('MINIMUM',math_('MULTIPLY',math_('MAXIMUM',math_('SUBTRACT',q,.38),0.),2.6),1.))
        elif tissu=='cotes':    # bord-côte (poignets, bas, chaussettes) : repère local du membre
            h=math_('ADD',math_('MULTIPLY',math_('SINE',math_('MULTIPLY',math_('ARCTAN2',x,y),34*k)),.42),.5)
        else:                   # satin (short) : lignes verticales fines
            h=math_('ADD',math_('MULTIPLY',math_('SINE',math_('MULTIPLY',x,95*k)),.12),math_('MULTIPLY',noise(6,(1,.4,1)),1.2))
        amp={'molleton':.55,'mesh':.42,'cotes':.42,'satin':.35}[tissu]
        r=N('ShaderNodeMix'); r.data_type='RGBA'; L(math_('MINIMUM',math_('MAXIMUM',h,0.),1.),r.inputs['Factor']); r.inputs['A'].default_value=(*(c*(1-amp)),1); r.inputs['B'].default_value=(*np.minimum(c*(1+amp*.45),1),1); L(r.outputs['Result'],b.inputs['Base Color'])
        u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=.55; u.inputs['Distance'].default_value=.03; L(h,u.inputs['Height']); L(u.outputs[0],b.inputs['Normal'])
    return m
def obj(name,v,f,m,idx=1,col=None,rest=None):
    v=np.asarray(v,np.float32); f=f.tolist() if isinstance(f,np.ndarray) else [tuple(map(int,q)) for q in f]; me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f); me.shade_smooth(); me.materials.append(m)
    if col is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((len(v),4),np.float32); col=np.asarray(col); c[:,:col.shape[1]]=col; a.data.foreach_set('color',c.ravel())
    a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(v if rest is None else rest,np.float32).ravel())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.pass_index=idx; return o
def patron(o,v,f,parts):
    """parts = [(masque(centre des faces), origine, axe, rayon_x, rayon_y)] ; u = tour du membre, v = longueur"""
    f=np.asarray(f); C=v[f].mean(1); uv=np.zeros(f.shape+(2,)); 
    for m,O,ax,rx,ry in parts:
        k=m(C); ax=unit(ax); e1=unit(np.cross([0,-1,0],ax)); e2=np.cross(ax,e1); q=v[f[k]]-np.asarray(O); a=np.arctan2(q@e1/rx,-(q@e2)/ry); a=a[:,:1]+(a-a[:,:1]+np.pi)%(2*np.pi)-np.pi; uv[k]=np.stack([a*(rx+ry)/2,q@ax],-1)
    a=o.data.attributes.new('patron','FLOAT_VECTOR','CORNER'); w=np.zeros((len(o.data.loops),3),np.float32); w[:,:2]=uv.reshape(-1,2); a.data.foreach_set('vector',w.ravel())
def setv(o,v): o.data.vertices.foreach_set('co',np.asarray(v,np.float32).ravel()); o.data.update()
def getv(o): v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3)
def sweep(P,r1,r2=None,M=8,ref=(0,-1,0)):
    """tube le long de P (N,3) ; r1 = rayon vers ref, r2 = rayon perpendiculaire -> sommets (N*M,3)"""
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; n=np.asarray(ref,float)-T*(T@np.asarray(ref,float))[:,None]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; b=np.cross(T,n)
    r1=np.broadcast_to(r1,len(P)); r2=r1 if r2 is None else np.broadcast_to(r2,len(P)); a=np.arange(M)/M*2*np.pi; return (P[:,None]+n[:,None]*(np.cos(a)[None,:,None]*r1[:,None,None])+b[:,None]*(np.sin(a)[None,:,None]*r2[:,None,None])).reshape(-1,3)
def tube_faces(N,M=8):
    F=[]
    for i in range(N-1):
        for j in range(M): a=i*M+j; b=i*M+(j+1)%M; F.append((a,b,b+M,a+M))
    return F+[tuple(range(M))[::-1],tuple(range((N-1)*M,N*M))]
def tubes(paths,m,name,idx,M=8,ref=(0,-1,0)):
    V=[];F=[];k=0
    for P,r in paths: v=sweep(P,r,None,M,ref); V.append(v); F+=[tuple(i+k for i in q) for q in tube_faces(len(P),M)]; k+=len(v)
    return obj(name,np.vstack(V),F,m,idx)
def grid_faces(n,m): return [(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)]
def pli(ph,net=1.5): return (.5+.5*np.cos(2*ph))**net          # crête de pli (douce en bas, vive en haut)
def warp(p,s=1.): x,y,z=p[...,0],p[...,1],p[...,2]; return s*(.5*np.sin(2.3*x+1.7*z+.6)+.35*np.sin(3.9*y-2.1*z+x)+.25*np.sin(5.1*z+3.3*x+2.0))
# ------------------------------------------------------------------ tête (repère local d'origine, identique au charadesign validé)
smax=lambda a,b,k:-su(-a,-b,k)
MACH=dict(gw=.78,gz=-.64,cw=.235,cz=-1.20,k=.08,ment=.19,ang=-.93)      # mâchoire. gw,gz : largeur vue de face ; cw,cz : menton ; ang : hauteur de l'angle vu de profil
OT=np.array([0,-.055,9.49])                                             # centre du crâne au repos, repère du corps
def mach_sdf(p,M=MACH):
    x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.sqrt(x*x+1e-4); gz,cz,gw,cw=M['gz'],M['cz'],M['gw'],M['cw']; W=lambda z:np.where(z>gz,gw+(.90-gw)*np.clip((z-gz)/(.05-gz),0,1)**1.1,gw-(gw-cw)*np.clip((gz-z)/(gz-cz),0,1)**1.02); w=W(z); k=ss1(-.55,-.20,y); w=w*(1-k)+k*(W(z-.24)+2*W(z-.12)+2*W(z)+2*W(z+.12)+W(z+.24))/8      # de face : inchangé ; de côté : joue plus ronde
    flanc=(ax-w)*np.where(z>gz,.97,.74)
    yf=np.interp(z,[-1.3,-1.18,-1.06,-.93,-.84,-.72,-.5,-.2],[-.60,-.70,-.755,-.745,-.775,-.80,-.84,-.90]).astype(np.float32); devant=(yf+.62*ax**2.0-y)*.72
    arriere=(y-.20)*.95; dessous=(cz+.01+(M['ang']-cz)*np.clip((y+.66)/.72,0,1.25)**1.25-z)*.95             # branche verticale sous l'oreille, angle rond, puis presque plat vers le menton
    m=smax(smax(flanc,devant,.16),smax(arriere,dessous,.26),M['k']); return smax(m,z-.0,.25)
def head_sdf(p,M=MACH):
    x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.sqrt(x*x+1e-4)
    d=ell(p,(0,.06,.12),(.95,1.02,1.03))
    m=mach_sdf(p,M); d=su(d,m,.10+.28*ss1(-.25,.14,y)*ss1(-.42,-.70,z))
    for s in(-1,1): d=su(d,ell(p,(s*.44,-.50,-.30),(.32,.30,.24)),.22)
    d=su(d,ell(p,(0,-.62,.22),(.62,.285,.14)),.22)
    for s in(-1,1): d=ss(d,ell(p,(s*.37,-1.075,-.03),(.36,.215,.29)),.13); d=ss(d,ell(p,(s*.36,-.975,-.02),(.2,.13,.17)),.12)      # orbites : creux large, puis logement de l'oeil
    d=su(d,ell(p,(0,-.665,-.70),(.25,.215,.20)),.14)
    for zz,yy,q in((-.680,-.815,.085),(-.830,-.800,.090)): d=su(d,ell(p,(0,yy,zz),(.235,.085,q)),.07)         # lèvres : deux bombés simples
    a=M['ment']; return su(d,su(ell(p,(-a*.55,-.700,-1.075),(a*.85,.135,.125)),ell(p,(a*.55,-.700,-1.075),(a*.85,.135,.125)),.06),.12)
def cou_sdf(q,rc,prof):
    """cou (repère du corps) : largeur de face rc, profondeur prof, penché vers l'avant, évasé vers les trapèzes"""
    x,y,z=q[...,0],q[...,1],q[...,2]; yc=.08-.17*(np.clip(z,8.,9.3)-8.4); a=rc*(1+.08*ss1(8.45,8.05,z)-.10*ss1(8.66,8.95,z)); b=prof*(1+.06*ss1(8.4,8.0,z)-.05*ss1(8.66,8.95,z))
    d=(np.sqrt((x/a)**2+((y-yc)/b)**2+1e-6)-1)*rc; d=su(d,cone(q,(-.42,.05,8.12),(.42,.05,8.12),.15,.15),.22)
    for sd in(-1,1): d=su(d,cone(q,(sd*.30,.20,8.02),(sd*.08,.30,8.52),.13,.09),.10); d=su(d,cone(q,(sd*rc*.80,.02,9.0),(sd*.09,-.17,8.36),.055,.07),.07)
    return np.maximum(np.maximum(d,7.95-z),z-9.35)
class Face:
    """tout ce qui bouge sur le visage ; reçoit un dict d'expression"""
    ZERO=dict(bi=0,bo=0,ba=0,bl=0,br=0,lu=.10,ls=0,ll=.02,es=1,gx=0,gz=0,mw=.19,mo=0,ol=1,cl=0,cr=0,mx=0,teeth=0,jaw=0,grin=0,fur=0,nas=0,fro=0,moue=0,clin=0,clinl=0,clinr=0,plisse=0,ovale=0,fv=0,lie=0,joue=0)
    def __init__(s,ch,n,I,sk,hc,rng):
        s.ch=ch; c=ch.c; s.sk=sk; HM=dict(MACH,**c.get('machoire',{})); hs=lambda p:head_sdf(p,HM)
        gx=np.arange(-1,1.0001,.02); gz=np.arange(-1.4,1.0001,.02); y=np.linspace(-1.6,.2,260,dtype=np.float32); G=np.stack(np.meshgrid(gx,y,gz,indexing='ij'),-1).astype(np.float32); d=hs(G); i=np.argmax(d<0,1); s.Y=y[i]; s.Y[~(d<0).any(1)]=0
        # crâne
        p,lo,h=grid((-1.35,-1.45,-2.52),(1.35,1.35,1.4),.020 if 'yeux' in c else .032); d=hs(p)
        for sd in (-1,1):
            e=ell(p,(sd*.99,.08,-.05),(.13,.24,.32)); e=ss(e,ell(p,(sd*1.1,.02,-.03),(.09,.15,.2)),.05); d=su(d,e,.08)
        no=su(cone(p,(.006,-.835,.20),(-.004,-.935,-.12),.090,.086),cone(p,(-.004,-.935,-.12),(-.020,-1.000,-.355),.086,.112),.10); no=su(no,ell(p,(.112,-.965,-.41),(.105,.10,.076)),.014); no=su(no,ell(p,(-.127,-.965,-.41),(.095,.10,.072)),.014); d=su(d,no,.055-.035*ss1(-.27,-.38,p[...,2]))
        if 'yeux' in c: yq=YX.reglages(c['yeux']); d=YX.sculpter(p,d,yq)
        dn=cou_sdf(p*HS+OT.astype(np.float32),c.get('cou',.30),c.get('coup',.35))/HS; k=.05+.33*ss1(-.05,.45,p[...,1]); dh=d; d=su(dh,dn,k)
        v,f=mesh(d,lo,h); x,y,z=v.T; col=np.tile(sk,(len(v),1)); ix=((v-lo)/h).T; a=map_coordinates(dn,ix,order=1)-map_coordinates(dh,ix,order=1); masque=ss1(-.02,.02,a); bas=smax((y-.20)*.95,(HM['cz']+.01+(HM['ang']-HM['cz'])*np.clip((y+.66)/.72,0,1.25)**1.25-z)*.95,.30); net=ss1(.055,.015,bas); s.wt=ss1(-.10,.12,a)
        ed=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]]); G=coo_matrix((np.ones(2*len(ed)),(np.r_[ed[:,0],ed[:,1]],np.r_[ed[:,1],ed[:,0]])),(len(v),)*2).tocsr(); G.data[:]=1; G=diags(1/np.maximum(np.asarray(G.sum(1)).ravel(),1))@G
        for _ in range(26): s.wt=.4*s.wt+.6*(G@s.wt)
        for _ in range(40): masque=.4*masque+.6*(G@masque)
        q=np.maximum(ss1(-.80,-.60,z),ss1(.24,.42,y)); masque=net*(1-q)+masque*q
        s.wt[(z>-.55)|((y<-.42)&(z>-1.3))]=1; s.rest=v*HS+OT; s.wc=ss1(8.62,8.22,s.rest[:,2])*(1-s.wt)
        def mix(m,q): m=np.clip(m,0,1)[:,None]; col[:]=col*(1-m)+np.asarray(q)*m
        fr=ss1(-.1,-.5,y); bk=c.get('blush',.3); mix(bk*fr*(np.exp(-((np.abs(x)-.5)**2/.05+(z+.33)**2/.04))),lin('#c2452d')); mix(1.3*bk*np.exp(-((x/.15)**2+((z+.42)/.12)**2))*(y<-1.0),lin('#a8452f'))
        line=np.where(y<-.3,ss1(.60,.66,z+.10*(np.abs(x)>.55)),1); tr=c['hair']=='tresses'; side=ss1(-.25,.35,z+.42*ss1(0,.6,y))*ss1(-.55,-.42,y) if not tr else ss1(.02,.52,z+.72*ss1(.15,.85,y))**.9*ss1(-.55,-.42,y); mix(np.maximum(line*(z>(.45 if not tr else .60)),side*(.95 if not tr else 1)),hc*.8)
        if c.get('beard'):
            bq=np.maximum(ss1(1.22,.72,((x/.37)**2+((z+1.065)/.19)**2+(np.maximum(y+.60,0)/.20)**2))*(y<-.35),.85*ss1(1.9,.25,(x/.085)**2+((z+.885)/.075)**2)*(y<-.5))
            for _ in range(3): bq=.45*bq+.55*(G@bq)
            mix(bq*.95,hc*.55)
        o_=ss1(-1.62,-1.24,z)*ss1(.12,-.30,y)*(1-masque); nz=np.zeros((len(v),3)); q=v[f]; fn=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]); [np.add.at(nz,f[:,k],fn) for k in range(4)]; nz/=np.linalg.norm(nz,axis=1)[:,None]+1e-9
        col*=1-np.maximum(.52*o_,.55*ss1(-.55,-.92,nz[:,2])*ss1(.05,-.35,y)*(z<-.9)*masque)[:,None]                 # ombre : seulement sous le menton
        s.v0=v.astype(float); s.head=obj(n+'head',v,f,ch.mskin,I+1,np.c_[col,masque]); P=[s.head]
        skd=mat(n+'pli',vcol=False,rough=.8); skd.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*(sk*.32),1); lip=mat(n+'lip',c['lip'],rough=.45); dark=mat(n+'bouche','#2b070a',rough=.6)
        # yeux + reflets
        q,ql,qh=grid((-.25,-.25,-.3),(.25,.25,.3),.02); ev,ef=mesh(ell(q,(0,0,0),(.135,.07,.17)),ql,qh); gv,gf=mesh(ell(q,(0,0,0),(.042,.02,.045)),ql,qh); gl=mat(n+'gl','#ffffff',emit=2.5)
        s.ev,s.gv=ev,gv; s.blanc={}; mbl=mat(n+'blanc','#e9e2d2',emit=.35); s.eye={};s.gl={};s.lu={};s.ll={};s.brow={}
        NA,NV=15,7; s.NA,s.NV=NA,NV; gfc=grid_faces(NV+1,NA)
        for sd in(-1,1):
            s.eye[sd]=obj(n+'eye',ev,ef,ch.mink,I+3); s.gl[sd]=obj(n+'gl',gv,gf,gl,I+3); z0=np.zeros(((NV+1)*NA,3))
            for D in(s.lu,s.ll): D[sd]=obj(n+'lid',z0,gfc,ch.mskin,I+1,np.tile(sk*.93,(len(z0),1)))
            s.brow[sd]=obj(n+'brow',np.zeros((11*8,3)),tube_faces(11),ch.mhair,I+2); s.blanc[sd]=obj(n+'blancoeil',ev,ef,mbl,I+3); s.blanc[sd].hide_render=True; P+=[s.eye[sd],s.gl[sd],s.lu[sd],s.ll[sd],s.brow[sd],s.blanc[sd]]
        # bouche
        NM=25; s.NM=NM; s.up=obj(n+'levh',np.zeros((NM*8,3)),tube_faces(NM),lip,I+1); s.lo=obj(n+'levb',np.zeros((NM*8,3)),tube_faces(NM),lip,I+1); s.trait=obj(n+'trait',np.zeros((NM*8,3)),tube_faces(NM),dark,I+3)
        s.fond=obj(n+'fond',np.zeros((NM*5,3)),grid_faces(5,NM),dark,I+3); NT=61; s.NT=NT; cx=np.linspace(-1,1,NT); sep=1-.55*(np.abs(np.sin(cx*np.pi*3.5+np.pi/2))**14); tc=np.tile((A(.93,.93,.88)*sep[:,None]),(4,1)); mt=mat(n+'dents',vcol=True,rough=.25)
        s.th=obj(n+'dh',np.zeros((NT*4,3)),grid_faces(4,NT),mt,I+2,tc); s.tb=obj(n+'db',np.zeros((NT*4,3)),grid_faces(4,NT),mt,I+2,tc*.94); P+=[s.up,s.lo,s.trait,s.fond,s.th,s.tb]
        if c.get('beard'): s.mou=obj(n+'moust',np.zeros((13*8,3)),tube_faces(13),ch.mhair,I+2); P.append(s.mou)
        # plis d'expression
        s.fur=[obj(n+'fur',np.zeros((7*6,3)),tube_faces(7,6),skd,I+1) for _ in(0,1)]; s.nas=[obj(n+'nas',np.zeros((9*6,3)),tube_faces(9,6),skd,I+1) for _ in(0,1)]; s.fro=[obj(n+'fro',np.zeros((15*6,3)),tube_faces(15,6),skd,I+1) for _ in(0,1)]; P+=s.fur+s.nas+s.fro
        # coiffures (inchangées)
        if c['hair']=='boucles':
            q=grid((-1.2,-1.3,-.2),(1.2,1.3,1.6),.04); lm=.55-.50*ss1(.05,.75,q[0][...,1]); dd=np.maximum(ell(q[0],(0,.05,.2),(.99,1.06,1.06))+.085*ss1(.62,.05,q[0][...,2]-lm)*ss1(-.1,.4,q[0][...,1]),-(q[0][...,2]-lm-.10*ss1(-.1,.4,q[0][...,1]))); P.append(obj(n+'cap',*mesh(dd,q[1],.04),ch.mhair,I+2)); paths=[]; gold=math.pi*(3-5**.5)
            for i in range(250):
                zc=1-i/250*.98; r=math.sqrt(max(0,1-zc*zc)); a=i*gold; dr=A(r*math.cos(a),r*math.sin(a),zc); C=A(0,.05,.2)+dr*A(1.0,1.08,1.08)*rng.uniform(1.0,1.10)
                if C[2]<.62-.50*float(ss1(.05,.75,C[1])): continue
                if C[1]<-.6: C[2]-=rng.uniform(0,.10); C[1]-=.05
                ax=unit(dr+rng.normal(0,.55,3)); u=unit(np.cross(ax,[0,0,1.01])); w=np.cross(ax,u); R=rng.uniform(.095,.15); T=np.linspace(0,rng.uniform(1.5,2.4)*2*math.pi,24); l=rng.uniform(.10,.2)
                paths.append((C+np.outer(np.cos(T)*R*(1-.25*T/T[-1]),u)+np.outer(np.sin(T)*R*(1-.25*T/T[-1]),w)+np.outer((T/T[-1]-.3)*l,ax),.043*np.clip(np.minimum(np.linspace(0,5,24),np.linspace(5,0,24)),.35,1)))
            # arrière : les boucles rétrécissent, se couchent sur le crâne et s'éparpillent dans le dégradé (l'avant ne bouge pas)
            C0=A(0,.05,.2); Lm=lambda y:.62-.50*float(ss1(.05,.75,y)); fin_=lambda C:1-float(ss1(-.05,.45,C[1]))*(1-float(ss1(-.05,.62,C[2]-Lm(C[1])))); out=[]
            for Q,r_ in paths:
                m=Q.mean(0); f_=fin_(m)
                if f_<.999: q_=m-C0; Q=m+(Q-m)*(.50+.50*f_)-unit(q_)*np.clip((np.linalg.norm(m/A(1,1.08,1.08)-C0/A(1,1.08,1.08))-.955),0,1)*(1-f_); r_=r_*(.58+.42*f_)
                out.append((Q,r_))
            r2=np.random.default_rng(21)
            for i in range(620):
                zc=.45-i/620*.75; r=math.sqrt(1-zc*zc); a=i*gold; dr=A(r*math.cos(a),r*math.sin(a),zc); C=C0+dr*A(.965,1.035,1.03); u01=r2.uniform(size=6)
                if C[1]<.30: continue
                ht=C[2]-Lm(C[1])
                if ht>.16 or ht<-.30 or u01[0]>.95*float(ss1(-.34,.10,ht+.07*math.sin(a*5)+.05*math.sin(a*11)))**1.3: continue
                k=float(ss1(-.34,.12,ht)); ax=unit(dr+(u01[3:6]-.5)*.35); u=unit(np.cross(ax,[0,0,1.01])); w=np.cross(ax,u); R=(.040+.050*k)*(.8+.5*u01[1]); T=np.linspace(0,(1.0+.7*u01[2])*2*math.pi,18)+i
                out.append((C+np.outer(np.cos(T)*R,u)+np.outer(np.sin(T)*R,w)+np.outer(np.linspace(-.01,.02,18),ax),(.016+.014*k)*np.clip(np.minimum(np.linspace(0,5,18),np.linspace(5,0,18)),.3,1)))
            paths=out
            P.append(tubes(paths,ch.mhair,n+'curls',I+2,6,(.13,.31,.94)))
        else:
            q=grid((-1.2,-1.3,-.4),(1.2,1.35,1.6),.04); Q=q[0]; bd=np.where(Q[...,1]<-.25,.60-Q[...,2],np.maximum(np.abs(Q[...,0])-.80,.42-Q[...,2])); P.append(obj(n+'cap',*mesh(np.maximum(ell(Q,(0,.06,.12),(.972,1.042,1.052)),bd),q[1],.04),ch.mhair,I+2)); paths=[]
            for i in range(-6,7):
                x0=i*.145; pts=[]
                fa=(176+rng.uniform(16,38)-3.2*abs(i)); N_=int(60*(fa-38)/128)                       # angle de la pointe : chaque tresse a sa longueur
                for th_ in np.linspace(38,fa,N_):
                    th=math.radians(th_); u=(th_-38)/128; lat=x0*(.95-.35*max(0,u-.55)/.45) if u<1 else x0*(.60+.10*(u-1)); k=math.sqrt(max(.03,1-(lat/.99)**2)); e_=.02*max(0,u-1.02)
                    pts.append((lat+.05*max(0,u-1)*math.sin(i*2.1),.06-math.cos(th)*(1.05+e_)*k,.12+math.sin(th)*(1.07+e_)*k))
                q_=np.linspace(0,1,N_); L_=(fa-38)/128; bout=ss1(1.,1-.26/L_,q_); paths.append((np.array(pts),(.052+.016*np.sin(q_*L_*math.pi*2*13))*(.16+.84*bout)))
            P.append(tubes(paths,ch.mhair,n+'braids',I+2,6,(.95,.2,.1)))
        s.parts=P
        if 'yeux' in c:
            V=[o for D in(s.eye,s.gl,s.lu,s.ll,s.blanc,getattr(s,'iris',{}),getattr(s,'cils',{})) for o in D.values()]; s.parts=[o for o in s.parts if o not in V]
            for o in V: o.hide_render=True
            s.paup=YX.Yeux(globals(),s,ch,n+'f',I,sk,yq,hs); s.parts+=s.paup.parts; s.meches=YX.Meches([o for o in s.parts if o.pass_index==I+2 and not any(k in o.name for k in('brow','dh','db','moust'))])
    def S(s,x,z,off=0.):
        x=np.atleast_1d(np.asarray(x,float)); z=np.asarray(z,float)*np.ones_like(x); return map_coordinates(s.Y,[(x+1)/.02,(z+1.4)/.02],order=1,mode='nearest')-off
    def pose(s,E):
        e=dict(s.ZERO,**E); w,mo=e['mw'],max(0,e['mo']); z0=-.755+.02*e['moue']; o1=mo*.42*(2-e['ol']); o2=mo*.58*e['ol']+mo*.42*(e['ol']-1)
        def cur(x):
            t=np.clip((x-e['mx'])/w,-1,1); c=np.where(t<0,e['cl'],e['cr'])*np.abs(t)**1.8; k=np.clip(1-np.abs(t)**2.6,0,1); ov=e['ovale']; k=k*(1-ov)+np.sqrt(np.clip(1-t*t,0,1))*ov; a1,a2=o1*(1-ov)+mo*.48*ov,o2*(1-ov)+mo*.52*ov; return z0+c+a1*k,z0+c-a2*k
        x=np.linspace(-w,w,s.NM)+e['mx']; zu,zl=cur(x); t=np.linspace(-1,1,s.NM); op=mo>.012
        # --- crâne : mâchoire, pommettes, creux de la bouche
        v=s.v0.copy(); X,Yv,Z=v.T; front=ss1(.45,-.35,Yv); j=ss1(-.66,-1.02,Z)*front*e['jaw']; Z2=Z-.24*j; Y2=Yv+.05*j; X2=X.copy()
        for sd,cc in((-1,e['cl']),(1,e['cr'])):
            g=np.exp(-(((X-sd*.45)/.17)**2+((Z+.40)/.15)**2))*front*(e['grin']+max(0,cc)*1.6); Y2=Y2-.075*g; Z2=Z2+.055*g; X2=X2+sd*.025*g
        a=np.exp(-((X/.16)**2+((Z-.24)/.12)**2))*front*e['fur']; Y2=Y2-.03*a
        if e['joue']:          # la bouche pleine : une joue gonflée (de -1 à 1, le signe donne le côté) (31/12)
            q_=math.copysign(1.,e['joue']); g=np.exp(-(((X-q_*.64)/.35)**2+((Z+.57)/.31)**2)**1.05)*ss1(.45,-.10,Yv)*abs(e['joue']); X2=X2+q_*.370*g; Y2=Y2-.290*g; Z2=Z2-.03*g
        if op: zu_,zl_=cur(X2); ins=ss1(.035,-.02,np.maximum(np.abs(X2-e['mx'])-w*.97,np.maximum(Z2-zu_,zl_-Z2)))*(Yv<-.45); Y2=Y2+.24*ins
        pf=e['moue']; g=np.exp(-((X/.2)**2+((Z+.75)/.12)**2))*(Yv<-.4)*pf; Y2=Y2-.05*g; s.local=s.local0=np.c_[X2,Y2,Z2]; s.E=E
        if hasattr(s,'paup'): s.local=s.local0+s.paup.deplace(E)
        # --- bouche
        prof=np.clip(1-np.abs(t)**2.4,0.02,1); bow=1-.35*np.exp(-(t/.16)**2); zs=lambda z:np.clip(z,-1.02,-.5)
        fat=1+.5*e['moue']; nt=e.get('net') or 0; ru=.030*prof**.6*bow*fat*(1-.15*nt); rl=.040*prof**.6*fat*(1-.12*nt); du=.018+.006*op; yb=.002+.01*e['moue']
        nt=e.get('net') or 0; pr=.24+.30*op+.02*nt*(1-op); en=.35 if op else .9-.45*nt                                                                           # relief des lèvres
        if e['lie']>0:                                                                             # il parle (parle.py) : les lèvres passent sans saut de fermées à ouvertes
            k_=min(1.,e['lie']); pr_=np.maximum(prof,.02+.16*k_); bo_=1-.35*(1-.85*k_*min(1.,e['moue']*1.6))*np.exp(-(t/.16)**2); fa_=1+(.5-.22*k_)*e['moue']; ru=.030*pr_**.6*bo_*fa_*(1-.15*nt); rl=.040*pr_**.6*fa_*(1-.12*nt)
            u_=max(float(ss1(0,.075,mo)),.62*min(1.,e['lie'])); du=.018+.006*u_; en=.9-.45*nt; pr=.24+.02*nt; m_=lambda a,b:a*(1-u_)+b*u_
            setv(s.up,sweep(np.c_[x,m_(s.S(x,zs(zu+du),-ru*en),s.S(x,zs(zu+du),.006)),zu+du],m_(ru*(en+pr)+.001,ru*.95+.002),ru*m_(1.5,1.))); setv(s.lo,sweep(np.c_[x,m_(s.S(x,zs(zl-.026),-rl*en),s.S(x,zs(zl-.026),.010+.018*e['jaw'])),zl-.026],m_(rl*(en+pr)+.001,rl*.95+.002),rl*m_(1.5,1.)))
        elif op:                                                                                   # bouche ouverte : lèvres d'origine (validées)
            setv(s.up,sweep(np.c_[x,s.S(x,zs(zu+du),.006),zu+du],ru*.95+.002,ru)); setv(s.lo,sweep(np.c_[x,s.S(x,zs(zl-.026),.010+.018*e['jaw']),zl-.026],rl*.95+.002,rl))
        else:
            setv(s.up,sweep(np.c_[x,s.S(x,zs(zu+du),-ru*en),zu+du],ru*(en+pr)+.001,ru*(1.1 if op else 1.5))); setv(s.lo,sweep(np.c_[x,s.S(x,zs(zl-.026),-rl*en),zl-.026],rl*(en+pr)+.001,rl*(1.1 if op else 1.5)))
        setv(s.trait,sweep(np.c_[x*1.06-e['mx']*.06,s.S(x*1.06,zs((zu+zl)/2),(.011+.008*e['moue'])*(1-np.abs(t)**6)-.008*np.abs(t)**6+.024*min(1.,e['lie'])*(1-np.abs(t)**6)-(.3*float(ss1(.030,.045,mo)) if op and e['lie']>0 else 0)+.016*nt),(zu+zl)/2],np.full(s.NM,.005 if not op or (e['lie']>0 and mo<.04) else .001),(.011*(1-min(1.,e['lie']))+.0062*min(1.,e['lie'])*np.clip(1-np.abs(t)**5,.02,1)**.5) if not op or (e['lie']>0 and mo<.04) else .001))
        F=[]; 
        for r in np.linspace(0,1,5): zz=zu*(1-r)+zl*r; F.append(np.c_[x,s.S(x,zs(zz),((-.10*(1-e['ovale'])+.016*e['ovale']) if not e['lie']>0 else -.056+.052*np.abs(t)**3) if op else -.2),zz])
        setv(s.fond,np.vstack(F)); xt=np.linspace(-w*.93,w*.93,s.NT)+e['mx']; a_,b_=cur(xt); T=e['teeth']; full=float(np.clip(T-1,0,1)); T=float(np.clip(T,0,1)); fv=float(np.clip(e['fv'],0,1)); H=np.maximum(a_-b_,0)          # dents progressives (0 à 2) et « fv » : les dents du haut se posent sur la lèvre du bas (30/12)
        hh=np.minimum(H*(.62-.10*full+.36*fv),.085*(1+.25*full))*T; hb=np.minimum(H*.46,.095)*full
        for o,top,ht,bot in((s.th,a_+.012,hh,0),(s.tb,b_-.012,hb,1)):
            R=[np.c_[xt,s.S(xt,zs(top),-.035-.35*(xt-e['mx'])**2) + (.3 if ht.max()<.004 else 0),(top-(ht+.012)*r) if not bot else (top+(ht+.012)*r)] for r in np.linspace(0,1,4)]; setv(o,np.vstack(R))
        if hasattr(s,'mou'):
            u=np.linspace(-1,1,13); xm=u*(.30+.45*(w-.19))+e['mx']*.8; zc=cur(np.clip(xm,-w+e['mx'],w+e['mx']))[0]; zm=zc*.75+z0*.25+.150-.055*np.abs(u)**2; setv(s.mou,sweep(np.c_[xm,s.S(xm,zm,.006),zm],.024*(1-.75*np.abs(u)**3),.036*(1-.75*np.abs(u)**3)))
        # --- yeux, paupières, sourcils
        for i,sd in enumerate((-1,1)):
            es=e['es']; ex=sd*.36; ey=float(s.S(ex,-.02)[0])+.012; c=A(ex,ey,-.02); g=A(e['gx']*.045,0,e['gz']*.04); bl=min(1.,abs(e['gx'])/2)*(e.get('blanc') or 0); s.montre_blanc=bl>.02; setv(s.blanc[sd],s.ev*A(es,.80,es*.97)+c+A(0,.004,0)); s.blanc[sd].hide_render=not s.montre_blanc; g2=g*(.55-.06*bl); setv(s.eye[sd],s.ev*A(es*(1-.16*bl),1+.10*bl,es*(1-.04*bl))+c+g2); setv(s.gl[sd],s.gv*es*(1-.15*bl)+c+A(.045-.030*bl,-.066-.004*bl,(.065-.05*bl)*es)+g*(1-bl)+g2*bl)
            lu=e['lu']+(e.get('lul',0) if sd<0 else e.get('lur',0)); ll=e['ll']+(e.get('lll',0) if sd<0 else e.get('llr',0)); rx,rz=.166*max(es,1),.204*max(es,1); a=np.linspace(-1,1,s.NA)*np.pi/2; xx=rx*np.sin(a)*.995; zt=rz*np.cos(a)
            for D,k,sg in((s.lu,lu,1),(s.ll,ll,-1)):
                edge=(rz*(1-2*k)*sg if sg>0 else -rz*(1-2*k))+(e['ls']*xx*sd*(1 if sg>0 else -.35))-.10*(xx/rx)**2*.2*sg; edge=np.clip(edge,-zt,zt); R=[]
                for r in np.linspace(0,1,s.NV): zz=(zt*sg)*(1-r)+edge*r; yy=-.098*np.sqrt(np.clip(1-(xx/(rx*1.0))**2-(zz/(rz*1.0))**2,0,1))-.012; R.append(np.c_[xx+ex,yy+ey,zz-.02])
                R.append(R[-1]+A(0,.05,.0)); setv(D[sd],np.vstack(R))
            t_=np.linspace(0,1,11); rb=e['bl'] if sd<0 else e['br']; sdx=getattr(s,'sourcil_doux',0); rb=.11*math.tanh(rb/.11) if sdx and rb>0 else rb          # gros plan (01/01) : le sourcil monte en entier, en courbe douce, sans se plier
            xb=sd*(.145-.035*max(0,-e['bi'])*6*.5+.49*t_); zb=.245+.05*np.sin(t_*np.pi)*(1+e['ba'])-.02*t_+e['bi']*(1-t_)**1.4+e['bo']*t_**1.2+rb*(.55+.45*np.sin(t_*np.pi) if not sdx else (.88-.12*t_+.06*np.sin(t_*np.pi))); rs=np.interp(t_,np.linspace(0,1,9),[.05,.062,.066,.066,.063,.058,.05,.04,.022])*(1-nt)+nt*np.interp(t_,np.linspace(0,1,9),[.020,.047,.058,.060,.057,.051,.042,.030,.010])
            if sdx and rb>0: wl=min(1.,rb/.07); q_=np.polyfit(t_,zb,2); q_=np.array([q_[0]*.62,q_[1]+q_[0]*.38,q_[2]]); zb=zb*(1-wl)+np.polyval(q_,t_)*wl; rs=rs*(1-wl*np.interp(t_,[0,.1,.2,.3],[.62,.20,.05,0]))          # sourcil levé en gros plan : un seul arc régulier, tête arrondie (Yanis, 1/01/2027)
            setv(s.brow[sd],sweep(np.c_[xb,s.S(xb,zb,(.004+.02*max(0,-e['bi'])*4*(1-t_))*(1-nt)-.012*nt),zb],rs*(.62-.12*nt),rs))
            q=np.linspace(0,1,7); r=e['fur']*.017*np.sin(q*np.pi)**.7+.0002; xf=sd*(.052-.014*q); zf=.13+.17*q; setv(s.fur[i],sweep(np.c_[xf,s.S(xf,zf,.040*e['fur']),zf],r,None,6))
            q=np.linspace(0,1,9); r=e['nas']*.015*np.sin(q*np.pi)**.6+.0002; xn=sd*(.19+(w-.02)*.85*q**.8+.03*np.sin(q*np.pi)); zn=-.40-.36*q; setv(s.nas[i],sweep(np.c_[xn,s.S(xn,zn,.035*e['nas']),zn],r,None,6))
            q=np.linspace(-1,1,15); r=e['fro']*.013*(1-np.abs(q)**2)**.6+.0002; zf=.40+.085*i+.02*np.cos(q*3); setv(s.fro[i],sweep(np.c_[q*(.42-.08*i),s.S(q*.4,zf,.004),zf],r,None,6))
    def suite(s):
        """fin de pose : paupières, regard, sourcils levés devant les cheveux"""
        s.paup.pose(s.E); s.montre_blanc=False
        for o in s.blanc.values(): o.hide_render=True
        for sd in(-1,1): s.meches.devant(s.brow[sd],s.E)
    def expr(s,nom): return dict(s.ZERO,**(dict(EXPR[nom],**s.ch.c.get('expressions',{}).get(nom,{})) if isinstance(nom,str) else nom))          # « expressions » de la fiche : petits réglages propres au perso
EXPR=dict(
    neutre=dict(),
    concentration=dict(bi=-.105,bo=.03,ba=-.4,lu=.27,ls=.30,ll=.16,fur=.8,mw=.175,cl=-.012,cr=-.012,moue=.25),
    effort=dict(bi=-.14,bo=.05,ba=-.5,lu=.33,ls=.42,ll=.27,fur=1,nas=1,mw=.285,mo=.155,cl=.012,cr=.012,teeth=2,grin=.75,jaw=.35),
    provocation=dict(bi=-.03,bo=.0,bl=-.035,br=.125,lu=.33,ls=.0,ll=.12,lur=-.13,mw=.215,mx=.03,cr=.105,cl=-.004,grin=.10,nas=.25,gx=.6),
    surprise=dict(bi=.105,bo=.065,ba=.5,lu=.0,ll=.0,es=1.17,mw=.125,mo=.215,jaw=.5,ovale=1),
    enerve=dict(bi=-.15,bo=.05,ba=-.45,lu=.26,ls=.40,ll=.20,fur=1,nas=.8,mw=.205,cl=-.055,cr=-.045),
    content=dict(bi=.02,ba=.25,lu=.16,ll=.22,mw=.245,cl=.062,cr=.070,grin=.45,nas=.25),
    decu=dict(bi=.075,bo=-.045,ba=-.2,lu=.30,ls=-.22,ll=.10,gz=-.35,mw=.180,cl=-.042,cr=-.042,fro=.5),
    douleur=dict(bi=.125,bo=-.055,ba=-.3,lu=.58,lur=.30,ls=-.26,ll=.42,fur=.9,nas=1,mw=.275,mo=.190,ol=1.05,teeth=2,cl=-.028,cr=-.046,grin=.7,jaw=.55,fro=.8),
    blase=dict(bi=-.02,bo=-.01,bl=-.02,br=.105,lu=.40,ll=.10,mw=.200,cl=-.030,cr=.040,mx=.02,gx=.55,nas=.3),
    timide=dict(bi=.085,bo=.01,ba=.2,lu=.12,ll=.12,mw=.190,cl=.030,cr=.046,gx=-.75,gz=-.35,grin=.25,fro=.3),
    mur=dict(bi=-.075,bo=.02,ba=-.4,lu=.36,ls=.14,ll=.18,fur=.5,mw=.190,cl=-.022,cr=-.022,moue=.3,gz=-.15),
    mdr=dict(bi=.055,bo=.02,ba=.6,lu=.62,ls=-.10,ll=.62,mw=.310,mo=.285,ol=1.45,teeth=1,cl=.095,cr=.095,grin=1,jaw=.85,nas=.8),
    joie=dict(bi=.05,bo=.03,ba=.4,lu=.18,ll=.33,mw=.29,mo=.21,ol=1.5,teeth=1,cl=.085,cr=.085,grin=1,jaw=.55,nas=.7))
def melange(a,b,k):
    A_=dict(Face.ZERO,**a); B_=dict(Face.ZERO,**b); return {q:A_.get(q,0)*(1-k)+B_.get(q,0)*k for q in set(A_)|set(B_)}
unit_=lambda n:n/(np.linalg.norm(n,axis=1)[:,None]+1e-9)
# ------------------------------------------------------------------ corps
L_BRAS,L_AV,L_CUI,L_TIB=1.80,1.50,2.46,2.50
import bras,mains_repos
class Char:
    def __init__(s,cfg):
        s.c=cfg; s.id=cfg['id']; I=s.I=s.id*10; n=s.n=cfg['name']; s.rng=np.random.default_rng(5); sk=s.sk=lin(cfg['skin']); hc=lin(cfg['hc']); s.skinned=[]; s.hand={1:[],-1:[]}; s.foot={1:[],-1:[]}
        s.mskin=mat(n+'skin',vcol=True,rough=.5,spec=.35); s.mink=mat(n+'ink','#120c09',rough=.12,spec=.8); s.mhair=mat(n+'hair',cfg['hc'],rough=.45,spec=.5)
        an=math.radians(33); u=lambda sd:A(sd*math.sin(an),0,-math.cos(an)); J=s.J={'pelvis':A(0,.02,5.58),'taille':A(0,.02,6.12),'chest':A(0,.03,7.08),'neck':A(0,.10,8.42),'head':A(0,.02,8.87)}
        for sd in(-1,1):
            J['s',sd]=A(sd*1.14,.05,7.86); J['e',sd]=J['s',sd]+u(sd)*L_BRAS; J['w',sd]=J['e',sd]+u(sd)*L_AV; J['h',sd]=A(sd*.46,.02,5.38); J['k',sd]=A(sd*.50,-.04,2.92); J['a',sd]=A(sd*.52,.06,.42)
        s.face=Face(s,n,I,sk,hc,s.rng); s.corps()
    # --- habillage d'un maillage par squelette, poids lissés sur la surface
    def lie(s,o,kind,plis=()):
        v=getv(o).astype(float); J=s.J; B=['pelvis','belly','chest','neck']+[(k,sd) for k in('up','fore','th','sh') for sd in(-1,1)]; W=np.zeros((len(v),len(B))); ix={b:i for i,b in enumerate(B)}; z=v[:,2]
        if kind in ix: W[:,ix[kind]]=1
        else:
            if kind in('top','bras'):
                c=ss1(6.1,7.3,z); p=ss1(5.95,5.35,z); W[:,2]=c; W[:,0]=p; W[:,1]=np.clip(1-c-p,0,1)
                for sd in(-1,1):
                    S,E,Wr=J['s',sd],J['e',sd],J['w',sd]; u=unit(E-S); t=(v-S)@u; da=np.linalg.norm(v-S-np.outer(np.clip(t,0,9),u),axis=1); a=ss1(-.10,.50,t)*ss1(.80,.50,da)*(v[:,0]*sd>.3) if kind=='top' else (v[:,0]*sd>0).astype(float)*ss1(-.45,-.1,t); f=ss1(-.24,.24,(v-E)@u); W[:,:4]*=(1-a)[:,None]; W[:,ix['up',sd]]=a*(1-f); W[:,ix['fore',sd]]=a*f
            elif kind=='legs':
                W[:,0]=1
                for sd in(-1,1):
                    H,K,An=J['h',sd],J['k',sd],J['a',sd]; m=ss1(-.06,.06,v[:,0]*sd); a=ss1(.05,-.70,z-H[2])*m; f=ss1(.30,-.30,z-K[2]); W[:,0]-=a; W[:,ix['th',sd]]=a*(1-f); W[:,ix['sh',sd]]=a*f
            elif kind=='cou': a=ss1(8.35,8.85,z); W[:,2]=1-a; W[:,3]=a
            ed=np.empty(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',ed); i,j=ed[::2],ed[1::2]; G=coo_matrix((np.ones(2*len(i)),(np.r_[i,j],np.r_[j,i])),(len(v),)*2).tocsr(); G.data[:]=1; G=diags(1/np.maximum(np.asarray(G.sum(1)).ravel(),1))@G
            for _ in range(14 if kind!='bras' else 5): W=.4*W+.6*(G@W)
        s.lisse=getattr(s,'lisse',{}); s.lisse[o.name]=G if kind=='top' else None; W/=W.sum(1)[:,None]; keep=[i for i in range(len(B)) if W[:,i].max()>1e-3]; nrm=np.empty(len(v)*3,np.float32); o.data.vertices.foreach_get('normal',nrm); s.skinned.append(dict(o=o,v=v,n=nrm.reshape(-1,3).astype(float),B=[B[i] for i in keep],W=W[:,keep],plis=plis,kind=kind))
    def plis_joint(s,v,c,axe,r,sg,freq=15.,k=1.):
        """plis qui apparaissent quand l'articulation c se plie : bourrelets dans le creux, tissu tendu dehors"""
        t=(v-c)@axe; q=v-c; rad=q-np.outer(t,axe); dv=rad[:,1]*sg/np.maximum(np.linalg.norm(rad,axis=1),1e-6); m=np.exp(-(t/.42)**2)*(np.linalg.norm(rad,axis=1)<r); cr=pli(t*freq*.5+1.1*dv+.5*np.sin(rad[:,0]*4),1.4); return m*(np.clip(.35+.65*dv,0,1)*cr*.17*k-.02*np.clip(dv,0,1)),m*np.clip(-dv,0,1)*.10*np.exp(-(t/.22)**2)
    def corps(s):
        J,c,n,I,sk=s.J,s.c,s.n,s.I,s.sk; sweat=c['type']=='sweat'; ax=lambda a,b:unit(J[b]-J[a])
        mtop=mat(n+'top',c['top'],rough=.9,tissu='molleton' if sweat else 'mesh'); mrib=mat(n+'rib',c['topd'],rough=.9,tissu='cotes'); mpan=mat(n+'pan',c['pants'],rough=.85 if sweat else .55,tissu='molleton' if sweat else 'satin'); h0=.045
        # ---------------- haut
        p,lo,h=grid((-3.4,-1.2,4.55),(3.4,1.35,9.2),h0); x,y,z=p[...,0],p[...,1],p[...,2]; wr=warp(p)
        def torse(g=0.):
            d=ell(p,(0,.02,7.40),(1.05+g,.62+g,1.0)); d=su(d,ell(p,(0,.0,6.35),(.71+g,.46+g,1.05)),.55); d=su(d,ell(p,(0,.05,5.55),(.77+g,.54+g,.70)),.45); d=su(d,cone(p,(-.93,.05,7.84),(.93,.05,7.84),.33+g*.4,.33+g*.4),.32)
            for sd in(-1,1): d=su(d,cone(p,(sd*.95,.08,7.98),(sd*.16,.13,8.62),.19,.27),.30); d=su(d,ell(p,(sd*.45,-.42,7.62),(.50,.26,.40)),.18)      # trapèzes, pectoraux
            return d
        g=.13 if sweat else .10; T=torse(g); hem=5.26 if sweat else 5.02
        if sweat: T=su(T,ell(p,(0,.03,5.82),(.92,.66,.44)),.3)                       # le bas du sweat blouse au-dessus de la bande
        else: th=np.arctan2(y,x); T=np.minimum(T,su(T,np.maximum(np.hypot(x/.93,(y-.03)/.68)-1.0-.045*np.sin(th*7+1.2)*ss1(6.1,5.0,z),np.abs(z-5.55)-.62)*.74,.35))
        arm=np.full_like(T,9.)
        for sd in(-1,1):
            S,E,W=J['s',sd],J['e',sd],J['w',sd]; u=unit(E-S)
            if sweat: a=su(cone(p,S,E,.40,.375),cone(p,E,W-u*.42,.385,.345),.1); a=su(a,ell(p,W-u*.40,(.36,.35,.33)),.15)
            else: a=cone(p,S,S+u*1.22,.40,.485)
            arm=np.minimum(arm,a)
        d=su(T,arm,.24)
        # plis : aisselles vers poitrine, taille, manches qui tombent au poignet
        side=np.abs(x); m=np.exp(-((side-1.0)/.33)**2-((z-7.35)/.55)**2); d=d-.115*m*pli(2.7*(z*.9+side*1.25)+wr); m=np.exp(-((z-(5.75 if sweat else 5.9))/.42)**2)*(.45+.35*ss1(.15,.8,side)); d=d-(.135 if sweat else .100)*m*pli(2.5*(z*1.5+np.where(x>0,1,-1)*x*.75+.35*y)+wr*1.3+.8); d=d-.060*np.exp(-((z-6.75)/.5)**2)*pli(1.9*(z+.9*x)+wr*1.6)
        for sd in(-1,1):
            S,E,W=J['s',sd],J['e',sd],J['w',sd]; u=unit(E-S); t=(p-np.float32(S))@np.float32(u); ma=(x*sd>1.0)
            if sweat: d=d-ma*(.095*np.exp(-((t-(L_BRAS+L_AV-.62))/.36)**2)*pli(5.0*t+wr*1.4+y*1.5)+.085*np.exp(-((t-L_BRAS)/.40)**2)*pli(3.9*t+1.8*y+wr)+.070*np.exp(-((t-.75)/.38)**2)*pli(2.9*t-1.6*y+wr))
            else: d=d-ma*.080*np.exp(-((t-.85)/.4)**2)*pli(3.3*t+1.7*y+wr)
        d=np.where(side<1.75,np.maximum(d,hem+(.26 if sweat else 0)-z),d)
        if not sweat:                                                              # ourlets creux : tissu fin, le bras et le short passent dedans
            cut=np.full_like(d,-9.); shell=z-5.6
            for sd in(-1,1): S,E=J['s',sd],J['e',sd]; u=unit(E-S); t=np.where((x*sd>.9)&(arm<T-.03),(p-np.float32(S))@np.float32(u),-9); cut=np.maximum(cut,t-1.12); shell=np.minimum(shell,.93-t)
            d=np.maximum(np.maximum(d,cut),-np.maximum(d+.105,shell))
            pl_=lambda y:8.40+.15*(y-.07)/.40                                           # plan du col : plus haut derrière
            d=su(d,smax(np.maximum((np.hypot(x/.50,(y-.07)/.48)-1)*.48,7.9-z),(z-pl_(y))*.93,.05),.16); d=np.where(np.hypot(x,y)<.95,smax(d,(z-pl_(y))*.93,.06),d)
            q=np.linspace(0,2*np.pi,65); ex,ey=.425*np.sin(q),.07-.40*np.cos(q); col_=np.c_[ex,ey,pl_(ey)-.005]; d=ss(d,np.maximum((np.hypot(x/.415,(y-.07)/.39)-1)*.40,7.95-z),.03)
        if sweat: pk=np.maximum(np.abs(x)-(.66-.26*(z-5.95)),np.abs(z-6.06)-.40); d=su(d,np.maximum(np.maximum(T-.045,pk),y+.1),.03); d=ss(d,ell(p,(0,.05,8.78),(.42,.40,.42)),.05)
        s.dtop=(d,lo,h); v,f=mesh(d,lo,h); o=obj(n+'top',v,f,mtop,I+4)
        Mm=[]
        for sd in(-1,1): S,E=J['s',sd],J['e',sd]; u=unit(E-S); Mm.append(((lambda C,S=S,u=u,sd=sd:(C[:,0]*sd>.7)&((C-S)@u>-.02)&(np.linalg.norm(C-S-np.outer((C-S)@u,u),axis=1)<.72)&(np.abs(C[:,0])>1.0+.25*(C[:,2]<7.2))),S,u,.42,.42))
        patron(o,v,f,[(lambda C:np.ones(len(C),bool),A(0,.03,0),A(0,0,1),1.08,.74)]+Mm); v=v.astype(float); pl=[]
        for sd in(-1,1): m=(v[:,0]*sd>1.0); a,b=s.plis_joint(v,J['e',sd],ax(('s',sd),('e',sd)),.75,-1); pl.append((('e',sd),a*m,b*m))
        s.lie(o,'top',pl if sweat else ())
        for sd in(-1,1):
            W=J['w',sd]; u=ax(('e',sd),('w',sd))
            if sweat: s.bague(W-u*.27,W+u*.02,(.255,.255),mrib,'cuff',I+5,('fore',sd),.045)
        if sweat:
            s.bague(A(0,.03,hem),A(0,.03,hem+.36),(.865,.625),mrib,'bas',I+5,'top',.06)
            hd=ell(p,(0,.36,8.36),(.80,.66,.40)); hd=su(hd,ell(p,(0,.72,8.02),(.60,.30,.62)),.35); hd=ss(hd,ell(p,(0,.03,8.86),(.55,.58,.52)),.10); hd=ss(hd,ell(p,(0,-.62,8.95),(.33,.5,.5)),.12); hd=hd-.035*pli(4.2*z+2.1*np.abs(x)+wr*1.2)*ss1(-.1,.4,y); s.lie(obj(n+'capuche',*(hm:=mesh(hd,lo,h)),mtop,I+5),'chest'); patron(s.skinned[-1]['o'],*hm,[(lambda C:np.ones(len(C),bool),A(0,.3,0),A(0,0,1),.8,.7)])
            mc=mat(n+'cord','#f1f8f3',rough=.8); P=[]
            for sd in(-1,1): xs=sd*np.array([.25,.27,.275,.28,.27]); zs=np.array([8.28,8.02,7.72,7.42,7.12]); P.append((np.c_[xs,[s.surf(a,b)-.035 for a,b in zip(xs,zs)],zs],np.array([.030,.030,.030,.030,.042])))
            s.lie(tubes(P,mc,n+'cord',I+5),'chest')
        else:
            R=col_+A(0,0,.012); s.lie(tubes([(R,.066)],mrib,n+'col',I+5),'chest')
            a=np.full_like(T,9.)
            for sd in(-1,1):
                S,E,W=J['s',sd],J['e',sd],J['w',sd]; u=unit(E-S); b=su(cone(p,S+u*.3,E,.29,.205),ell(p,S+u*.95+A(0,-.08,0),(.23,.23,.55)),.2); b=su(b,ell(p,S+u*1.0+A(0,.09,0),(.22,.21,.6)),.15); b=su(b,cone(p,E,W,.205,.140),.2); b=su(b,cone(p,E+u*.12,E+u*.75,.205,.165),.25); a=np.minimum(a,b)
            v,f=mesh(a,lo,h); s.lie(obj(n+'bras',v,f,s.mskin,I+1,np.tile(sk,(len(v),1))),'bras')
        for (img,cx,cz,w,hh) in c['decals']: s.decal(img,cx,cz,w,hh,I+4)
        # ---------------- bas
        p,lo,h=grid((-1.6,-1.2,.35),(1.6,1.25,6.1),h0); x,y,z=p[...,0],p[...,1],p[...,2]; wr=warp(p); bas=ell(p,(0,.05,5.62),(.80,.56,.60)); bas=su(bas,ell(p,(0,.23,5.28),(.67,.36,.48)),.25); L=np.full_like(x,9.); leg=np.full_like(x,9.)
        for sd in(-1,1):
            H,K,An=J['h',sd],J['k',sd],J['a',sd]
            b=su(cone(p,H+A(sd*.02,0,-.1),K,.45,.28),ell(p,(H+K)/2+A(sd*.04,-.13,.15),(.34,.33,.85)),.18); b=su(b,ell(p,(H+K)/2+A(0,.12,-.05),(.31,.28,.8)),.15); b=su(b,ell(p,K+A(0,-.07,.02),(.25,.25,.27)),.08); b=su(b,cone(p,K,An,.27,.165),.12); b=su(b,ell(p,K+(An-K)*.30+A(sd*.02,.13,0),(.27,.27,.56)),.14); leg=np.minimum(leg,b)
            if sweat: q=su(cone(p,H,K,.52,.365),cone(p,K,An+A(0,0,.62),.365,.29),.12); q=su(q,ell(p,An+A(0,0,.62),(.32,.335,.30)),.16)
            else: q=cone(p,H+A(sd*.03,.02,-.35),K+A(sd*.11,.04,.55),.52,.54)
            L=np.minimum(L,q)
        d=su(bas,L,.20 if sweat else .18); d=su(d,np.maximum(d-.0,0)+9,.01) if 0 else d; d=ss(d,cone(p,(0,0,2.),(0,0,4.6),.13,.05),.12) if sweat else d
        if sweat:
            d=d-.105*np.exp(-((z-1.15)/.40)**2)*pli(5.2*z+1.6*y+wr*1.5)-.095*ss1(.16,.45,np.abs(x))*np.exp(-((z-2.95)/.45)**2)*pli(3.5*z+1.9*np.abs(x)+wr*1.2)*(.4+.6*(y>-.1))-.085*np.exp(-((z-4.95)/.42)**2)*pli(2.6*(z*1.1+np.abs(x)*1.7)+wr)
            d=np.maximum(d,.78-z)
        else:
            th=np.arctan2(y,np.abs(x)-.5); d=d-.060*ss1(5.0,3.7,z)*np.sin(th*5+wr*1.4)-.095*np.exp(-((z-4.95)/.5)**2)*pli(2.6*(z*1.0+np.abs(x)*1.6)+wr); d=np.maximum(d,3.48-z); d=np.maximum(d,-np.maximum(d+.10,z-4.55))
        d=d+(.08 if sweat else .14)*ss1(hem-.15,hem+.2,z)                        # la taille du bas reste sous le haut
        s.dbas=(d,lo,h); v,f=mesh(d,lo,h); o=obj(n+'bas',v,f,mpan,I+6); patron(o,v,f,[((lambda C,sd=sd:C[:,0]*sd>=0),J['h',sd],J['k',sd]-J['h',sd],.5,.5) for sd in(-1,1)]); v=v.astype(float); pl=[]
        for sd in(-1,1): m=(v[:,0]*sd>0); a,b=s.plis_joint(v,J['k',sd],ax(('h',sd),('k',sd)),.8,1); pl.append((('k',sd),a*m,b*m)); a,_=s.plis_joint(v,J['h',sd]+A(0,0,-.05),A(0,0,-1),1.1,-1,11.,.8); pl.append((('h',sd),a*m,a*0))
        s.lie(o,'legs',pl)
        if sweat:
            mb=mat(n+'bande','#e9edf2',rough=.7)
            for sd in(-1,1):
                s.bague(A(sd*.52,.06,.50),A(sd*.52,.06,.86),(.225,.235),mat(n+'cheville',c['pants'],rough=.9,tissu='cotes'),'chev',I+6,('sh',sd),.05)
                zz=np.linspace(5.25,1.0,44); V=[]
                for q in zz: yy=np.interp(q,[.42,2.92,5.4],[-.03,-.17,-.12]); V+=[(sd*(s.ray(s.dbas,yy+o_,q)+.018),yy+o_,q) for o_ in(-.07,-.023,.023,.07)]
                o=obj(n+'bande',V,grid_faces(44,4),mb,I+7); s.lie(o,'legs')
        else:
            v,f=mesh(np.maximum(leg+.15*ss1(3.45,3.95,z),z-4.7),lo,h); s.lie(obj(n+'jambes',v,f,s.mskin,I+1,np.tile(sk,(len(v),1))),'legs')
            so=np.maximum(leg-.045-.03*np.exp(-((z-2.05)/.09)**2)-.022*np.exp(-((z-.72)/.22)**2)*pli(9*z+wr),np.maximum(z-2.12,-9)); v,f=mesh(so,lo,h); r=v.astype(float).copy()
            for sd in(-1,1): m=v[:,0]*sd>0; r[m,0]-=sd*.51; r[m,1]-=.03
            s.lie(obj(n+'chauss',v,f,mat(n+'chauss','#f4f6f8',rough=.9,tissu='cotes',k=.7),I+7,rest=r),'legs')
        s.pieds(); s.mains()
    def surf(s,x,z):
        d,lo,h=s.dtop; y=np.linspace(-1.15,.6,350); v=map_coordinates(d,[np.full(350,(x-lo[0])/h),(y-lo[1])/h,np.full(350,(z-lo[2])/h)],order=1); return float(y[int(np.argmax(v<0))])
    def ray(s,D,y,z):
        d,lo,h=D; sg=1; x=np.linspace(1.55,0,320); v=map_coordinates(d,[(x-lo[0])/h,np.full(320,(y-lo[1])/h),np.full(320,(z-lo[2])/h)],order=1); return float(x[int(np.argmax(v<0))])
    def bague(s,a,b,r,m,nm,idx,kind,ep):
        """bord-côte : anneau elliptique bombé, côtes dans le repère du membre"""
        a,b=np.array(a,float),np.array(b,float); u=unit(b-a); ex=unit(np.cross([0,1,0],u)); ey=np.cross(u,ex); N,M=9,64; V=[];R=[]; th=np.arange(M)/M*2*np.pi
        for i,t in enumerate(np.linspace(0,1,N)):
            k=ep*(1-(2*t-1)**4)-.02; c_=a+(b-a)*t; V.append(c_+np.outer(np.cos(th)*(r[0]+k),ex)+np.outer(np.sin(th)*(r[1]+k),ey)); R.append(np.c_[np.cos(th),np.sin(th),np.full(M,t)])
        s.lie(obj(s.n+nm,np.vstack(V),tube_faces(N,M)[:-2]+[tuple(range(M))[::-1],tuple(range((N-1)*M,N*M))] if 0 else tube_faces(N,M)[:-2],m,idx,rest=np.vstack(R)),kind)
    def decal(s,img,cx,cz,w,hh,idx):
        k=13; V=[];UV=[]
        for j in range(k):
            for i in range(k): X_=cx+(i/(k-1)-.5)*w; Z_=cz+(j/(k-1)-.5)*hh; V.append((X_,0,Z_)); UV.append((i/(k-1),j/(k-1)))
        V=np.array(V); Y=np.array([s.surf(a,b) for a,_,b in V]).reshape(k,k); Y=np.minimum(Y,Y.mean()+.05); V[:,1]=Y.ravel()-.028; m=mat(s.n+'dec',rough=.6); nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Alpha'])
        o=obj(s.n+'dec',V,grid_faces(k,k),m,idx); uv=o.data.uv_layers.new(name='u')
        for l in o.data.loops: uv.data[l.index].uv=UV[l.vertex_index]
        s.lie(o,'chest')
    def pieds(s):
        c,n,I=s.c,s.n,s.I; cr=c['type']!='sweat'
        for sd in(-1,1):
            p,lo,h=grid((-.55,-1.35,-.5),(.55,.62,.62),.03); x,y,z=p[...,0],p[...,1],p[...,2]; q=np.stack([x-sd*.05*ss1(0,-1.2,y),y,z],-1)
            u=su(ell(q,(0,.20,-.10),(.25,.34,.34)),ell(q,(0,-.58,-.235),(.275,.56,.19)),.28); u=su(u,cone(q,(0,.14,.05),(0,.12,.36 if not cr else .26),.25,.225),.12); u=su(u,ell(q,(sd*-.05,-.25,-.08),(.20,.40,.20)),.12); u=np.maximum(u,-.33-z); u=ss(u,cone(q,(0,.10,.30),(0,.10,.7),.17,.2),.04)
            w=np.maximum(su(ell(q,(0,.20,-.3),(.285,.375,.5)),ell(q,(0,-.58,-.3),(.305,.60,.5)),.22),np.abs(z+(.345 if cr else .325))-(.045 if cr else .085)); w=np.where(True,w,w)
            P=[obj(n+'shoe',*mesh(u,lo,h),mat(n+'shoe',c['shoe'],rough=.32,spec=.6),I+8),obj(n+'sole',*mesh(w,lo,h),mat(n+'sole',c['sole'],rough=.6),I+9)]
            dd=map_coordinates; sx=lambda yy,zz,sg:float(np.linspace(.54,0,150)[int(np.argmax(map_coordinates(u,[((sg*np.linspace(.54,0,150))-lo[0])/h,np.full(150,(yy-lo[1])/h),np.full(150,(zz-lo[2])/h)],order=1)<0))])*sg
            Ln=[]
            for sg in(-1,1): yy=np.linspace(.36,-.62,12); zz=-.20+.20*np.sin(np.linspace(0,1,12)*np.pi*.95)*(1-np.linspace(0,1,12)*.5); Ln.append((np.c_[[sx(a,b,sg)+sg*.004 for a,b in zip(yy,zz)],yy,zz],.024*np.sin(np.linspace(.12,.97,12)*np.pi)**.5))
            P.append(tubes(Ln,mat(n+'trait',c['sw'],rough=.5),n+'trait',I+9,6,(1,0,0)))
            top=lambda xx,yy:float(np.linspace(.6,-.4,200)[int(np.argmax(map_coordinates(u,[np.full(200,(xx-lo[0])/h),np.full(200,(yy-lo[1])/h),(np.linspace(.6,-.4,200)-lo[2])/h],order=1)<0))])
            La=[]
            for k in range(5): yy=-.62+k*.105; xs=np.linspace(-.13,.13,7); La.append((np.c_[xs,yy+.03*np.abs(xs)/.13,[top(a,yy)+.008 for a in xs]],.020))
            P.append(tubes(La,mat(n+'lacets',c.get('lacets','#ffffff'),rough=.8),n+'lacets',I+9,6,(0,0,1)))
            if cr:                                                                    # vrais crampons
                St=[(np.array([(a+sd*.05*(b<0),b,-.36),(a+sd*.05*(b<0),b,-.42),(a+sd*.05*(b<0),b,-.50)]),np.array([.062,.052,.036])) for a,b in((-.17,.36),(.17,.36),(-.19,-.32),(.19,-.32),(-.20,-.62),(.20,-.62),(-.12,-.92),(.12,-.92))]; P.append(tubes(St,mat(n+'cramp','#dfe5ee',rough=.3),n+'cramp',I+9,8,(1,0,0)))
            s.foot[sd]=[(o,getv(o).astype(float)) for o in P]
        s.sol=.50 if cr else .415                                                    # hauteur cheville -> sol
    def mains(s):
        for sd in(-1,1):
            for pose in('ouverte','poing','relax')+(('demi',) if s.c.get('bras')=='v2' else ()):          # demi : à moitié ouverte (trot, joueurs détendus)
                if pose=='relax': v,f,co=mains_repos.main(sd,s.sk); s.hand[sd].append((pose,obj(s.n+'main',v,f,s.mskin,s.I+1,co))); continue          # main au repos corrigée le 24/12, commune à tous : mains_repos.py
                pg=pose=='poing'; p,lo,h=grid((-.5,-.55,-1.15),(.5,.45,.25),.019 if pg or pose=='demi' else .026)
                d=su(cone(p,(0,0,.15),(0,0,-.12),.135,.15),box(p,(0,.01,-.31),(.225,.095,.21),.090) if pg else box(p,(0,0,-.34),(.235,.105,.25),.095),.12); doigts=[]; d=su(d,ell(p,(-sd*.16,-.05,-.28),(.11,.10,.18)),.07)
                for i,(fx,Lf,sp) in enumerate(zip((-.172,-.058,.058,.172),(.345,.385,.365,.29) if sd>0 else (.29,.365,.385,.345),(-.05,-.012,.02,.06))):
                    a=A(fx,-.0,-.55)
                    if pg:
                        fx=fx*1.06; a=A(fx,.012,-.515); ct=(1-abs(i-1.5 if sd<0 else i-1.5)*.10); b=a+.205*ct*A(0,-.52,-.85); e=b+.165*ct*A(0,-.97,.22); f_=e+.14*A(0,.10,.99)
                    elif pose=='demi': k_=.80+.16*i; b=a+Lf*.46*A(sp*1.5,-.26*k_,-.95); e=b+Lf*.34*A(sp*1.0,-.62*k_,-.76); f_=e+Lf*.26*A(sp*.4,-.88*k_,-.46)
                    elif pose=='relax': k_=.75+.12*i; b=a+Lf*.46*A(sp,-.42*k_,-.90); e=b+Lf*.34*A(sp*.5,-.80*k_,-.62); f_=e+Lf*.26*A(0,-.95*k_,-.25)
                    else: b=a+Lf*.46*A(sp*2.2,-.10,-1); e=b+Lf*.34*A(sp*2.2,-.18,-.97); f_=e+Lf*.26*A(sp*2,-.28,-.95)
                    g=su(su(cone(p,a,b,.069 if pg else .066,.064 if pg else .062),cone(p,b,e,.062,.058 if pg else .056),.015),cone(p,e,f_,.056,.045),.015); doigts.append(g); d=su(d,g,.028) if not(pg or pose=='demi') else d
                if pg or pose=='demi':
                    m_=doigts[0]
                    for g in doigts[1:]: m_=su(m_,g,.004)
                    d=su(d,m_,.022)
                a=A(-sd*.17,-.04,-.20)
                if pg: b=A(-sd*.255,-.19,-.40); e=A(-sd*.055,-.335,-.535)
                elif pose in('relax','demi'): b=A(-sd*.29,-.15,-.42); e=A(-sd*.27,-.22,-.66)
                else: b=A(-sd*.35,-.09,-.38); e=A(-sd*.46,-.13,-.60)
                po=su(cone(p,a,b,.085,.070),cone(p,b,e,.068,.052 if not pg else .056),.02); d=su(d,po,.05 if not pg else .014); v,f=mesh(d,lo,h); co=np.tile(s.sk,(len(v),1))
                if pose=='demi': ix=((v-lo)/h).T; Q=np.sort(np.stack([map_coordinates(g,ix,order=1) for g in doigts]),0); pli=ss1(.026,.005,Q[1]-Q[0])*ss1(.05,.012,Q[0])*ss1(-.52,-.60,v[:,2]); co=np.c_[co*(1-.62*pli)[:,None],1-ss1(.3,.8,pli)]
                if pg:
                    ix=((v-lo)/h).T; Q=np.sort(np.stack([map_coordinates(g,ix,order=1) for g in doigts]+[map_coordinates(cone(p,b,e,.068,.056),ix,order=1)]),0); pli=ss1(.034,.006,Q[1]-Q[0])*ss1(.05,.012,Q[0]); X_=v[:,0]; dos=np.max([ss1(.024,.007,np.abs(X_-m)) for m in(-.122,0.,.122)],axis=0)*ss1(-.37,-.50,v[:,2])*(v[:,1]>.02); co=np.c_[co*(1-np.maximum(.72*pli,.62*dos))[:,None],1-ss1(.25,.75,np.maximum(pli,.9*dos))]          # alpha = trait d'encre entre les doigts
                s.hand[-sd].append((pose,obj(s.n+'main',v,f,s.mskin,s.I+1,co)))          # 25/12 : gauche et droite remises du bon côté. La main dessinée ici pour sd va sur l'autre bras ; forme inchangée
    def yeux_camera(s,cam):
        """angle de vue de la tête -> correction de profil, progressive (rien de face ni de trois quarts)"""
        F=s.face
        if not hasattr(F,'paup') or F.paup.dM is None: return
        l=np.linalg.inv(np.array(s.HD))@np.r_[cam,1.]; k=float(ss1(.92,1.38,math.atan2(abs(l[0]),-l[1])))
        if abs(k-F.paup.k)>1e-3: F.paup.k=k; F.local=F.local0+F.paup.deplace(F.E); m=F.head.matrix_world.copy(); s.peau_tete(); F.head.matrix_world=m; F.suite()          # garde l'échelle des persos plus grands ou plus petits
    def expr(s,nom): return s.face.expr(nom)
    def passage(s,a,b,k):
        """d'une expression à l'autre : noms (« neutre », « enerve »…) ou dicts ; k de 0 à 1, adouci"""
        a,b=s.expr(a),s.expr(b); k=float(ss1(0,1,k)); return {q:a.get(q,0)*(1-k)+b.get(q,0)*k for q in set(a)|set(b)}
    def tout(s): return s.face.parts+[q['o'] for q in s.skinned]+[o for sd in(-1,1) for o,_ in s.foot[sd]]+[o for sd in(-1,1) for _,o in s.hand[sd]]
    def visible(s,on):
        for o in s.tout(): o.hide_render=not on
        for sd in(-1,1):
            for nm,o in s.hand[sd]: o.hide_render=not on or nm!=getattr(s,'main_',{}).get('l' if sd<0 else 'r',nm)
        for o in s.face.blanc.values(): o.hide_render=not(on and getattr(s.face,'montre_blanc',False))
        s.on=on
    # ---------------- pose
    def coudre(s,q):
        """la bande blanche reste cousue sur le jogging, même genou plié"""
        V,b=s.bas_; v0,v=b['v'],q['v']
        def nor(X):
            if 'F' not in b: me=b['o'].data; ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); b['F']=ix.reshape(-1,4)
            F=b['F']; fn=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]); N=np.stack([np.bincount(F.ravel(),np.repeat(fn[:,k],4),len(X)) for k in range(3)],1); return N/(np.linalg.norm(N,axis=1)[:,None]+1e-9)
        if 'couture' not in q:
            from scipy.spatial import cKDTree
            d,i=cKDTree(v0).query(v,k=6); w=1/(d+.01)**2; w/=w.sum(1)[:,None]; n=nor(v0); q['couture']=(i,w,np.clip(((v-(v0[i]*w[...,None]).sum(1))*(n[i]*w[...,None]).sum(1)).sum(1),.012,.035),v-(v0[i]*w[...,None]).sum(1))
        i,w,e,_=q['couture']; n=nor(V); return (V[i]*w[...,None]).sum(1)+unit_(( n[i]*w[...,None]).sum(1))*e[:,None]
    def par_dessus(s,q,out):
        """le bas du haut (maillot, sweat) reste posé sur le short / jogging, jamais dedans"""
        from scipy.spatial import cKDTree
        V,b=s.bas_; v=q['v']; V0=out.copy()
        if 'haut_' not in b: b['haut_']=np.where(b['v'][:,2]>4.0)[0]; me=b['o'].data; ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); b['F']=ix.reshape(-1,4)
        if 'our_' not in q: q['our_']=np.where((v[:,2]<6.0)&(np.abs(v[:,0])<1.15))[0]; r=v-A(0,.03,0); r[:,2]=0; ext=(q['n']*r).sum(1)>-.02; q['mg_']=np.where(ext,.13,.035)*s.c.get('marge',1.) if s.c['type']!='sweat' else np.full(len(v),.05); q['pd_']=ss1(6.0,5.75,v[:,2])
        o,F=q['our_'],b['F']; fn=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); N=np.stack([np.bincount(F.ravel(),np.repeat(fn[:,k],4),len(V)) for k in range(3)],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; h=b['haut_']; T=cKDTree(V[h]); G=s.lisse.get(q['o'].name); PM=np.array(s.B['pelvis']); c0=PM[:3,:3]@A(0,.03,5.5)+PM[:3,3]; ax_=PM[:3,:3]@A(0,0,1)
        for tour in range(5):
            d,i=T.query(out[o],k=60); nl=N[h[i]].mean(1); i=i[:,:4]; n=N[h[i]].mean(1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; e=((out[o]-V[h[i]].mean(1))*n).sum(1); w=out[o]-c0; w-=np.outer(w@ax_,ax_); w/=np.linalg.norm(w,axis=1)[:,None]+1e-9; w=.60*w+.60*nl; w/=np.linalg.norm(w,axis=1)[:,None]+1e-9; pen=np.where(d[:,0]<.75,np.clip(q['mg_'][o]-e,0,.55),0)*q['pd_'][o]/np.clip((n*w).sum(1),.45,1); D=np.zeros_like(out); D[o]=w*np.minimum(pen,.40)[:,None]
            if tour<4 and G is not None:
                for _ in range(26): D=.4*D+.6*(G@D)
                D*=1.12
            out=out+D
        if G is not None:                                                          # repasse l'ourlet : pas de pointe
            w_=(q['pd_']*(np.abs(v[:,0])<1.15)*ss1(5.75,5.25,v[:,2]))[:,None]; base=out-V0; S_=base
            sw=s.c['type']=='sweat'
            for _ in range(60 if sw else 10): S_=.35*S_+.65*(G@S_)
            out=out+w_*(S_-base)*(1. if sw else .55)
        return out
    def souple(s,q):
        """zones de tissu qui suivent avec un retard : [(nom du retard, poids par sommet)]"""
        if 'souple' in q: return q['souple']
        v=q['v']; x,y,z=v.T; n=q['o'].name[len(s.n):].split('.')[0]; L=[]; sw=s.c['type']=='sweat'; J=s.J
        if n=='capuche': L=[('capuche',ss1(.05,1.0,y))]
        if 'bidon_' in q: L=[('bidon',q['bidon_'])]
        if n in('cordon','sifflet'): L=[('cord',ss1(8.0,6.9,z)*.6)]
        if n=='cord': L=[('cord',ss1(8.2,7.15,z))]
        if n=='top':
            L=list(L); u=lambda sd:unit(J['e',sd]-J['s',sd]); bras=np.zeros(len(v))
            for sd in(-1,1):
                t=(v-J['s',sd])@u(sd); a=(x*sd>1.0)*ss1(.0,.3,t) if 'tissu_' not in q else q['tissu_'][2][sd]*ss1(.0,.3,t); bras=np.maximum(bras,a); L.append((('manche',sd),a*(ss1(.35,1.15,t)*(.25 if s.c.get('bras')=='v2' else 1.) if not sw else np.exp(-((t-(L_BRAS+.35))/.55)**2)*.6)))
            if not sw: L.append(('ourlet',ss1(6.5,5.05,z)*(1-bras)))
        if n=='bas' and q['kind']=='legs':
            for sd in(-1,1): m=ss1(-.02,.10,x*sd); L.append((('jambe',sd),m*(ss1(4.9,3.5,z) if not sw else np.exp(-((z-1.75)/.7)**2)*.7)))
        q['souple']=L; return L
    def coudes(s,q,v,out,Mx,bend):
        """coude rond même bras plié à fond : autour du coude, la peau TOURNE (rayon gardé) au lieu d'être moyennée entre les deux os (ce qui l'aplatissait)"""
        for sd in(-1,1):
            if ('up',sd) not in q['B'] or ('fore',sd) not in q['B'] or bend['e',sd]<.02: continue
            a,b=q['B'].index(('up',sd)),q['B'].index(('fore',sd)); wu,wf=q['W'][:,a],q['W'][:,b]; m=np.where((wu>1e-4)&(wf>1e-4))[0]
            if not len(m): continue
            U,F_=Mx['up',sd],Mx['fore',sd]; E=J_=s.J['e',sd]; E=U[:3,:3]@J_+U[:3,3]; R=F_[:3,:3]@U[:3,:3].T; th=math.acos(np.clip((np.trace(R)-1)/2,-1,1)); ax=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])
            if np.linalg.norm(ax)<1e-5: continue
            ax=unit(ax); w=wu[m]+wf[m]; f=wf[m]/w; X=v[m]; p=X@U[:3,:3].T+U[:3,3]-E
            # pointe du coude : l'os ressort un peu derrière quand le bras se plie
            u=unit(s.J['e',sd]-s.J['s',sd]); d=X-J_; t=d@u; rad=d-np.outer(t,u); n=rad/np.maximum(np.linalg.norm(rad,axis=1),1e-6)[:,None]; dehors=unit(np.cross(U[:3,:3]@u,ax)); no=n@U[:3,:3].T; k=np.clip(no@dehors,0,1)**2*np.exp(-(t/.20)**2)*min(1.,bend['e',sd])*(.050 if q['kind']=='bras' else 0.); p=p+no*k[:,None]
            c,s_=np.cos(f*th)[:,None],np.sin(f*th)[:,None]; r=p*c+np.cross(ax,p)*s_+np.outer(p@ax,ax)*(1-c)+E
            X4=np.c_[X,np.ones(len(m))]; out[m]+=w[:,None]*r-wu[m][:,None]*(X4@U.T)[:,:3]-wf[m][:,None]*(X4@F_.T)[:,:3]
        return out
    def pose(s,P,peau=True):
        J=s.J; R=lambda e:(Matrix.Rotation(e[2],4,'Z')@Matrix.Rotation(e[0],4,'X')@Matrix.Rotation(e[1],4,'Y')); Tr=Matrix.Translation; V3=lambda M,v:np.array(M@Vector(v)); D3=lambda M,v:np.array(M.to_3x3()@Vector(v))
        root=Tr(P.get('loc',(0,0,0)))@Matrix.Rotation(P.get('yaw',0),4,'Z'); G=root@Tr(J['pelvis']+np.array(P.get('hip',(0,0,0)),float))@R(P.get('hipr',(0,0,0))); B={'pelvis':G@Tr(-J['pelvis'])}
        ch=np.array(P.get('chest',(0,0,0)),float); C1=G@Tr(J['taille']-J['pelvis'])@R(ch*.45); B['belly']=C1@Tr(-J['taille']); C=C1@Tr(J['chest']-J['taille'])@R(ch*.55); B['chest']=C@Tr(-J['chest'])
        hd=np.array(P.get('head',(0,0,0)),float); N=B['chest']@Tr(J['neck'])@R(hd*.4); B['neck']=N@Tr(-J['neck']); HD=N@Tr(J['head']-J['neck'])@R(hd*.6)@Tr((0,-.075,.62))@Matrix.Scale(HS,4); s.HD=HD
        def ik(a,t,l1,l2,pole):
            a,t=np.array(a),np.array(t); d=t-a; L=np.linalg.norm(d); L2=min(L,(l1+l2)*.9985); u=d/max(L,1e-6); t=a+u*L2; x=(l1*l1-l2*l2+L2*L2)/(2*L2); y=math.sqrt(max(0,l1*l1-x*x)); q=unit(np.array(pole)-u*np.dot(pole,u)); return a+u*x+q*y,t
        def bone(a0,b0,a,b,s0,s1):
            def fr(a,b,q): z=unit(b-a); x=unit(np.array(q,float)-z*np.dot(q,z)); M=np.eye(4); M[:3,0]=x; M[:3,1]=np.cross(z,x); M[:3,2]=z; M[:3,3]=a; return M
            return Matrix((fr(a,b,s1)@np.linalg.inv(fr(a0,b0,s0))).tolist())
        def charniere(a,b,c,pole):
            """sens « devant » du deuxième os (avant-bras, tibia), déduit du premier par la charnière : sans ça, articulation pliée à fond, le deuxième os se retournait d'un demi-tour et écrasait le coude"""
            z,z2=unit(b-a),unit(c-b); q=-np.array(pole,float); x=unit(q-z*np.dot(q,z)); y=np.cross(z,x); x2=np.cross(y,z2); return x2 if np.linalg.norm(x2)>1e-3 else q
        bend={}; s.world={}
        for sd in(-1,1):
            k='l' if sd<0 else 'r'; tgt=np.array(P.get('hand'+k,(sd*.42,-.12,-3.18)),float); el=ss1(-.6,2.6,tgt[2])*.42; S=V3(B['chest'],J['s',sd]+A(-sd*el*.25,0,el+P.get('epaules',0.))); T=V3(B['chest'],J['s',sd]+tgt); pole=D3(C,P.get('elb'+k,(sd*.35,1,-.2))); E,W=ik(S,T,L_BRAS,L_AV,pole)
            B['up',sd]=bone(J['s',sd],J['e',sd],S,E,(0,-1,0),-pole); B['fore',sd]=bone(J['e',sd],J['w',sd],E,W,(0,-1,0),charniere(S,E,W,pole)); bend['e',sd]=1-np.dot(unit(E-S),unit(W-E))
            z=-unit(W-E); z=unit(z*.55-D3(C,P['handd'+k])) if 'handd'+k in P else z; y=-(np.asarray(P['paume'+k],float) if 'paume'+k in P else D3(C,P.get('handx'+k,(-sd*.9,.30,0) if P.get('main'+k,'relax')=='relax' else (-sd*.9,-.45,0)))); y=unit(y-z*np.dot(y,z)); M=np.eye(4); M[:3,0]=np.cross(y,z); M[:3,1]=y; M[:3,2]=z; M[:3,3]=W
            for nm,o in s.hand[sd]: o.matrix_world=Matrix(M.tolist()); o.hide_render=(nm!=P.get('main'+k,'relax')) or not getattr(s,'on',True); s.main_=dict(getattr(s,'main_',{}),**{k:P.get('main'+k,'relax')})
            H=V3(B['pelvis'],J['h',sd]); f=P.get('foot'+k,(sd*.55,.06,0,0,sd*.16)); Fr=Matrix.Rotation(f[4],4,'Z')@Matrix.Rotation(f[3],4,'X'); An=V3(root,(f[0],f[1],f[2]+s.sol)); pk=D3(root,P.get('knee'+k,(sd*.18+math.sin(f[4])*.8,-1,0))); K,An=ik(H,An,L_CUI,L_TIB,pk)
            B['th',sd]=bone(J['h',sd],J['k',sd],H,K,(0,-1,0),pk); B['sh',sd]=bone(J['k',sd],J['a',sd],K,An,(0,-1,0),charniere(H,K,An,-np.asarray(pk,float))); bend['k',sd]=1-np.dot(unit(K-H),unit(An-K)); up=D3(G,(0,0,-1)); bend['h',sd]=max(0,1-np.dot(up,unit(K-H)))
            FM=Tr(An)@root.to_3x3().to_4x4()@Fr; te=P.get('toe'+k,0.)
            for o,v in s.foot[sd]:
                q=v
                if te: w=ss1(-.42,-.62,v[:,1])[:,None]; a=te*w[:,0]; yy,zz=v[:,1]+.50,v[:,2]+.33; q=np.c_[v[:,0],-.50+yy*np.cos(a)+zz*np.sin(a),-.33-yy*np.sin(a)+zz*np.cos(a)]
                if peau and (te or getattr(s,'toe',{}).get(sd)): setv(o,q)
                o.matrix_world=FM
            s.toe=getattr(s,'toe',{}); s.toe[sd]=te; s.world['a',sd]=An; s.world['k',sd]=K; s.world['h',sd]=H; s.world['f',sd]=np.array(FM)
        if s.c.get('bras')=='v2' and not hasattr(s,'bras_'): s.bras_=1; bras.preparer(s)
        s.B=B; Mx={b:np.array(m) for b,m in B.items()}; lag=P.get('lag') or {}
        if not peau: return
        for q in sorted(s.skinned,key=lambda q:q['kind']=='top'):
            v=q['v']
            for j,cr,tn in q['plis']: b=min(bend[j],1.5); v=v+q['n']*((cr*min(b*1.5,1.0)+tn*min(b,1.))[:,None])
            if q['kind']=='cou': pass
            Ms=np.stack([Mx[b] for b in q['B']]); out=np.einsum('nb,bij,nj->ni',q['W'],Ms[:,:3,:3],v,optimize=True)+q['W']@Ms[:,:3,3]; out=s.coudes(q,v,out,Mx,bend)
            if s.c.get('bras')=='v2': out=bras.poser(s,q,out,Mx)
            if lag:
                for k_,w_ in s.souple(q): out=out+w_[:,None]*np.asarray(lag[k_]) if k_ in lag else out
            if q['kind']=='legs' and q['o'].name.split('.')[0]==s.n+'bas': s.bas_=(out,q)
            if 'bande' in q['o'].name and hasattr(s,'bas_'): out=s.coudre(q)
            if q['kind']=='top' and hasattr(s,'bas_'): out=s.par_dessus(q,out)
            if 'tissu_' in q and s.c['type']!='sweat' and q['o'].name.split('.')[0].endswith('top'): out=bras.doubler(s,q,out)
            setv(q['o'],out)
        if s.c.get('bras')=='v2': bras.fin(s)
        s.face.pose(P.get('face',{}))
        for o in s.face.parts: o.matrix_world=HD
        if 'cheveux' in lag:                                                       # cheveux : léger retard sur la tête
            d=np.linalg.inv(np.array(HD)[:3,:3])@np.asarray(lag['cheveux'])
            for o in s.face.parts:
                if 'curls' in o.name:                                                # pointes des boucles seulement ; tresses plaquées, courts, casquette, voile : fixes
                    if not hasattr(s,'chv'): v=getv(o).astype(float); s.chv=(v,ss1(1.22,1.60,np.linalg.norm(v-A(0,.05,0),axis=1)))
                    setv(o,s.chv[0]+s.chv[1][:,None]*d)
        if 'longueurs' in lag:                                                     # locks, nuque du mulet : les pointes suivent avec un retard, sans rentrer dans le crâne
            d=np.linalg.inv(np.array(HD)[:3,:3])@(np.asarray(lag['longueurs'])*A(1,1,.35))*s.c.get('souplesse',1.)          # peu de haut en bas : pas de rebond
            for o in s.face.parts:
                if not any(o.name.split('.')[0].endswith(k) for k in s.c['longueurs']): continue
                s.lg_=getattr(s,'lg_',{})
                if o.name not in s.lg_: v=getv(o).astype(float); s.lg_[o.name]=(v,ss1(.20,-1.05,v[:,2])**1.2 if 'racine' not in s.c else ss1(*s.c['racine'][1],np.linalg.norm(v-A(*s.c['racine'][0]),axis=1))*ss1(1.15,1.45,np.linalg.norm(v-A(0,.05,0),axis=1)),np.linalg.norm((v-A(0,.06,.12))/A(1.,1.06,1.05),axis=1))
                v,w,r0=s.lg_[o.name]; q=v+w[:,None]*d; c0=A(0,.06,.12); R0=A(1.,1.06,1.05); e=(q-c0)/R0; r1=np.linalg.norm(e,axis=1); m=(r1<np.minimum(r0,1.03))&(q[:,2]>-.55); q[m]=c0+e[m]*(np.minimum(r0,1.03)/np.maximum(r1,1e-6))[m][:,None]*R0; setv(o,q)
        s.H0=np.array(HD); s.Mx_=(Mx['neck'],Mx['chest']); s.peau_tete()
        if hasattr(s.face,'paup'): s.face.suite()
    def peau_tete(s):
        F=s.face; H4=s.H0; Mx=dict(zip(('neck','chest'),s.Mx_)); a=F.local@H4[:3,:3].T+H4[:3,3]; b,c_=[F.rest@Mx[k][:3,:3].T+Mx[k][:3,3] for k in('neck','chest')]; F.head.matrix_world=Matrix.Identity(4)
        setv(F.head,a*F.wt[:,None]+b*(1-F.wt-F.wc)[:,None]+c_*F.wc[:,None])                                   # tête et cou : une seule peau
import os; ICI_=os.path.dirname(os.path.abspath(__file__))
MEHDI=dict(id=1,name='mehdi',yeux='mehdi',skin='#bd8354',lip='#a4523c',hc='#2a1a10',hair='boucles',beard='bouc',type='sweat',top='#16803c',topd='#0d4d25',pants='#1f2937',shoe='#dc2626',sole='#f8fafc',sw='#ffffff',cou=.292,coup=.345,decals=[(ICI_+'/logo_blanc.png',.42,7.42,.34,.36)])
RAYAN=dict(id=2,name='rayan',yeux='rayan',blush=.1,skin='#5a321d',lip='#6d2f22',hc='#120d0b',hair='tresses',type='maillot',top='#ff7a1a',topd='#b34700',pants='#141a2b',shoe='#f59e0b',sole='#111827',sw='#111827',lacets='#111827',cou=.335,coup=.362,machoire=dict(ang=-.99,gw=.855,gz=-.73,cw=.39,cz=-1.20,k=.06,ment=.27),decals=[(ICI_+'/n1.png',0,7.0,.62,.86)])
