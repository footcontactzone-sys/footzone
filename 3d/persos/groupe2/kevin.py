"""Kévin, le coach de canapé : trapu, petit ventre, casquette, paquet de chips, sifflet."""
from commun import *
PERSO=dict(cle='kevin',nom='Kévin, le coach de canapé',age=31,taille=1.73,yeux='kevin',
    skin='#dda07c',lip='#b3645a',hc='#3a271c',blush=.75,hair='sous_casquette',levres=.95,
    machoire=dict(gw=.905,gz=-.52,cz=-1.17,ov=(2.5,1.9),k=.13,ka=.38,ment=.225,ang=-1.02,ecart=.345,joue=(1.09,1.15,-.10),nez=dict(l=-.005,w=1.16,p=.015,pt=1.10,b=.0,r=1.22,u=.012)),gabarit=(1.13,1.0),tete=(1.035,.97,1.02),
    sourcil=(1.05,.005),sourcil_l=.94,repos=dict(lu=.035,bi=-.008,cl=-.004),oreille=1.08,
    fondu=dict(ligne=([-1.2,-.52,-.30,.10,.45,.8,1.2],[.40,.32,.22,.20,.02,-.26,-.34]),lf=.62,w=.34,yt=-.50,dt=.12,net=.07),barbe=dict(d=0.,vol=.0,h=.02,patte=.9,mou=.9,fondu=.30),
    type='sweat',zip=1,top='#e8dcc4',topd='#7c4a21',pants='#8b93a1',shoe='#c98a4b',sole='#f5efe2',sw='#7c4a21',lacets='#f8fafc',cou=.372,coup=.362,
    carrure=dict(ep=1.10,tx=1.16,ta=1.50,ha=1.24,ty=1.26,br=1.18,cu=1.24,ventre=.10),
    accessoires=[('barbe3j',),('col_zip','#7c4a21','#f8fafc'),('poches','#7c4a21','#f8fafc'),('casquette2','#2c4a7c','#e8dcc4'),('sifflet',),('paquet',),('bidon',)],decals=[],expression='blase',expressions=dict(content=dict(mw=.29,cl=.110,cr=.120,grin=.7,ll=.30)),
    pose0=dict(mainl='poing',handl=(-.40,-.75,-2.72),elbl=(-1,.7,-.1),handdl=(0,0,-1),handxl=(.35,-1,0)))
SITU=dict(yaw=.18,hipr=(0,.03,.03),chest=(-.05,-.03,.05),head=(-.02,-.07,.10),mainl='poing',handl=(-.30,-1.15,-2.10),elbl=(-1,.6,-.3),handdl=(0,-.15,-1),handxl=(.35,-1,0),handr=(.40,-1.55,-.85),elbr=(1,.4,-.8),mainr='ouverte',handdr=(.75,-.60,.25),handxr=(-.15,-.35,1),footl=(-.72,.06,0,0,-.30),footr=(.70,-.15,0,0,.30))
@K.coiffe
def sous_casquette(s,ch,n,I,rng,c):
    """cheveux courts qui dépassent un peu de la casquette, aux tempes et dans la nuque"""
    L=[]; F=([-1.2,-.50,-.30,.10,.45,.8,1.2],[.9,.30,.14,.16,-.04,-.24,-.30])
    for i,p in dirs(700,-.45):
        e=p[2]-ligne(p,F)
        if e<0 or p[2]>.50 or p[1]<-.46: continue
        k=float(B.ss1(-.02,.24,e)); ar=float(B.ss1(.2,.7,p[1])); P=flux(p,lambda q,t:np.array([.25*np.sign(q[0])*ar,.55*(1-ar),-1.])+rng.normal(0,.12,3),(.16+.12*k)*rng.uniform(.8,1.2),lambda t,k=k:.008+(.018+.040*ar*t)*k+.012*k*math.sin(t*3),9); w=.020+.022*k; L.append((P,effile(9,w*.5),effile(9,w),nor(P[4])))
    return [K.meches(L,ch.mhair,n+'meches',I+2)]
