import bpy,numpy as np,math
from mathutils import Matrix,Vector
from sdf import *
rng=np.random.default_rng(5)
def lin(h):
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def mat(name,col=None,rough=.6,emit=0,vcol=False,spec=.3,noise=0,metal=0,img=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    if col is not None: b.inputs['Base Color'].default_value=(*lin(col),1)
    b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Metallic'].default_value=metal
    if vcol:
        a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value=(*lin(col),1); b.inputs['Emission Strength'].default_value=emit
    if noise:
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise; u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.25; u.inputs['Distance'].default_value=.05
        co=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'],t.inputs['Vector']); nt.links.new(t.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def obj(name,v,f,m,idx=1,col=None,coll=None):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(),[],np.asarray(f).tolist()); me.shade_smooth(); me.materials.append(m)
    if col is not None:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((len(v),4),np.float32); c[:,:3]=col; a.data.foreach_set('color',c.ravel())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.pass_index=idx; return o
def tube(paths,r,m,name,idx,res=3):
    """paths : liste de (pts Nx3, rayons N ou float)"""
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; c.use_fill_caps=True
    for pts,rad in paths:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); rad=np.broadcast_to(rad,len(pts))
        for p,q,w in zip(s.points,pts,rad): p.co=(*q,1); p.radius=w
        s.use_smooth=True
    c.materials.append(m); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); o.pass_index=idx; return o

# ---------------- tête (repère local : centre du crâne, face vers -Y) ----------------
def head_sdf(p):
    d=ell(p,(0,.06,.12),(.95,1.02,1.03)); d=su(d,ell(p,(0,-.10,-.58),(.66,.72,.70)),.45)
    d=su(d,ell(p,(.42,-.52,-.32),(.32,.3,.3)),.25); d=su(d,ell(p,(-.42,-.52,-.32),(.32,.3,.3)),.25)      # pommettes
    d=su(d,ell(p,(0,-.62,.22),(.62,.26,.13)),.22)                                                        # arcade
    for s in (-1,1): d=ss(d,ell(p,(s*.36,-1.02,-.02),(.2,.13,.17)),.12)                                     # orbites
    return d
def surf(x,z,sd=head_sdf):
    y=np.linspace(-1.6,0,400,dtype=np.float32); P=np.stack([np.full(400,x),y,np.full(400,z)],-1).astype(np.float32); d=sd(P); i=int(np.argmax(d<0)); return float(y[i])
