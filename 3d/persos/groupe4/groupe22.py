"""Les 22 persos ensemble, style normal (encrage moyen, trait -50 %).
python3 groupe22.py rang R [largeur]   (R = 1 à 4, du fond vers l'avant : un programme par rang, 22 persos ne tiennent pas ensemble en mémoire)
python3 groupe22.py style SORTIE.jpg   met chaque rang en style, puis empile les rangs"""
import sys,os; I4=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[I4,I4+'/../groupe3',I4+'/../groupe2',I4+'/../filles',I4+'/../../decors',I4+'/../..']
from voir3 import *; import bpy,importlib,encrage,pickle,finition,expressions,verif_croise as VC
W_=int(os.environ.get('LARG',3300)); H_=W_*7//11; YC=47.; CX=.112; RY={1:14.2,2:6.8,3:-.8,4:-8.}; TR,FI=.13,.42; CAM=((0,-YC,24.5),(0,.6,4.35),54.); GEO='/tmp/g22_geo/'; E_=expressions.E; T='/tmp/g22_%d'
DET=dict(bi=.0,bo=.02,bl=-.02,br=.03,ba=.1,lu=.20,ll=.10,mw=.225,cl=.030,cr=.066,grin=.2); RIRE=dict(bi=.02,bo=.01,ba=.25,lu=.16,ll=.24,mw=.262,mo=.120,ol=1.30,teeth=1,cl=.070,cr=.074,grin=.5,jaw=.22,nas=.3)
SOUR=dict(bi=.035,bo=.015,ba=.3,lu=.15,ll=.22,mw=.262,cl=.078,cr=.086,grin=.45,nas=.2)          # sourire bouche fermée, bien lisible de loin
b=dict(handl=(-.58,-.12,-3.08),handr=(.58,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22)); M=lambda c:dict(importlib.import_module(c).SITU); HANCHE=dict(handl=(-.42,-.16,-2.12),elbl=(-1,.30,-.05),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3)); HANCHR=dict(handr=(.42,-.16,-2.12),elbr=(1,.30,-.05),mainr='poing',handdr=(-.75,-.30,-.45),handxr=(-.2,-.9,.3))
SALUT=dict(handl=(-.72,-.75,.95),elbl=(-1,.2,-.7),mainl='ouverte',handdl=(-.15,-.10,1),handxl=(.1,-1,0)); POING=dict(handr=(.62,-.85,1.00),elbr=(1,.2,-.7),mainr='poing',handdr=(.05,-.15,1),handxr=(-.1,-1,0)); DOSM=dict(handl=(-.30,.82,-2.35),elbl=(-1,.5,0),handr=(.30,.82,-2.35),elbr=(1,.5,0))
import chemin
R={1:dict(sofiane=(SOUR,dict(yaw=.16)),moussa=('mur',dict(M('moussa'),yaw=.08)),hugo=(RIRE,dict(yaw=.02,head=(-.03,.05,-.04),**HANCHR)),ibrahim=(SOUR,dict(yaw=-.03)),ancien=('joie',dict(yaw=-.10,head=(-.05,-.05,.04))),rayan=('concentration',dict(yaw=-.18,head=(.02,.02,0)))),
   2:dict(karim=(dict(RIRE,bi=.035,bo=.02),dict(yaw=.18,head=(.02,-.04,.04))),aminata=('contente',dict(yaw=.10,head=(-.02,.05,-.03))),wei=(SOUR,dict(yaw=0.,head=(-.02,-.04,.03),**DOSM)),theo=(SOUR,dict(yaw=-.08,mainl='poing',handl=(-.70,-.25,-3.0),head=(.0,.06,-.05))),kevin=(dict(SOUR,bi=.05),dict(yaw=-.18,head=(-.02,-.05,.05)))),
   3:dict(ravi=(RIRE,dict(yaw=.18,head=(-.03,-.05,.04))),samira=('contente',dict(yaw=.12,head=(0,.04,-.03))),mathis=(dict(RIRE,bi=.04),dict(HANCHE,**HANCHR,yaw=.05,head=(-.02,.05,-.03))),lucas=('timide',dict(yaw=-.02,head=(.03,.05,-.05),**DOSM)),yanis=('joie',dict(yaw=-.10,head=(-.03,-.06,.05))),jordan=('mdr',dict(yaw=-.18,head=(-.08,-.03,.04)))),
   4:dict(bilal=('provocation',dict(yaw=.16,head=(-.02,-.05,.05),hipr=(0,.04,.04),chest=(-.02,-.03,-.03),footl=(-.55,.20,0,0,-.25),footr=(.62,-.35,0,0,.20))),mehdi=(E_['malin'],dict(yaw=.08,chest=(-.03,.03,-.04),head=(-.04,.04,-.05))),ines=('contente',dict(yaw=0.,head=(-.03,.04,.02))),enzo=(dict(RIRE,mo=.10,bi=.0),dict(yaw=-.08,head=(-.02,-.06,.05))),nassim=('joie',dict(yaw=-.20,head=(-.04,-.03,.03),**chemin.BRAS_BALLON2)))}