@AC.acc
def casquette2(s,col,col2):
    """casquette 5 pans : calotte, coutures, œillets, bouton, visière courbe ; aucun logo"""
    H=.055; I=s.I; n=s.n; f=s.face; c0=A(0,.05,.17); R=A(1.065,1.135,1.02); base=lambda y:.36+.05*y                                       # bord incliné : plus bas derrière
    q=B.grid((-1.3,-1.35,.05),(1.3,1.4,1.45),.026); p=q[0]; x,y,z=p[...,0],p[...,1],p[...,2]; bord=z-(.45-.15*B.ss1(-.6,.9,y)); av=.06*np.exp(-((x/.62)**2+((z-.80)/.40)**2))*B.ss1(-.2,-.7,y); d=B.ell(p,c0,R)-av; a=np.arctan2(x,-(y-.05)); cou=np.abs((a/(2*np.pi/6)+.5)%1-.5)*(2*np.pi/6)*np.hypot(x,y-.05); d=d+.014*np.exp(-(cou/.022)**2)*B.ss1(.05,.25,np.hypot(x,y-.05)); d=np.maximum(np.maximum(d,-bord),-B.ell(p,c0-A(0,0,.03),R-A(.05,.05,.05)))
    v,fa=B.mesh(d,q[1],.026); a=np.arctan2(v[:,0],-(v[:,1]-.05)); dev=B.ss1(.56,.50,np.abs(a))[:,None]; C=lin(col)*(1-dev)+lin(col2)*dev; m=B.mat(n+'casq',vcol=True,rough=.85); f.parts.append(B.obj(n+'casq',v,fa,m,I+5,C))
    q=B.grid((-1.1,-2.1,.05),(1.1,-.55,.75),.022); p=q[0]; x,y,z=p[...,0],p[...,1],p[...,2]; zc=.525-.20*(np.abs(x)/.80)**2.1-.05*B.ss1(-.9,-1.75,y); pl=((np.abs(x)/.80)**2.5+(np.maximum(-(y+.80),0)/.86)**2.3)**(1/2.4)-1; d=B.smax(np.abs(z-zc)-.026,pl*.72,.025); d=np.maximum(d,y+.78); v,fa=B.mesh(d,q[1],.022); pt=np.abs(((np.abs(v[:,0])/.80)**2.5+(np.maximum(-(v[:,1]+.80),0)/.86)**2.3)**(1/2.4)-np.array([.90]))<.012; C=np.tile(lin(col),(len(v),1)); C[pt]*=.55; f.parts.append(B.obj(n+'visiere',v,fa,B.mat(n+'vis',vcol=True,rough=.8),I+6,C))
    top=c0+A(0,0,R[2]); q=B.grid((-.14,-.14,-.08),(.14,.14,.10),.015); v,fa=B.mesh(B.ell(q[0],(0,0,0),(.085,.085,.05)),q[1],.015); f.parts.append(B.obj(n+'bouton',v+top,fa,B.mat(n+'bout',col,rough=.8),I+5)); L=[]
    for g in range(6):                                                             # œillets d'aération
        an=(g+.5)*math.pi/3; dr=B.unit(A(math.sin(an)*.72,-math.cos(an)*.72,.66)); C0=c0+R*dr*1.012+(A(0,-.05,0) if abs(((an+math.pi)%(2*math.pi))-math.pi)<.6 else 0); u=B.unit(np.cross(dr,[0,0,1])); w=np.cross(dr,u); t=np.linspace(0,2*math.pi,17); L.append((C0+np.outer(np.cos(t),u)*.030+np.outer(np.sin(t),w)*.030,.011))
    f.parts.append(B.tubes(L,B.mat(n+'oeillet','#1b2f52',rough=.6),n+'oeillet',I+5,6,(.1,.2,.9))); 
    # réglage arrière : ouverture et patte
    t=np.linspace(-.36,.36,15); P=np.stack([c0[0]+R[0]*np.sin(t)*1.0,c0[1]+R[1]*np.cos(t)*.985,np.full(15,.365)],1); f.parts.append(B.obj(n+'patte',B.sweep(P,.030,.070,8,(0,1,0)),B.tube_faces(15,8),B.mat(n+'patte',col2,rough=.7),I+6))
@AC.acc
def sifflet(s):
    """sifflet de coach au bout d'un cordon rouge"""
    n,I=s.n,s.I; P=[]
    for sd in(-1,1):
        u=np.linspace(0,1,14); X=sd*.36*(1-u)**.8+sd*.02; Z=8.12-1.05*u; P.append((np.array([AC.touche(s,s.dtop,A(a,0,b),A(0,-1,0))+A(0,-.045,0) for a,b in zip(X,Z)]),.036))
    s.lie(B.tubes(P,B.mat(n+'cordon','#dc2626',rough=.7),n+'cordon',I+7),'chest'); c=P[0][0][-1]+A(-.02,-.07,-.17); q=B.grid((-.35,-.25,-.25),(.35,.25,.25),.018); p=q[0]; d=B.su(np.maximum(np.hypot(p[...,0]+.04,p[...,2])-.13,np.abs(p[...,1])-.085),B.box(p,(.13,0,.075),(.15,.075,.045),.02),.03); d=np.maximum(d,-np.maximum(np.hypot(p[...,0]+.04,p[...,2]-.12)-.05,np.abs(p[...,1])-.05)); v,f=B.mesh(d,q[1],.018); s.lie(B.obj(n+'sifflet',v+c,f,B.mat(n+'siff','#facc15',rough=.3,spec=.7),I+8),'chest')