def on(x,z,off=0): return (x,surf(x,z)-off,z)
class Char:
    def __init__(s,cfg):
        s.c=cfg; s.id=cfg['id']; I=s.id*10; s.rig={}; s.skinned=[]; s.head=[]; s.hand={1:[],-1:[]}; s.foot={1:[],-1:[]}
        n=cfg['name']; sk=lin(cfg['skin']); hc=lin(cfg['hc'])
        s.mskin=mat(n+'skin',vcol=True,rough=.5,spec=.35); s.mink=mat(n+'ink','#120c09',rough=.12,spec=.8); s.mhair=mat(n+'hair',cfg['hc'],rough=.45,spec=.5)
        mtop=mat(n+'top',cfg['top'],rough=.85,noise=9); mdark=mat(n+'topd',cfg['topd'],rough=.85); mpan=mat(n+'pan',cfg['pants'],rough=.8,noise=7)
        # -- tête
        p,lo,h=grid((-1.35,-1.45,-1.5),(1.35,1.35,1.4),.032); d=head_sdf(p)
        for sd in (-1,1):
            e=ell(p,(sd*.99,.08,-.05),(.13,.24,.32)); e=ss(e,ell(p,(sd*1.1,.02,-.03),(.09,.15,.2)),.05); d=su(d,e,.08)
        no=su(cone(p,(0.02,-1.0,-.12),(-.05,-1.15,-.40),.06,.11),ell(p,(.07,-1.08,-.43),(.12,.1,.075)),.07); no=su(no,ell(p,(-.12,-1.05,-.43),(.08,.09,.065)),.05); d=su(d,no,.07)
        d=su(d,ell(p,(0,-.74,-.985),(.2,.12,.12)),.14)
        d=ss(d,cone(p,on(-.2,-.735,.03),on(.2,-.735,.03),.022,.022),.03)
        d=su(d,ell(p,(0,surf(0,-.80)+.0,-.80),(.17,.065,.05)),.03); d=su(d,ell(p,(0,surf(0,-.68)+.02,-.68),(.16,.055,.036)),.03)
        v,f=mesh(d,lo,h); x,y,z=v.T; col=np.tile(sk,(len(v),1))
        def mix(m,c): m=np.clip(m,0,1)[:,None]; col[:]=col*(1-m)+np.asarray(c)*m
        ss1=lambda e0,e1,t: np.clip((t-e0)/(e1-e0),0,1)**2*(3-2*np.clip((t-e0)/(e1-e0),0,1))
        front=ss1(-.1,-.5,y)
        mix(cfg.get('blush',.3)*front*(np.exp(-((np.abs(x)-.5)**2/.05+(z+.33)**2/.04))),lin('#c2452d'))         # joues chaudes
        mix(1.3*cfg.get('blush',.3)*np.exp(-((x/.15)**2+((z+.48)/.12)**2))*(y<-1.0),lin('#a8452f'))
        lip=np.exp(-((x/.17)**4+((z+.76)/.085)**2))*(y<-.7); mix(lip*.75,lin(cfg['lip']))
        # cheveux : dégradé peint sur le crâne
        top=ss1(-.02,.42,z+.18*np.maximum(y,0)-.0); fr=ss1(-.95,-.6,y+ .55*(z-.72)); line=np.where(y<-.3,ss1(.60,.66,z+.10*(np.abs(x)>.55)),1)
        side=ss1(-.25,.35,z)*ss1(-.55,-.42,y); mix(np.maximum(line*(z>.45),side*.95),hc*.8)
        s.beard=cfg.get('beard')
        if s.beard:
            goat=ss1(1.15,.85,((x/.27)**2+((z+1.0)/.19)**2))*(y<-.35); soul=ss1(1.2,.8,(x/.07)**2+((z+.86)/.07)**2)*(y<-.5); mix(np.maximum(goat,soul)*.95,hc*.55)
        s.addh(obj(n+'head',v,f,s.mskin,I+1,col))
        # volume barbe / moustache
        if s.beard:
            pts=[on(q,-.605-.05*(abs(q)/.3)**2,.012) for q in np.linspace(-.3,.3,13)]; s.addh(tube([(pts,.036*(1-.75*(np.abs(np.linspace(-1,1,13))**3)))],1,s.mhair,n+'mous',I+2))
        # yeux : disques noirs brillants + reflet (charadesign d'origine)
        s.eyes=[]
        for sd in (-1,1):
            vv,ff=mesh(ell(P:=grid((-.25,-.25,-.3),(.25,.25,.3),.02)[0],(0,0,0),(.135,.07,.17)),np.float32((-.25,-.25,-.3)),.02); e=obj(n+'eye',vv,ff,s.mink,I+3); e['loc']=(sd*.36,surf(sd*.36,-.02)+.012,-.02); s.addh(e); s.eyes.append(e)
            mw=mat(n+'gl','#ffffff',emit=3); g=obj(n+'gl',*mesh(ell(P,(0,0,0),(.042,.02,.045)),np.float32((-.25,-.25,-.3)),.02),mw,I+3); g['loc']=(sd*.36+.045,surf(sd*.36,-.02)-.058,.05); s.addh(g); s.eyes.append(g)
        s.mouth=[]
        q=grid((-.4,-.3,-.35),(.4,.3,.35),.02); m1=np.maximum(ell(q[0],(0,0,.02),(.27,.10,.25)),q[0][...,2]-.10); o=obj(n+'mo',*mesh(m1,q[1],.02),mat(n+'mo','#3a0d10',rough=.5),I+3); o['loc']=(0,surf(0,-.75)+.0,-.75); s.addh(o); s.mouth.append(o)
        m2=np.maximum(np.maximum(ell(q[0],(0,-.012,.02),(.235,.10,.22)),q[0][...,2]-.085),.02-q[0][...,2]); o=obj(n+'te',*mesh(m2,q[1],.02),mat(n+'te','#ffffff',rough=.3),I+2); o['loc']=(0,surf(0,-.75)-.006,-.75); s.addh(o); s.mouth.append(o)
        s.brows=[]
        for sd in (-1,1):
            pts=[]
            for u in np.linspace(0,1,9): xx=sd*(.15+.48*u); zz=.245+.05*math.sin(u*math.pi)-.02*u; pts.append(on(xx,zz,.02))
            pts=np.array(pts); c0=pts.mean(0); o=tube([(pts-c0,np.array([.05,.062,.066,.066,.063,.058,.05,.04,.022]))],1,s.mhair,n+'brow',I+2); o['loc']=tuple(c0); o['sd']=sd; s.addh(o); s.brows.append(o)
        # coiffures
        if cfg['hair']=='boucles':
            q=grid((-1.2,-1.3,.1),(1.2,1.3,1.6),.04); dd=np.maximum(ell(q[0],(0,.05,.2),(.99,1.06,1.06)),-(q[0][...,2]-.55-.0*q[0][...,1])); s.addh(obj(n+'cap',*mesh(dd,q[1],.04),s.mhair,I+2))
            paths=[]; k=0; gold=math.pi*(3-5**.5)
            for i in range(170):
                zc=1-i/170*.62; r=math.sqrt(max(0,1-zc*zc)); a=i*gold; dr=np.array([r*math.cos(a),r*math.sin(a),zc]); c=np.array([0,.05,.2])+dr*np.array([1.0,1.08,1.08])*rng.uniform(1.0,1.10)
                if c[2]<.62+ (0 if c[1]<-.2 else -.02): continue
                if c[1]<-.6: c[2]-=rng.uniform(0,.10); c[1]-=.05
                ax=dr+rng.normal(0,.55,3); ax/=np.linalg.norm(ax); u=np.cross(ax,[0,0,1.01]); u/=np.linalg.norm(u); w=np.cross(ax,u)
                R=rng.uniform(.095,.15); T=np.linspace(0,rng.uniform(1.5,2.4)*2*math.pi,26); L=rng.uniform(.10,.2)
                pts=c+np.outer(np.cos(T)*R*(1-.25*T/T[-1]),u)+np.outer(np.sin(T)*R*(1-.25*T/T[-1]),w)+np.outer((T/T[-1]-.3)*L,ax); paths.append((pts,.043*np.clip(np.minimum(np.linspace(0,5,26),np.linspace(5,0,26)),.35,1)))
            s.addh(tube(paths,1,s.mhair,n+'curls',I+2,2))
        if cfg['hair']=='tresses':
            q=grid((-1.2,-1.3,-.4),(1.2,1.35,1.6),.04); P=q[0]; hl=np.where(P[...,1]<-.25,.60+.0*P[...,0],np.where(P[...,1]<.2,.12,-.35)); dd=np.maximum(ell(P,(0,.06,.12),(.975,1.045,1.055)),hl-P[...,2]); s.addh(obj(n+'cap',*mesh(dd,q[1],.04),s.mhair,I+2))
            paths=[]
            for i in range(-6,7):
                x0=i*.145; pts=[]; N=60
                for u in np.linspace(0,1,N):
                    th=math.radians(38+u*128); lat=x0*(.95-.35*max(0,u-.55)/.45); yy=-math.cos(th); zz=math.sin(th); k=math.sqrt(max(.03,1-(lat/.99)**2)); pts.append((lat,.06+yy*1.05*k,.12+zz*1.07*k))
                paths.append((np.array(pts),.052+.016*np.sin(np.linspace(0,1,N)*math.pi*2*13)))
                b=np.array(pts[-1]); paths.append((np.array([b+np.array([0,.03,-.08*j]) for j in range(8)]),.055+.012*np.sin(np.arange(8)*2.)))
            s.addh(tube(paths,1,s.mhair,n+'braids',I+2,2))
        # cou (suit le buste)
        # ---- squelette au repos (z haut, pieds à 0) ----
        s.A=math.radians(28); ca,sa=math.cos(s.A),math.sin(s.A); J={'pelvis':(0,0,3.75),'chest':(0,0,5.4),'neck':(0,0,7.25),'head':(0,0,7.75)}
        for sd in (-1,1):
            S=np.array([sd*1.22,0,6.75]); E=S+1.38*np.array([sd*sa,0,-ca]); W=E+1.38*np.array([sd*sa,0,-ca]); J['s',sd]=S; J['e',sd]=E; J['w',sd]=W
            J['h',sd]=np.array([sd*.5,0,3.6]); J['k',sd]=np.array([sd*.52,-.02,2.0]); J['a',sd]=np.array([sd*.54,0,.42])
        s.J={k:np.array(v,float) for k,v in J.items()}; s.build_body(n,I,mtop,mdark,mpan,sk)
    def addh(s,o): s.head.append(o)
    def build_body(s,n,I,mtop,mdark,mpan,sk):
        J=s.J; c=s.c; hood=c['type']=='sweat'
        p,lo,h=grid((-3.1,-1.25,3.0),(3.1,1.35,7.9),.06); x,y,z=p[...,0],p[...,1],p[...,2]
        def torso(g=0):
            d=ell(p,(0,.02,6.05),(1.28+g,.78+g,1.15)); d=su(d,ell(p,(0,0,4.6),(.98+g,.70+g,1.15)),.6); d=su(d,cone(p,(-1.05,0,6.72),(1.05,0,6.72),.42,.42),.35); return d
        T=torso(); arms=9.
        for sd in (-1,1):
            S,E,W=J['s',sd],J['e',sd],J['w',sd]
            if hood: a=su(cone(p,S,E,.46,.36),cone(p,E,W-(W-E)*.06,.37,.29),.12)
            else: a=cone(p,S,S+(E-S)*.72,.47,.45)
            arms=np.minimum(arms,a)
        d=su(T,arms,.22)
        # plis de tissu
        d=d+.022*np.sin(z*9+3*np.sin(x*2.1)+y*3)*np.exp(-((z-4.55)/.5)**2)+.018*np.sin((np.abs(x)*5+z*7))*np.exp(-((np.abs(x)-1.75)/.4)**2)*(np.abs(x)>1.3)
        if hood: d=np.maximum(d,3.95-z); d=su(d,box(p,(0,0,4.02),(1.0,.72,.17),.16),.03)
        else: d=np.maximum(d,3.55-z); d=ss(d,ell(p,(0,-.05,7.3),(.56,.5,.42)),.04)
        if hood:
            pk=np.maximum(np.abs(x)-(.78-.22*(z-4.3)),np.abs(z-4.85)-.5); d=su(d,np.maximum(T-.055,pk),.04)
        s.skin_add(obj(n+'top',*mesh(d,lo,h),mtop,I+4),'top')
        if hood:
            hd=ell(p,(0,.28,7.12),(.98,.80,.50)); hd=ss(hd,ell(p,(0,-.02,7.55),(.66,.70,.62)),.12); s.skin_add(obj(n+'hood',*mesh(hd,lo,h),mtop,I+5),'chest')
            s.skin_add(tube([([ (sd*.3,-.62,6.98),(sd*.33,-.80,6.75),(sd*.33,-.86,6.3),(sd*.31,-.885,5.9)],.045) for sd in(-1,1)],1,mat(n+'cord','#e8f5e9'),n+'cord',I+5),'chest')
            for sd in (-1,1):
                W=J['w',sd]; D=(W-J['e',sd]); D/=np.linalg.norm(D); s.skin_add(obj(n+'cuff',*mesh(cone(p,W-D*.22,W-D*.02,.30,.275),lo,h),mdark,I+5),('fore',sd))
        else:
            th=np.linspace(0,2*math.pi,40); s.skin_add(tube([([(.60*math.sin(q),.02-.50*math.cos(q),7.02-.20*max(0,math.cos(q))**2) for q in th],.085)],1,mdark,n+'col',I+5),'chest')
            a=9.
            for sd in (-1,1):
                S,E,W=J['s',sd],J['e',sd],J['w',sd]; a=np.minimum(a,su(su(cone(p,S+(E-S)*.35,E,.30,.245),cone(p,E,W,.255,.17),.1),ell(p,E+(W-E)*.25,(.27,.27,.33)),.1))
            v,f=mesh(a,lo,h); s.skin_add(obj(n+'arms',v,f,s.mskin,I+1,np.tile(sk,(len(v),1))),'top')
        # cou
        v,f=mesh(su(cone(p,(0,.08,6.7),(0,.03,7.9),.42,.36),ell(p,(0,.1,6.8),(.8,.45,.25)),.2),lo,h); s.skin_add(obj(n+'neck',v,f,s.mskin,I+1,np.tile(sk*.9,(len(v),1))),'neck')
        if c.get('num'): s.num=c['num']
        # jambes
        p,lo,h=grid((-1.5,-1.0,-.05),(1.5,1.0,4.6),.055); x,y,z=p[...,0],p[...,1],p[...,2]; d=su(ell(p,(0,.03,3.85),(.97,.70,.62)),9*np.ones_like(x),.01)
        jog=c['type']=='sweat'; L=9.
        for sd in (-1,1):
            H,K,A=J['h',sd],J['k',sd],J['a',sd]
            l=su(cone(p,H,K,.56,.42),cone(p,K,A+np.array([0,0,.25]),.42,.31),.12) if jog else cone(p,H,H+(K-H)*.78,.60,.66)
            L=np.minimum(L,l)
        d=su(d,L,.18)+.02*np.sin(z*10+x*4+y*3)*np.exp(-((z-(1.9 if jog else 2.9))/.5)**2)+(.03*np.sin(z*14)*np.exp(-((z-.85)/.25)**2) if jog else 0)
        if not jog: d=np.maximum(d,2.42-z)
        s.skin_add(obj(n+'pants',*mesh(d,lo,h),mpan,I+6),'legs')
        if not jog:
            a=9.;b=9.
            for sd in (-1,1):
                H,K,A=J['h',sd],J['k',sd],J['a',sd]; l=su(cone(p,H,K,.40,.31),cone(p,K,A,.31,.2),.1); l=su(l,ell(p,K+(A-K)*.32+np.array([0,.1,0]),(.31,.33,.5)),.12); a=np.minimum(a,l); b=np.minimum(b,np.maximum(l-.045,z-1.62))
            v,f=mesh(a,lo,h); s.skin_add(obj(n+'legs',v,f,s.mskin,I+1,np.tile(sk,(len(v),1))),'legs'); s.skin_add(obj(n+'socks',*mesh(b,lo,h),mat(n+'sock','#f4f6f8',rough=.9),I+7),'legs')
        else:
            pts=[]
            for sd in (-1,1): pts.append((np.array([(sd*(.5+.575-.0),0,3.5),(sd*1.03,0,2.8),(sd*.955,0,2.0),(sd*.90,0,1.3),(sd*.86,0,.75)]),.035))
            s.skin_add(tube(pts,1,mat(n+'stripe','#e5e7eb'),n+'stripe',I+7),'legs')
        # chaussures
        for sd in (-1,1):
            p,lo,h=grid((-.6,-1.25,-.5),(.6,.6,.55),.035); z=p[...,2]
            u=su(ell(p,(0,.12,-.05),(.33,.40,.40)),ell(p,(0,-.52,-.2),(.35,.55,.24)),.25); u=su(u,cone(p,(0,.12,.1),(0,.12,.42),.32,.30),.1); u=np.maximum(u,-.32-z)
            u=ss(u,cone(p,(0,.12,.35),(0,.12,.7),.2,.24),.05)
            sole=np.maximum(su(ell(p,(0,.12,-.3),(.38,.45,.5)),ell(p,(0,-.52,-.3),(.40,.63,.5)),.2),np.abs(z+.33)-.09)
            s.foot[sd]+= [obj(n+'shoe',*mesh(u,lo,h),mat(n+'shoe',c['shoe'],rough=.35,spec=.6),I+8),obj(n+'sole',*mesh(sole,lo,h),mat(n+'sole',c['sole'],rough=.6),I+9)]
            pts=[(np.array([(q*.36,-.75+.5*u_,-.18+.22*u_*u_) for u_ in np.linspace(0,1,8)]),.03) for q in (-1,1)]; s.foot[sd].append(tube(pts,1,mat(n+'sw',c['sw']),n+'sw',I+9))
            s.foot[sd].append(tube([(np.array([(-.15,-.42+k*.13,.06+k*.085),(0,-.44+k*.13,.09+k*.085),(.15,-.42+k*.13,.06+k*.085)]),.025) for k in range(4)],1,mat(n+'lace','#ffffff'),n+'lace',I+9))
            # mains (repère : poignet, doigts vers -Z)
            for fist in (0,1):
                p,lo,h=grid((-.45,-.45,-1.1),(.45,.45,.25),.03); d=su(cone(p,(0,0,.15),(0,0,-.1),.16,.17),box(p,(0,0,-.32),(.25,.13,.25),.11),.1)
                for i,(fx,Lf) in enumerate(zip((-.185,-.062,.062,.185),(.30,.36,.34,.27))):
                    if fist: g=su(cone(p,(fx,0,-.5),(fx,-.2,-.56),.075,.07),cone(p,(fx,-.2,-.56),(fx,-.22,-.36),.07,.06),.03)
                    else: g=su(cone(p,(fx,0,-.5),(fx*1.12,-.05,-.5-Lf*.55),.07,.065),cone(p,(fx*1.12,-.05,-.5-Lf*.55),(fx*1.15,-.14,-.5-Lf),.065,.05),.02)
                    d=su(d,g,.035)
                th=su(cone(p,(-sd*.2,-.03,-.2),(-sd*.34,-.12,-.42),.085,.075),cone(p,(-sd*.34,-.12,-.42),(-sd*(.2 if fist else .36),-.24 if fist else -.18,-.6 if not fist else -.5),.072,.055),.03); d=su(d,th,.05)
                v,f=mesh(d,lo,h); o=obj(n+'hand',v,f,s.mskin,I+1,np.tile(sk,(len(v),1))); o['fist']=fist; s.hand[sd].append(o)
        for (img,cx,cz,w,hh,sg) in c.get('decals',[]):
            fn=lambda x_,z_,g=.0: None
            n1,n2=9,9; V=[];F=[];UV=[]
            for j in range(n2):
                for i in range(n1):
                    X_=cx+(i/(n1-1)-.5)*w; Z_=cz+(j/(n2-1)-.5)*hh; yy=np.linspace(-1.5,0,500,dtype=np.float32); Q=np.stack([np.full(500,X_),yy,np.full(500,Z_)],-1).astype(np.float32)
                    dd=su(ell(Q,(0,.02,6.05),(1.28,.78,1.15)),ell(Q,(0,0,4.6),(.98,.70,1.15)),.6); Y_=yy[int(np.argmax(dd<0))]-.035; V.append((X_,Y_*1. if sg<0 else -Y_+.04,Z_)); UV.append((i/(n1-1) if sg<0 else 1-i/(n1-1),j/(n2-1)))
            for j in range(n2-1):
                for i in range(n1-1): a=j*n1+i; F.append((a,a+1,a+n1+1,a+n1))
            m=mat(n+'dec'); nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Alpha'])
            o=obj(n+'dec',V,F,m,I+4); uv=o.data.uv_layers.new(name='u'); 
            for l in o.data.loops: uv.data[l.index].uv=UV[l.vertex_index]
            s.skin_add(o,'chest')
    # ---- peau : poids par distance aux os
    def skin_add(s,o,kind):
        if o.type=='CURVE':
            bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q=bpy.data.objects.new(o.name,me); q.pass_index=o.pass_index; bpy.context.scene.collection.objects.link(q); bpy.data.objects.remove(o); o=q; me.shade_smooth()
        v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); J=s.J
        seg={'chest':((0,0,5.6),(0,0,7.0),.95),'pelvis':((0,0,3.6),(0,0,4.4),.95)}
        for sd in (-1,1):
            seg['up',sd]=(J['s',sd],J['e',sd],.42); seg['fore',sd]=(J['e',sd],J['w',sd],.34); seg['th',sd]=(J['h',sd],J['k',sd],.45); seg['sh',sd]=(J['k',sd],J['a',sd],.36)
        seg['neck']=((0,0,7.3),(0,0,8.2),.4)
        use={'top':['chest','pelvis']+[(a,sd) for a in('up','fore') for sd in(-1,1)],'legs':['pelvis']+[(a,sd) for a in('th','sh') for sd in(-1,1)],'chest':['chest'],'neck':['chest','neck']}.get(kind,[kind])
        W=[]
        for b in use:
            a,e,r=seg[b]; D=np.maximum(cone(v,a,e,0,0),.02)/r
            w=D**-5.
            if isinstance(b,tuple): w=w*np.clip((v[:,0]*b[1]+.12)/.24,0,1)+1e-9
            W.append(w)
        W=np.array(W); W/=W.sum(0); s.skinned.append((o,np.c_[v,np.ones(len(v),np.float32)],use,W.astype(np.float32)))
    # ---- pose : P = dict (repère perso ; R = rotation monde) ----
    def pose(s,P):
        J=s.J; root=Matrix.Translation(P['loc'])@Matrix.Rotation(P.get('yaw',0),4,'Z')
        E=lambda e:(Matrix.Rotation(e[2],4,'Z')@Matrix.Rotation(e[0],4,'X')@Matrix.Rotation(e[1],4,'Y'))
        hip=np.array(P.get('hip',(0,0,0)),float)+J['pelvis']; G=root@Matrix.Translation(hip)@E(P.get('hipr',(0,0,0)))
        B={'pelvis':G@Matrix.Translation(-J['pelvis'])}
        C=G@Matrix.Translation(J['chest']-J['pelvis']-np.array([0,0,.8]))@E(P.get('chest',(0,0,0)))@Matrix.Translation((0,0,.8)); B['chest']=C@Matrix.Translation(-J['chest'])
        N=B['chest']@Matrix.Translation(J['neck'])@E(np.array(P.get('head',(0,0,0)))*.4); HD=N@Matrix.Translation(J['head']-J['neck'])@E(np.array(P.get('head',(0,0,0)))*.6)@Matrix.Translation((0,-.10,.80)); B['neck']=N@Matrix.Translation(-J['neck'])
        s.HD=HD
        def ik(a,t,l1,l2,pole):
            a=np.array(a);t=np.array(t);d=t-a;L=np.linalg.norm(d);L2=min(L,(l1+l2)*.999);u=d/max(L,1e-6);t=a+u*L2;x=(l1*l1-l2*l2+L2*L2)/(2*L2);y=math.sqrt(max(0,l1*l1-x*x));q=np.array(pole)-u*np.dot(pole,u);q/=max(np.linalg.norm(q),1e-6);return a+u*x+q*y,t
        def bone(a0,b0,a,b,side0,side):   # matrice repos->posé
            def fr(a,b,sd):
                z=(b-a);z=z/np.linalg.norm(z);x=np.array(sd,float);x-=z*np.dot(x,z);x/=np.linalg.norm(x);y=np.cross(z,x);M=np.eye(4);M[:3,0]=x;M[:3,1]=y;M[:3,2]=z;M[:3,3]=a;return M
            return Matrix((fr(a,b,side)@np.linalg.inv(fr(a0,b0,side0))).tolist())
        R3=lambda M,v: np.array(M.to_3x3()@Vector(v)); PT=lambda M,v: np.array(M@Vector(v))
        for sd in (-1,1):
            k='l' if sd<0 else 'r'
            S=PT(B['chest'],J['s',sd]+np.array(P.get('sh'+k,(0,0,0)))); T=P.get('hand'+k,(sd*.55,-.1,-2.6)); T=PT(B['chest'],J['s',sd]+np.array(T,float)); pole=R3(C,P.get('elb'+k,(sd*.6,1,-.2)))
            El,Wr=ik(S,T,1.38,1.38,pole); sidew=R3(C,P.get('handx'+k,(0,-1,0)))
            B['up',sd]=bone(J['s',sd],J['e',sd],S,El,(0,-1,0),-pole); B['fore',sd]=bone(J['e',sd],J['w',sd],El,Wr,(0,-1,0),-pole)
            # main
            z=-(Wr-El);z/=np.linalg.norm(z)
            z=z+(-R3(C,P['handd'+k]) if 'handd'+k in P else 0); z/=np.linalg.norm(z)
            y=-np.array(sidew,float); y-=z*np.dot(y,z); y/=np.linalg.norm(y); xx=np.cross(y,z); M=np.eye(4);M[:3,0]=xx;M[:3,1]=y;M[:3,2]=z;M[:3,3]=Wr
            for o in s.hand[sd]:
                o.matrix_world=Matrix(M.tolist()); o.hide_render=o['fist']!=P.get('fist'+k,0)
            H=PT(B['pelvis'],J['h',sd]); f=P.get('foot'+k,(sd*.55,0,0,0,sd*.12)); A=PT(root,(f[0],f[1],f[2]+.42)); pk=R3(root,P.get('knee'+k,(sd*.25,-1,0)))
            Kn,An=ik(H,A,1.62,1.62,pk); B['th',sd]=bone(J['h',sd],J['k',sd],H,Kn,(0,-1,0),pk); B['sh',sd]=bone(J['k',sd],J['a',sd],Kn,An,(0,-1,0),pk)
            F=Matrix.Translation(An)@root.to_3x3().to_4x4()@Matrix.Rotation(f[4],4,'Z')@Matrix.Rotation(f[3],4,'X')
            for o in s.foot[sd]: o.matrix_world=F
        for o,v,use,W in s.skinned:
            Ms=np.array([np.array(B[b]) for b in use]); out=np.einsum('bn,bij,nj->ni',W,Ms[:,:3,:],v,optimize=True).astype(np.float32); o.data.vertices.foreach_set('co',out.ravel()); o.data.update()
        br=P.get('brow',0); up=P.get('browup',0); bl=P.get('blink',0)
        for o in s.head:
            M=HD.copy()
            if 'loc' in o: M=M@Matrix.Translation(o['loc'])
            if o in s.brows: M=M@Matrix.Translation((0,-.01,up-abs(br)*.10))@Matrix.Rotation(-o['sd']*br,4,'Y')
            if o in s.eyes: M=M@Matrix.Scale(max(.08,1-bl),4,(0,0,1))
            if o in s.mouth:
                op=max(P.get('open',0),.32*P.get('grin',0) if P.get('open',0)<.1 else 0); o.hide_render=op<.05 or s.head[0].hide_render; M=M@Matrix.Diagonal((.8+.45*P.get('grin',0),1,max(.05,op),1))
            o.matrix_world=M
        s.B=B
MEHDI=dict(id=1,name='mehdi',skin='#bd8354',lip='#a4523c',hc='#2a1a10',hair='boucles',beard='bouc',type='sweat',top='#16803c',topd='#0d4d25',pants='#1f2937',shoe='#dc2626',sole='#f8fafc',sw='#ffffff',decals=[('/home/claude/w/anim2/logo_pin.png',.45,6.1,.46,.49,-1)])
RAYAN=dict(id=2,name='rayan',blush=.1,skin='#5a321d',lip='#6d2f22',hc='#120d0b',hair='tresses',type='maillot',top='#ff7a1a',topd='#b34700',pants='#141a2b',shoe='#f59e0b',sole='#111827',sw='#111827',decals=[('/home/claude/w/v3d/n1.png',0,5.75,.8,1.1,-1)])