def place(r,i): n=len(R[r]); return ((i-(n-1)/2)*CX*(RY[r]+YC),RY[r])
def poser(s,p,c,e,k,loc):
    f=p.expr(e); P={**b,**p.c.get('pose0',{}),**k,'loc':(*loc,0),'face':f}; p.pose(attrape(p,P))
    if c=='nassim': chemin.ballon_sous_le_bras(p,s,P,centre=chemin.CENTRE2)
    return f
def scene_geo():
    G={}
    for r in R:
        for i,c in enumerate(R[r]):
            x,y=place(r,i); G[c]=VC.deplace(VC.charge(GEO+c+'.npz'),x,y)
            if c=='nassim': G['ballon']=VC.boule(np.load(GEO+'ballon.npy')+[x,y,0],.64,tenu=c)
    return G
if sys.argv[1]=='geo':                                                             # volumes de chaque perso dans sa pose, à garder pour la vérification : geo [cles…]
    os.makedirs(GEO,exist_ok=True); s=scene(1)
    for r in R:
        for c,(e,k) in R[r].items():
            if sys.argv[2:] and c not in sys.argv[2:]: continue
            p=perso(c,1); poser(s,p,c,e,k,(0,0)); VC.sauve(VC.capture(p),GEO+c+'.npz'); c=='nassim' and np.save(GEO+'ballon.npy',np.array(s.E.ball.matrix_world)[:3,3])
            for o in p.tout(): bpy.data.objects.remove(o)
            p.skinned.clear(); bpy.data.orphans_purge(do_recursive=True); print(c,flush=True)
    raise SystemExit
if sys.argv[1]=='verif':                                                           # rien ne se traverse, tout le monde en entier, espace entre voisins du premier rang
    G=scene_geo(); q=VC.verifie(G); M=VC.ecran(G,*CAM,1100,700); T_=sum(M[n].astype(int) for n in M)
    for n,m in M.items():
        y,x=np.nonzero(m)
        if min(x.min(),y.min(),1099-x.max(),699-y.max())<8: print('TROP AU BORD',n,x.min(),y.min(),1099-x.max(),699-y.max())
    M['nassim']|=M['ballon']; f=list(R[4]); print('espace au premier rang (pixels sur 1100) :',[(f[i],f[i+1],round(VC.espace(M[f[i]],M[f[i+1]]),1)) for i in range(len(f)-1)])
    im=np.zeros((700,1100,3),np.uint8); im[:]=(60,140,40)
    for i,c in enumerate([c for r in R for c in R[r]]): im[M[c]>0]=cv2.cvtColor(np.uint8([[[i*41%180,150,120+(i%3)*50]]]),cv2.COLOR_HSV2BGR)[0,0]; im[(cv2.dilate(M[c],np.ones((3,3)))>0)&(M[c]==0)]=0
    cv2.imwrite('/tmp/g22_verif.png',im); raise SystemExit(len(q))
