"""Vidéo « Le faux recruteur » : 3 images.   python3 recruteur1.py bus|main|carnet SORTIE.jpg [div] [ech] [sans] [garde]     (garde : refait le style sans recalculer ; div 2 = brouillon ; div .5 = version finale, tout est calculé en double puis réduit)
Chaque image est contrôlée avant le calcul (verif_croise)."""
import sys,os; I_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[I_+'/../persos/groupe5',I_+'/../persos/groupe4',I_+'/../persos/groupe3',I_+'/../decors',I_+'/..']
import voir3 as V3; from voir3 import *; import match as M; from outils import *; import city,encrage,commun5,importlib,verif_croise as VC; from planches5 import attrape
R_=lambda:importlib.import_module('recruteur'); D='/tmp/r1/'; os.makedirs(D,exist_ok=True)
CRI=dict(bi=.06,bo=.04,lu=.02,ll=.10,nas=.4,mw=.23,mo=.15,ol=1.2,teeth=1,cl=-.01,cr=-.01,jaw=.24)
EFF=dict(bi=-.06,bo=.02,lu=.1,ll=.16,nas=.3,mw=.25,mo=.05,ol=1.,teeth=1,cl=.02,cr=.02,grin=.5)
import mains_poses as MP; from sdf import box; from persos import obj
PL=dict(c=(-.075,-.150,-.760),d=(.300,.036,.420))          # carnet : centre et demi-tailles dans le repère de la main qui le porte
K_=lambda p:getattr(p,'k',1.)*A(p.c.get('gabarit',(1,1))[0],p.c.get('gabarit',(1,1))[0],p.c.get('gabarit',(1,1))[1])
def bras(p,P,m,W,Rm,dehors):
    """main m (l : à gauche de l'image de face) : poignet en W (monde), orientation Rm (repère de la main -> monde), coude tourné vers dehors"""
    p.pose(dict(P,face={}),False); k=K_(p); l=A(*P.get('loc',(0,0,0))); sd=-1 if m=='l' else 1; C=np.array(p.B['chest']); Ci=np.linalg.inv(C); w=l+(A(*W)-l)/k; P['hand'+m]=tuple((Ci@np.r_[w,1])[:3]-p.J['s',sd]); P['handd'+m]=tuple(-(Ci[:3,:3]@Rm[:,2])*9.); P['paume'+m]=tuple(-Rm[:,1]); P['elb'+m]=tuple(Ci[:3,:3]@A(*dehors)); e=np.linalg.norm(w-(C@np.r_[p.J['s',sd],1])[:3])/3.3; print('bras',m,'tendu à %d %%'%(100*e),flush=True); return P
def carnet_neuf(p,sd):
    """carnet ouvert sur la main : couverture bleue, pages lignées avec quelques mots gribouillés, spirale au bout"""
    c,(a,e,h)=A(*PL['c'])*A(sd,1,1),PL['d']; n,I=p.n,p.I; v,f=importlib.import_module('tenues5').pave((c[0],c[1]+.017,c[2]),(a,.017,h),.014,.02); L=[B.obj(n+'carnet',v,f,B.mat(n+'carnet','#27406b',rough=.6),I+7)]; v,f=importlib.import_module('tenues5').pave((c[0],c[1]-.016,c[2]+.01),(a-.02,.018,h-.03),.012,.012); L.append(B.obj(n+'pages',v,f,B.mat(n+'pages','#f7f4ea',rough=.9,emit=.22),I+5)); T=[]; y=c[1]-.0365
    for i,z in enumerate(np.linspace(c[2]-h+.12,c[2]+h-.16,7)):
        if i<4: t=np.linspace(0,1,26)*(1. if i<3 else .5); T.append((np.c_[c[0]+(-a+.09+t*(2*a-.20)),np.full(26,y),z+.022*np.sin(t*46+i)*(np.sin(t*9+i)>-.75)],.0075))
    L.append(B.tubes(T,B.mat(n+'encrec','#23305c',rough=.8),n+'encrec',I+5,6)); S_=[]
    for x in np.linspace(-a+.05,a-.05,10): t=np.linspace(0,2*np.pi,15); S_.append((np.c_[np.full(15,c[0]+x),c[1]+.050*np.cos(t),c[2]-h-.005+.045*np.sin(t)],.011))
    L.append(B.tubes(S_,B.mat(n+'spirale','#c9ced8',rough=.25,spec=.9),n+'spirale',I+9,6))
    for o in L[1:3]: o.pass_index=98          # papier blanc : jamais teinté en violet par l'ombre des vêtements
    for o in bpy.data.objects:
        if o.name.startswith(n+'poignet'): o.pass_index=98
    for o in L: o.hide_render=True; p.hand[sd].append(('porte',o))
    b=lambda x:box(x,tuple(A(*PL['c'])),PL['d'],.012); v,f,co=MP.main('porte',sd,p.sk,moins=b); o=obj(n+'main',v,f,p.mskin,I+1,co); o.hide_render=True; p.hand[sd].append(('porte',o))