def dessin_paquet():
    """imprimé inventé : bandes, chips dessinées, mot « CHIPS » (aucune marque)"""
    from PIL import Image,ImageDraw,ImageFont; W,H=600,840; im=Image.new('RGB',(W,H),'#f97316'); d=ImageDraw.Draw(im); r=np.random.default_rng(3)
    for i in range(-4,9): d.polygon([(i*150,H),(i*150+75,H),(i*150+455,0),(i*150+380,0)],fill='#fb8c2e')
    d.rectangle((0,0,W,70),fill='#fde68a'); d.rectangle((0,H-70,W,H),fill='#fde68a'); d.ellipse((60,150,540,470),fill='#7f1d1d'); f=ImageFont.truetype(AC.ICI+'/../../polices/Anton-Regular.ttf',170); d.text((W/2,300),'CHIPS',font=f,fill='#fff7ed',anchor='mm'); f=ImageFont.truetype(AC.ICI+'/../../polices/Anton-Regular.ttf',52); d.text((W/2,428),'GOÛT MATCH',font=f,fill='#fde68a',anchor='mm')
    for x,y,a in((190,600,-20),(400,620,25),(300,700,5),(300,560,-5)):
        o=Image.new('RGBA',(230,170),(0,0,0,0)); e=ImageDraw.Draw(o); e.ellipse((6,10,222,158),fill='#fcd34d',outline='#b45309',width=7); [e.arc((30+k*14,30,200-k*6,140),200,320,fill='#f59e0b',width=6) for k in range(0,5,2)]; o=o.rotate(a,expand=True,resample=3); im.paste(o,(x-o.width//2,y-o.height//2),o)
    im.save('/tmp/paquet.png'); return '/tmp/paquet.png'
@AC.acc
def paquet(s,sd=-1):
    """paquet de chips : coussin froissé, soudures dentelées en haut et en bas, tenu par le haut"""
    N,M=34,56; V=[];UV=[]; w,h=.62,1.62
    for i in range(N):
        t=i/(N-1); z=-.36-h*t; g=float(np.clip(min(t,1-t)/.16,0,1)); g=g*g*(3-2*g); ep=.018+.27*g**.8; la=w*(1-.10*g)
        for j in range(M+1):
            a=j/M*2*math.pi; cx,cy=math.cos(a),math.sin(a); x=la*np.sign(cx)*abs(cx)**.72; y=ep*np.sign(cy)*abs(cy)**.9; y+=.030*g*math.sin(x*13+z*5)*np.sign(cy)*(1-abs(cx)**2)+.035*(1-g)*math.sin(x*22)*(.3+.7*(t<.5)); zz=z+(.022*(((x/.062)%1)-.5) if i in(0,N-1) else 0); V.append((x,y-.03,zz)); UV.append((.5+x/(2*w)*(1 if cy<0 else -1),1-t))
    F=B.grid_faces(N,M+1); m=B.mat(s.n+'paq',rough=.35,spec=.7); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=B.bpy.data.images.load(dessin_paquet()); nt.links.new(tx.outputs[0],b.inputs['Base Color']); o=B.obj(s.n+'paquet',V,F,m,s.I+7); uv=o.data.uv_layers.new(name='u')
    for l in o.data.loops: uv.data[l.index].uv=UV[l.vertex_index]
    s.hand[sd].append(('poing',o))
def haut(x,y,z):
    m=TE.manche(x,y,z); q=z+x.abs()*.02; return [(q.sup(7.30),'#2c4a7c'),((q-7.30).abs().inf(.055),'#7c4a21')]
def pantalon(x,y,z):
    """couture claire sur le côté, genou surpiqué"""
    yy=(z-2.92).max(0.)*.0202-(2.92-z).max(0.)*-.056-.17; c=(x.abs()).sup(.50); return [(c*(y-yy).abs().inf(.055),'#5b6472')]
TE.T['kevin']=dict(haut=haut,pan=pantalon)
@AC.acc
def bidon(s,k=.40):
    """petit ventre bien rond sous la veste"""
    for q in s.skinned:
        v=q['v']; x,y,z=v.T.copy(); dessus=np.interp(z,[5.2,6.40,7.5],[-1,0,1]); g=np.clip(1-dessus**2-(x/1.02)**2,0,1)**.85*B.ss1(.25,-.25,y)*(np.abs(x)<1.02); v[:,1]-=k*g
        if g.max()>.05 and 'pelvis' in q['B']: q['bidon_']=g
@AC.acc
def barbe3j(s):
    """barbe de trois jours : petits points de poils, la peau garde exactement le même teint que le cou et les mains"""
    def fn(nt,x,y,z,v):
        N,L=nt.nodes.new,nt.links.new; ax=x.abs(); av=(y*-1).sup(.18,.14); joue=(z+ax*.34).inf(-.50,.09); lev=((x*x*18.)+((z+.77)*(z+.77)*130.)).sup(1.,.25); bas=z.sup(-1.42,.08); zone=av*joue*lev*bas; O=[]
        for ech,r,part,c in((24.,.30,.62,(.50,.38,.33)),(33.,.30,.55,(.58,.46,.41))):
            n=N('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=ech; L(v,n.inputs['Vector']); sp=N('ShaderNodeSeparateColor'); L(n.outputs['Color'],sp.inputs[0]); d=TE.V(nt,n.outputs['Distance']); a=TE.V(nt,sp.outputs[0]); O.append(((d*-1+r).sup(0.,.05)*(zone*part-a).sup(0.,.05),c))
        return O
    peau_visage(s,fn)