if sys.argv[1]=='rang':
    r=int(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 2200; s=scene(int(os.environ.get('N',14))); y=RY[r]; n=len(R[r]); O=[]; s.ball((0,-900,0))
    for i,(c,(e,k)) in enumerate(R[r].items()):
        p=perso(c,i+1)
        for o in p.face.parts:
            if any(o.name.split('.')[0].endswith(q) for q in('dh','db','fond')): o.pass_index=(i+1)*10+1          # vu de loin : pas d'encre entre les dents
        f=poser(s,p,c,e,k,place(r,i)); O.append((p,f)); print(c,flush=True)
    s.camera(*CAM); s.lights((0,-1,8),(0,1),1.5); s.key.data.size=8; [setattr(l.location,'y',l.location.y+{1:15.7,2:8.2,3:1.4,4:-3}[r]) for l in(s.r1,s.r2)]
    cc=s.render(T%r+'.exr',w,w*H_//W_); cc['pieds']=[np.array(p.world['a',sd])*[1,1,0] for p,_ in O for sd in(-1,1)]; cc.update(focus=46,petit=.55,recul=46.,encrage=dict(scene='nuit'),persos=[encrage.infos(p,f) for p,f in O],seuils={i+1:encre(c) for i,c in enumerate(R[r])},filles=tuple(i+1 for i,c in enumerate(R[r]) if c in FILLES)); pickle.dump(cc,open(T%r+'.pkl','wb')); print('fini',flush=True)
elif sys.argv[1]=='style1':                                                        # un rang mis en style par programme (mémoire)
    if 1:
        r=int(sys.argv[2])
        cc=pickle.load(open(T%r+'.pkl','rb')); cc.update(trait=TR,finesse=FI,bras_clairs=.85,lumiere=(-.50,-.80,.55)); F=cc['filles']; st=propre(style(W_,H_,cc['seuils'],doux=F)); idx=np.round(st.load(T%r+'.exr')['Object Index']); im=np.clip(finition.styler(st,T%r+'.exr',cc,F,3.) if F else st.grade(st.load(T%r+'.exr'),dict(cc,lisse=.6),3),0,1).astype(np.float32)
        cv2.imwrite(T%r+'_s.png',np.uint8(im*255+.5)[...,::-1]); np.savez_compressed(T%r+'_m.npz',m=(((idx>=10)&(idx<90))|(idx==97))); print('rang',r,flush=True)
else:
    import subprocess; out=None
    for r in(1,2,3,4):
        if 'vite' not in sys.argv: subprocess.run([sys.executable,os.path.abspath(__file__),'style1',str(r)],check=True)
        cc=pickle.load(open(T%r+'.pkl','rb')); im=np.float32(cv2.imread(T%r+'_s.png')[...,::-1])/255; m=np.load(T%r+'_m.npz')['m'].astype(np.float32)
        m=cv2.resize(m,(W_,H_),interpolation=cv2.INTER_LINEAR); m=(m>.4).astype(np.uint8); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]
        O_=np.ones((H_//3,W_//3),np.float32); C_=cc['cam']; f_=cc['lens']/24*H_/3; pr=lambda Q:(lambda d,z:(d@C_[:3,0]/z*f_+W_/6,-(d@C_[:3,1])/z*f_+H_/6))(Q-C_[:3,3],-((Q-C_[:3,3])@C_[:3,2]))          # ombres au sol : contact sous chaque pied, et une grande douce derrière
        for j,Q in enumerate(cc['pieds']):
            for dx,dy,rx,ry,a in((.10,-.25,.62,.62,.62),(.75,.75,1.35,1.0,.26)):
                x,y=pr(Q+[dx,dy,0]); x1=pr(Q+[dx+rx,dy,0])[0]; y1=pr(Q+[dx,dy+ry,0])[1]; e_=np.zeros_like(O_); cv2.ellipse(e_,(int(x*16),int(y*16)),(int(abs(x1-x)*16),int(abs(y1-y)*16)),0,0,360,1.,-1,cv2.LINE_AA,4); O_*=1-a*cv2.GaussianBlur(e_,(0,0),abs(x1-x)*(.16 if a>.5 else .32))
        O_=cv2.resize(O_,(W_,H_),interpolation=cv2.INTER_CUBIC)[...,None]; O_=O_+(1-O_)*np.float32([0,.05,.22]); 
        if out is not None: out=out*(O_*(1-pers)+pers)
        else: im=im*(O_*(1-m)+m)
        if out is None: out=im
        else: q=1-pers; mi=np.minimum(out,im)*q+out*(1-q); out=mi*(1-m)+im*m                 # sur le terrain, les ombres des rangs s'additionnent
        pers=m if r==1 else np.maximum(pers,m)
    cv2.imwrite(sys.argv[2],np.uint8(out*255)[...,::-1],[1,95])