def met(s,O,G,c,i,P,ex,x,y,z=0.,prep=None,**kw):
    p=perso(c,i,**kw); f=dict(p.expr(ex)); P=dict(P,loc=(x,y,z)); g=P.pop('regard',None); f.update(gx=g[0],gz=g[1]) if g else None; P=prep(p,P) if prep else P; p.pose(attrape(p,dict(P,face=f)))
    for o in p.face.parts:
        if any(o.name.split('.')[0].endswith(q) for q in('dh','db','fond')): o.pass_index=i*10+1
    G[c]=VC.capture(p); O.append((c,i,p,f)); print(c,flush=True); return p
tourne_=lambda y,*v:np.array([[np.cos(y),-np.sin(y),0],[np.sin(y),np.cos(y),0],[0,0,1]])@A(*v)
def tient_carnet(p,P,m,W,doigts,paume,dehors):
    """W, directions : dans le repère du perso (x côté, -y devant), depuis ses pieds"""
    sd=-1 if m=='l' else 1; carnet_neuf(p,sd); y=P['yaw']; l=A(*P['loc']); P['main'+m]='porte'; return bras(p,P,m,l+tourne_(y,*W)*K_(p)[0],MP.oriente(tourne_(y,*doigts),tourne_(y,*paume)),tourne_(y,*dehors))
def bus(s,O,G):
    import bus as BU; BU.rue_du_bus(s); T=BU.TR; s.ball((0,-900,0)); Y_=.42
    P=dict(yaw=Y_,hip=(.05,-.10,.35),hipr=(.02,.03,-.05),chest=(-.03,-.04,.06),head=(-.06,.05,.12),footr=(.50,-1.15,0,.0,.10),footl=(-.46,.95,1.80,.05,-.16))
    def prep(p,P):
        P=tient_carnet(p,P,'l',(-1.30,-1.05,6.55),(.62,-.70,.10),(.05,-.62,.80),(-1,.35,-.6)); MP.ajoute(p,'sachet',(1,)); P['mainr']='sachet'; C=None; p.pose(dict(P,face={})); C=np.array(p.B['chest']); k=K_(p)[0]; l=A(*P['loc']); t=l+((C@np.r_[.0,-.86,7.62,1])[:3]-l)*k; Rm=MP.oriente(tourne_(Y_,-.80,-.12,.58),tourne_(Y_,.10,1.,.10)); return bras(p,P,'r',t-Rm@A(.02,-.300,-.760)*k,Rm,tourne_(Y_,1,.15,-.75))
    met(s,O,G,'recruteur',1,P,R_().LOUCHE,7.2,18.6,T,prep)
    s.lights((7,18,8),(-.45,.9),1.05); s.r1.data.energy*=.30; s.r2.data.energy*=.45; return dict(cam=(18.9,-4.,6.6),to=(7.45,18.6,7.95),lens=40,trait=.42,scene='nuit')
def main(s,O,G):
    city.lumiere(s); s.ball((-21.5,49.5,.64),(.4,0,.9)); Y_=1.05
    P=dict(yaw=Y_,hip=(0,-.10,-.10),hipr=(.03,.03,0),chest=(.16,-.02,-.06),head=(-.10,.09,-.40),footl=(-.55,.45,0,0,-.26),footr=(.50,-.75,0,0,.10))
    def prep(p,P):
        P=tient_carnet(p,P,'l',(-1.25,-1.15,6.05),(.62,-.70,.10),(-.05,-.62,.80),(-1,.45,-.6)); MP.ajoute(p,'tendue',(1,)); P['mainr']='tendue'; k=K_(p)[0]; l=A(*P['loc']); return bras(p,P,'r',l+tourne_(Y_,1.62,-2.75,7.0)*k,MP.oriente(tourne_(Y_,.28,-1.,.10),tourne_(Y_,-1.,-.28,.15)),tourne_(Y_,.5,.5,-1))
    met(s,O,G,'recruteur',1,P,R_().LOUCHE,-15.2,45.,0.,prep); s.lights((-14.5,45,8),(-.45,.9),.85)
    for o in list(bpy.data.objects):          # l'enseigne du snack passe sur son toit, au-dessus du grillage : on la lit en entier
        if o.name.split('.')[0]=='ens' and o.data.vertices[0].co.y>0: o.hide_render=True; m=o.data.materials[0]
    for o in list(bpy.data.objects):          # rien devant l'enseigne
        n=o.name.split('.')[0]; X=[v.co for v in o.data.vertices] if o.type=='MESH' else [q.co for w in o.data.splines for q in w.points] if o.type=='CURVE' else []
        if n in('mat','matp','proj','lampe','lamp','lampadaire','boule','globe') and X and min(a[1] for a in X)>50 and min(a[0] for a in X)<-8 and max(a[0] for a in X)>-60: o.hide_render=True
    w,h=8.0,2.7; cx,cy,z0=-25.4,71.,19.2; boxo('enscadre',(cx,cy+.35,z0+h/2),(2*w+.7,.5,h+.6),B.mat('enscadre','#2a1230',rough=.6),120); quad('ens',[(cx-w,cy,z0),(cx+w,cy,z0),(cx+w,cy,z0+h),(cx-w,cy,z0+h)],m,121); tube([([(cx+x,cy+.4,14),(cx+x,cy+.4,z0+.2)],.22) for x in(-w*.7,0,w*.7)],1,B.mat('enspied','#2a1230',rough=.6),'enspied',120,2)
    return dict(cam=(-6.,26.5,5.6),to=(-13.7,45,6.1),lens=33,trait=.45,scene='nuit')
def ecrit(p,P):
    """carnet dans la main proche de la caméra, stylo dans l'autre : on voit le pouce et les doigts qui pincent le stylo, et la pointe sur la page (27/12)"""
    Y_=P['yaw']; P=tient_carnet(p,P,'l',(-.62,-1.55,6.30),(.42,-1.,.14),(-.42,-.22,.86),(-.45,.6,-1)); MP.ajoute(p,'ecrit',(1,)); pt=MP.objet_feutre(p,'#d8412f',1); P['mainr']='ecrit'; p.pose(dict(P,face={})); k=K_(p)[0]; H=np.array(next(o for n,o in p.hand[-1] if n=='porte' and 'carnet' in o.name).matrix_world); page=(H@np.r_[A(.03,PL['c'][1]-.040,PL['c'][2]-.02),1])[:3]
    Rm=MP.oriente(tourne_(Y_,-.52,-.52,-.62),tourne_(Y_,-.78,.10,-.55)); but=page.copy(); m=next(o for n,o in p.hand[1] if n=='ecrit' and 'main' in o.name)
    for _ in range(4): P=bras(p,P,'r',but-Rm@pt*k,Rm,tourne_(Y_,1,.35,-.45)); p.pose(dict(P,face={})); b=(np.array(m.matrix_world)@np.r_[pt,1])[:3]; but=but+page-b
    print('pointe du stylo à %.1f mm de la page'%(np.linalg.norm(b-page)*176.5),flush=True); return P
def genoux(p,P):
    """mains sur les genoux, plié en deux"""
    MP.ajoute(p,'posee'); P.update(mainl='posee',mainr='posee'); p.pose(dict(P,face={})); Y_=P['yaw']; k=K_(p)[0]
    for m,sd in(('l',-1),('r',1)): g=np.array(p.world['k',sd],float); l=A(*P['loc']); g=l+(g-l)*1.; Rm=MP.oriente(tourne_(Y_,sd*.10,-.55,-.80),tourne_(Y_,-sd*.10,.80,-.55)); P=bras(p,P,m,g+tourne_(Y_,sd*.02,-.42,.72)*k,Rm,tourne_(Y_,sd,.2,.1))
    return P
def mains(nl,nr,l=None,r=None):
    """l, r : (direction des doigts, direction de la paume) dans le repère du perso"""
    def f(p,P):
        MP.ajoute(p,nl,(-1,)); MP.ajoute(p,nr,(1,)); P=dict(P,mainl=nl,mainr=nr); p.pose(dict(P,face={}),False); Ci=np.linalg.inv(np.array(p.B['chest'])); y=P['yaw']
        for m,o in(('l',l),('r',r)):
            if o: Rm=MP.oriente(tourne_(y,*o[0]),tourne_(y,*o[1])); P['handd'+m]=tuple(-(Ci[:3,:3]@Rm[:,2])*9.); P['paume'+m]=tuple(-Rm[:,1]); P.pop('handx'+m,None)
        return P
    return f
GROS=dict(petit_frere=dict(ep=.70,tx=.76,ta=.80,ha=.84,ty=.80,br=1.10,cu=.84),enzo=dict(ep=.97,tx=.95,ta=.92,ty=.94,br=1.22,cu=.98))          # bras plus épais (demande de Kilyan, 26/12)
def carnet(s,O,G):
    city.lumiere(s); K=(3.65,2.)
    P=dict(yaw=1.0,hipr=(0,.03,0),chest=(.08,-.02,.06),head=(.12,.04,.10),footl=(-.55,.05,0,0,-.30),footr=(.60,-.25,0,0,.36))
    met(s,O,G,'recruteur',1,P,dict(R_().LOUCHE,teeth=0,mo=0.,ol=1.),-1.30,-15.5,prep=ecrit)
    P=dict(yaw=.10,hip=(.10,.0,-.42),hipr=(.05,.05,0),chest=(.22,-.10,-.16),head=(.02,.06,.05),footr=(.48,-1.25,.42,.15,.10),footl=(-.55,1.55,.95,.85,-.10),handl=(-1.45,-.95,-1.35),elbl=(-.6,.8,-.6),handdl=(-.55,-.55,-.35),handxl=(-.1,-.75,-.65),handr=(1.00,.30,-1.85),elbr=(.6,.9,-.4),handdr=(.75,-.15,-.40),handxr=(.1,-.75,-.65),regard=(.1,-.2))
    met(s,O,G,'petit_frere',2,P,RI,*K,prep=mains('ecartee','ecartee',((-.75,-.25,-.60),(.15,-1.,.10)),((.80,-.20,-.50),(-.15,-1.,.10))),carrure=GROS['petit_frere']); b=(K[0]+.95,K[1]-2.50,.64); s.ball(b,(.4,.2,.6)); G['ballon']=VC.boule(b,.64)
    P=dict(yaw=-.12,hip=(0,.35,-4.72),hipr=(-.32,0,0),chest=(.12,0,-.10),head=(-.05,.05,.10),footl=(-.75,-2.5,0,0,-.30),footr=(.80,-3.4,0,-.35,.25),kneel=(-.30,-.25,1.),kneer=(.25,-.35,1.),handl=(-.72,.45,-2.78),handr=(.82,-1.05,.12),elbl=(-1,.6,.1),elbr=(.35,.3,-1),handdl=(-.75,-.45,-.22),handdr=(.75,-.45,-.22),handxl=(0,-.25,-1),handxr=(0,-.25,-1))
    met(s,O,G,'enzo',3,P,'surprise',8.55,6.,prep=mains('posee','ecartee',((-1.,-.40,-.16),(-.10,-.25,-1.)),((.22,-.10,1.),(-.12,-1.,.10))),carrure=GROS['enzo'])
    P=dict(yaw=-.55,hip=(.45,.1,-.75),hipr=(.05,-.22,0),chest=(.12,-.30,.55),head=(.02,.15,.35),footl=(-1.10,.25,0,0,-.30),footr=(1.75,-.45,0,0,.40),handl=(-2.0,-.5,-.7),elbl=(-.3,1,-.5),handr=(1.75,.3,-1.55),elbr=(.3,1,-.3))
    met(s,O,G,'karim',4,P,'surprise',9.9,29.,prep=mains('ecartee','ecartee'))
    P=dict(yaw=1.15,hip=(0,.75,-.85),hipr=(.45,0,0),chest=(.62,0,0),head=(-.42,.0,-.25),footl=(-.62,.15,0,0,-.20),footr=(.62,-.10,0,0,.20))
    met(s,O,G,'moussa',5,P,SOUF,.75,19.,prep=genoux)
    s.lights((1,4,7),(0,1),.75); return dict(cam=(1.6,-34.,10.2),to=(1.5,4.,4.75),lens=28,trait=.30,scene='nuit',loin=('karim','moussa','enzo','petit_frere'))
SOUF=dict(bi=.05,bo=-.02,bl=.02,lu=.34,ll=.16,mw=.19,mo=.15,ol=1.2,teeth=0,cl=-.02,cr=-.02,jaw=.26,nas=.5)          # essoufflé : bouche ouverte, paupières lourdes
RI=dict(bi=.02,bo=.01,ba=.25,lu=.16,ll=.24,mw=.262,mo=.120,ol=1.30,teeth=1,cl=.050,cr=.054,grin=.5,jaw=.22,nas=.3)
def sans_traits(st,cc,HD,i=1,k=1.):
    """aucun trait d'encre autour des sourcils, des tempes et du bouc : seuls la silhouette et les lunettes gardent leur contour (demande de Kilyan, 26/12)"""
    base=st.edges; Hi=np.linalg.inv(np.array(HD,float))
    def edges(p,s_):
        r=list(base(p,s_)); idx=np.round(p['Object Index']); h,w=idx.shape; z=np.minimum(p['Depth'],900).astype(np.float32); y,x=np.mgrid[0:h,0:w].astype(np.float32); f=cc['lens']/24*h; d=np.stack([(x+.5-w/2)/f,-(y+.5-h/2)/f,-np.ones_like(x)],-1); P=cc['cam'][:3,3]+z[...,None]*(d@cc['cam'][:3,:3].T); l=P@Hi[:3,:3].T+Hi[:3,3]
        m=(idx//10==i)&(idx<90); bo=cv2.dilate((~m).astype(np.uint8),np.ones((9,9),np.uint8))>0; X,Z=np.abs(l[...,0]),l[...,2]; lun=cv2.dilate((idx==i*10+3).astype(np.uint8),np.ones((5,5),np.uint8))>0
        q=m&~bo&((X<1.0)&(Z>.12)&(Z<.62)&~lun|(X<.80)&(Z<-.95)&(Z>-1.80)&(idx%10<=2)|(X<.5)&(Z<-.40)&(Z>-.53)); g=1-cv2.GaussianBlur(q.astype(np.float32),(0,0),1.); 
        for j in(0,1): r[j]=(r[j]*g).astype(np.float32)
        return tuple(r)
    def double(p,s_):
        """calcul en double : les traits intérieurs (doigts, cravate, col) sont cherchés à la taille normale, sinon ils disparaissent ; bords lissés"""
        a=edges(p,s_); h,w=p['Object Index'].shape
        if w<2000: return a
        b=edges({n:(v[::2,::2] if isinstance(v,np.ndarray) and v.ndim>1 and v.shape[0]==h else v) for n,v in p.items()},s_); lisse=lambda v:np.clip(cv2.GaussianBlur(cv2.resize(v.astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR),(0,0),1.3)*1.35,0,1); I_x=np.round(p['Object Index']); ou=cv2.erode(((I_x//10==i)&(I_x%10!=9)|(I_x==98)).astype(np.uint8),np.ones((3,3),np.uint8)); ou=ou*(1-cv2.dilate((I_x==i*10+9).astype(np.uint8),np.ones((9,9),np.uint8)))          # seulement sur le perso proche, jamais sur la spirale ni le décor
        return tuple(np.maximum(x,lisse(y)*ou).astype(np.float32) for x,y in zip(a,b))
    st.edges=double; return st
def veste_egale(p,i=1,force=.50):
    """les ombres portées sur la veste (bras, carnet) sont adoucies avant le style : plus de tache violette ni de bord droit"""
    I=np.round(p['Object Index']); m=(I==i*10+4)
    if m.sum()<50: return p
    C=p['Combined'].copy(); al=np.maximum(p['Diffuse Color'][...,:3],.01); r=np.maximum(C[...,:3],0)/al; l=r@np.float32([.2126,.7152,.0722]); c=np.median(r[m&(l>=np.percentile(l[m],45))],0); w=m.astype(np.float32); sg=.006*I.shape[0]; bl=cv2.GaussianBlur(r*w[...,None],(0,0),sg)/np.maximum(cv2.GaussianBlur(w,(0,0),sg),.05)[...,None]; C[m,:3]=(al*(c*force+bl*(1-force)))[m]; p['Combined']=C; return p
def poils_nets(im,P0,L,H,cc,HD,i=1):
    """moustache et bouc du recruteur : les poils sont effacés, puis redessinés à l'encre, fins et nets, comme sur sa planche (27/12) : deux traits effilés qui suivent sa lèvre, un petit bouc aux bords lisses"""
    I=np.round(P0['Object Index']); em=P0['Emission'][...,:3].sum(-1); g=lambda a:cv2.resize(a.astype(np.float32),(L,H),interpolation=cv2.INTER_LINEAR); u=L/1080; Hd=np.array(HD,float); Hi=np.linalg.inv(Hd); h,w_=I.shape; f_=cc['lens']/24*h; R,T=cc['cam'][:3,:3],cc['cam'][:3,3]
    vu=lambda p:(lambda d:(A(w_/2+d[0]/-d[2]*f_,h/2-d[1]/-d[2]*f_)*L/w_,-d[2]))((Hd[:3,:3]@A(*p)+Hd[:3,3]-T)@R); c0,dz=vu((0,-.6,-.8)); sc=f_*np.linalg.norm(Hd[:3,0])/dz*L/w_; q=int(1.1*sc); x0,y0=[max(0,int(v)-q) for v in c0]; z=np.s_[y0:min(H,int(c0[1])+q),x0:min(L,int(c0[0])+q)]          # sc : pixels par unité de tête
    Y,X=np.mgrid[z].astype(np.float32); D_=np.stack([((X+.5)*w_/L-w_/2)/f_,-((Y+.5)*h/H-h/2)/f_,-np.ones_like(X)],-1); l=(T+cv2.resize(np.minimum(P0['Depth'],900).astype(np.float32),(L,H),interpolation=0)[z][...,None]*(D_@R.T))@Hi[:3,:3].T+Hi[:3,3]; lx,lz=l[...,0],l[...,2]
    B_=lambda a,s_:cv2.GaussianBlur(a,(0,0),s_); m=g((em>.0015)&(em<.12)&(I==i*10+1))[z]*(np.abs(lx)<.5)*(lz<-.42)*(lz>-1.6); k=g((I==i*10+1)&(em<.0015))[z]; J=im[z].copy()
    la=cv2.dilate(m,np.ones((int(3*u)|1,)*2,np.uint8)); w=((k>.9)&(la<.05)).astype(np.float32); f=B_(J*w[...,None],3*u)/np.maximum(B_(w,3*u),1e-3)[...,None]; ef=np.clip(B_(la,.7*u),0,1)*np.clip(B_(w,3*u)/.05,0,1); J=J*(1-ef[...,None])+f*ef[...,None]; t=np.zeros_like(m); co=np.float32([.10,.075,.075])
    axe=next((q['axe'] for q in cc.get('persos',()) if q['id']==i and q.get('axe') is not None),None); mo=(m>.3)&(lz>-.88)
    if axe is not None:          # une seule moustache, d'un bout à l'autre, d'après la vraie ligne du perso : elle ne se coupe jamais quand la bouche s'ouvre (28/12)
        N_=81; T_=np.linspace(-1,1,N_); X3=np.stack([np.interp(T_,np.linspace(-1,1,len(axe)),axe[:,j]) for j in range(3)],1); X3[:,2]+=-.050*np.abs(T_)**2.6+.010*np.exp(-(T_/.10)**2)*-1; Q=[vu(x) for x in X3]; xy=np.array([q[0] for q in Q])-A(x0,y0); pr=np.array([q[1] for q in Q]); a=np.abs(T_); ep=sc*.026*np.interp(a,[0,.06,.22,.45,.75,1],[.50,.66,1.,.98,.60,.12]); S=8; Z=g(np.minimum(P0['Depth'],900))[z]; ec=float(np.linalg.norm(Hd[:3,0]))
        for j in range(N_-1):
            f1=np.zeros((t.shape[0]*4,t.shape[1]*4),np.uint8); cv2.line(f1,tuple(int((v+.5)*4*S) for v in xy[j]),tuple(int((v+.5)*4*S) for v in xy[j+1]),255,max(1,int(round(8*ep[j]))),cv2.LINE_AA,3); f1=cv2.resize(f1,(t.shape[1],t.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255          # quatre fois plus grand puis réduit : bords lisses
            t=np.maximum(t,f1*np.clip((Z-pr[j]+.16*ec)/(.03*ec),0,1))
    else:
        for sd in(-1,1):          # moustache : un trait effilé de chaque côté
            n=[]
            for a in np.linspace(.03,.23,11):
                v=mo&(np.abs(lx*sd-a)<.012)
                if v.sum()>=2: n.append((a,X[v].mean(),Y[v].mean()))
            if len(n)<6: continue
            n=np.array(n); v=(np.linspace(.022,.262,60)); fx,fy=np.polyfit(n[:,0],n[:,1],2),np.polyfit(n[:,0],n[:,2],2); tt=(v-.022)/.24; px,py=np.polyval(fx,v)-x0,np.polyval(fy,v)-y0+sc*(.050*tt**2.2-.006); r=sc*.024*np.interp(tt,[0,.12,.35,.7,1],[.55,.95,1.,.62,.12]); S=8
            for a in range(59): cv2.line(t,(int(px[a]*S),int(py[a]*S)),(int(px[a+1]*S),int(py[a+1]*S)),1.,max(1,int(round(2*r[a]))),cv2.LINE_AA,3)
    c=((m>.3)&(lz<=-.88)).astype(np.float32); s_=max(1.2*u,.032*sc); c=B_(cv2.morphologyEx(c,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(.10*sc)|1,)*2)),s_); bo=np.clip((c-.66)/.14+.5,0,1); de=np.clip((c-.88)/.2+.5,0,1)[...,None]
    J=J*(1-.96*bo[...,None])+.96*bo[...,None]*(co*(1-de)+np.float32([.215,.185,.185])*de); t=np.clip(t,0,1)[...,None]*.96; im[z]=J*(1-t)+co*t; return im
def infos(n,p,f):
    q=encrage.infos(p,f)
    if n=='recruteur': q['ombre_douce']=1.
    return q
if __name__=='__main__' and sys.argv[1]=='loin':          # style d'un perso éloigné, dans son propre programme (mémoire)
    import loupe; T,i,n=sys.argv[2],int(sys.argv[3]),sys.argv[4]; loupe.styler(T,(i,),float(sys.argv[5]),{i:encre(n)}); print('loupe',n)
elif __name__=='__main__':
    import subprocess,loupe
    q,out=sys.argv[1:3]; div=float(sys.argv[3]) if len(sys.argv)>3 else 2; ech=int(sys.argv[4]) if len(sys.argv)>4 else 14; L1,H1=1080,1920; S2=2 if div==.5 else 1; L,H=L1*S2,H1*S2; s=scene(ech); O=[]; G={}; c=globals()[q](s,O,G)
    if q=='bus': G['bus']=VC.objets([o for o in bpy.data.objects if o.name.split('.')[0] in('battant','marche','poteaua','bordure','panneau')])
    VC.verifie(G)
    if div==0: raise SystemExit
    s.camera(c['cam'],c['to'],c['lens']); T=D+q; div=int(max(1,div)); GA='garde' in sys.argv; cc=s.render(T+'.exr',L//div,H//div) if not GA else (bpy.context.view_layer.update(),dict(cam=np.array(s.cam.matrix_world),lens=s.cam.data.lens))[1]; d=float(np.linalg.norm(A(*c['cam'])-A(*c['to'])))
    cc.update(focus=d,petit=.4,recul=d,trait=c['trait'],finesse=.5,trames=.35,bras_clairs=.75,encrage=dict(scene=c['scene'],peau='simple'),persos=[infos(n,p,f) for n,_,p,f in O]); st=commun5.style_propre(V3.StyleG(sans_traits(propre(style(L,H,seuils={i:encre(n) for n,i,_,_ in O})),cc,O[0][2].HD))); Z=[]
    if c.get('loin') and 'sans' not in sys.argv:
        bx=loupe.boites({n:g for n,g in G.items()},c['cam'],c['to'],c['lens'],L1,H1)
        for n in c['loin']:
            i=next(i for m,i,_,_ in O if m==n); b=loupe.reunir(bx[n],bx['ballon']) if n=='petit_frere' else bx[n]; GA or loupe.rendre(s,cc,b,L1,H1,T+'_'+n,16); Z.append((n,i)); print('loin',n,b,flush=True)
    p=veste_egale(st.load(T+'.exr')); im=st.cl(st.grade(p,cc,3)); b=st.st; P0=b.load(T+'.exr'); idx=np.round(cv2.resize(P0['Object Index'].astype(np.float32),(L,H),interpolation=0)); proche=((idx//10==1)&(idx<90))|(idx==98)
    HA=(city.HALOS if q=='carnet' else [] if q=='main' else [((x,61,17.8),6,.5,'#ffd98a') for x in(-30,30,58)])
    for h in HA: im=halo(b,im,P0,cc,L,H,*h)
    z=np.minimum(P0['Depth'],900).astype(np.float32); I0=np.round(P0['Object Index']); mv=(I0==14)|(I0==98); K3=np.ones((1+2*S2,)*2,np.uint8); tr=((cv2.dilate(np.where(mv,z,0),K3)-z>.16)&(I0==14)&(cv2.erode((I0//10==1).astype(np.uint8),K3)>0)).astype(np.uint8); n_,lb,sta,_=cv2.connectedComponentsWithStats(tr,connectivity=8); tr=np.isin(lb,[j for j in range(1,n_) if sta[j,4]>.010*H//div*2 and sta[j,2]>.018*L//div]).astype(np.float32); tr=cv2.resize(cv2.GaussianBlur(cv2.dilate(tr,np.ones((2,2),np.uint8)) if S2==1 else tr,(0,0),.7),(L,H))[...,None]*.85; im=im*(1-tr)+np.float32([.09,.08,.17])*tr          # contour du bras quand il passe devant la veste (même matière : le style ne le voit pas)
    np.savez('/tmp/r1/avant_%s.npz'%q,im=np.uint8(np.clip(im,0,1)*255),HD=np.array(O[0][2].HD),cam=cc['cam'],lens=cc['lens'])
    im=poils_nets(im,P0,L,H,cc,O[0][2].HD)
    del p,P0,st,b; im=np.clip(im,0,1).astype(np.float32); im=cv2.resize(im,(L1,H1),interpolation=cv2.INTER_AREA) if S2>1 else im; proche=cv2.resize(proche.astype(np.float32),(L1,H1),interpolation=cv2.INTER_AREA)>.3; im1=im.copy()
    for n,i in Z: subprocess.run([sys.executable,os.path.abspath(__file__),'loin',T+'_'+n,str(i),n,str(c['trait'])],check=True); im=loupe.poser(im,T+'_'+n)
    if Z: m=cv2.GaussianBlur(cv2.dilate(proche.astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),.8)[...,None]; im=im*(1-m)+im1*m          # le perso du premier plan reste devant
    cv2.imwrite(out,np.uint8(np.clip(im,0,1)*255)[...,::-1],[1,95]); print(out)
