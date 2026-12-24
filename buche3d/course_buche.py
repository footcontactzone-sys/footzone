"""« toi tu cours, et la bûche elle part » : Mehdi sprinte au city, son ventre fond et la bûche s'envole derrière lui.
python3 course_buche.py DOSSIER LARGEUR [dessins] [--ech 9]   puis   python3 course_buche.py DOSSIER style"""
import sys,os,math,pickle,time as _t; ICI0=os.path.dirname(os.path.abspath(__file__)); D3=ICI0+'/../3d'; ARG=sys.argv[1:]; ECH=9
if '--ech' in ARG: q=ARG.index('--ech'); ECH=int(ARG[q+1]); del ARG[q:q+2]
DOS=os.path.abspath(ARG[0]); os.makedirs(DOS,exist_ok=True); FIC=lambda k,e:DOS+'/C%d.%s'%(k,e); NB,K0=28,11
os.chdir(D3+'/persos/groupe2'); sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos',D3]
from voir2 import *
if ARG[1]=='style':
    st=style(1080,1920,{1:.085})
    for k in range(NB):
        if os.path.exists(FIC(k,'pkl')) and not (os.path.exists(FIC(k,'jpg')) and os.path.getmtime(FIC(k,'jpg'))>os.path.getmtime(FIC(k,'pkl'))): im=st.grade(st.load(FIC(k,'exr')),pickle.load(open(FIC(k,'pkl'),'rb')),k+3); cv2.imwrite(FIC(k,'jpg'),np.uint8(np.clip(im,0,1)*255+.5)[...,::-1],[1,96]); print('STYLE',k,flush=True)
    sys.exit()
from mouvement import *; from mouvements import enchainer,trot; import expressions,encrage; import env; from env import texmat,quad,boxo; from vieux import tube; import bpy; from mathutils import Matrix; from PIL import Image,ImageDraw,ImageFont; ANT=D3+'/polices/Anton-Regular.ttf'; lin=B.lin; mt=lambda n,c,**k:B.mat('d_'+n,c,**k); ZT=0.
s=scene(ECH); M=perso('mehdi',1); src=open(ICI0+'/../reveillon3d/decor.py').read(); exec(src[src.index('def tour('):src.index('# --- murs')],globals()); src=open(ICI0+'/decor.py').read(); exec(src[src.index('def buche('):src.index('BU=[')],globals()); av=set(bpy.data.objects); BU=buche(0,0,0); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in av and o.name.startswith('ass')]; REL=[o.matrix_world.copy() for o in BU]
src=open(ICI0+'/plans.py').read(); exec(src[src.index('def ventre('):src.index('def cache(')],globals())
# il souffre un peu, il n'est pas énervé : sourcils relevés au milieu, il serre les dents puis il souffle (cycle de 8 dessins, comme la foulée)
SERRE=dict(bi=.15,bo=-.065,ba=-.1,lu=.30,ll=.28,mw=.24,mo=.12,ol=1.05,teeth=2,grin=.5,cl=-.02,cr=-.03,jaw=.40,nas=.5); SOUFFLE=dict(bi=.15,bo=-.07,ba=0.,lu=.20,ll=.20,mw=.155,mo=.14,ol=1.1,jaw=.38,cl=-.02,cr=-.02,moue=.2)
def peine(k): return SERRE if k%8<4 else SOUFFLE
from mathutils.bvhtree import BVHTree
def cordons():
    """les cordons restent posés SUR le sweat (sinon ils rentrent dedans quand le buste ou le ventre bouge, et il reste des points noirs)"""
    q=next(q for q in M.skinned if q['o'].name.split('.')[0]==M.n+'top'); me=q['o'].data; V=B.getv(q['o']).reshape(-1,3)
    if 'F_' not in q: ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); q['F_']=ix.reshape(-1,4)
    F=q['F_']; fr=V[F].mean(1); C=np.array(M.B['chest']); av=(fr-C[:3,3])@C[:3,:3]; ok=(av[:,1]<-.05)&(np.abs(av[:,0])<.95)&(av[:,2]>5.3); T=BVHTree.FromPolygons(V.tolist(),F[ok].tolist()); fw=C[:3,:3]@A(0,-1,0)
    P=B.getv(CORD[0]['o']).reshape(2,5,8,3).mean(2).astype(float); W=[]
    for c in (0,1):                                                              # ligne du cordon refaite en 30 points : elle suit le tissu, même par-dessus le ventre
        L=PchipInterpolator(range(5),P[c])(np.linspace(0,4,30)); lc=(L-C[:3,3])@C[:3,:3]; lc[:,0]=np.clip(lc[:,0],*((-.30,-.12) if lc[0,0]<0 else (.12,.30))); L=lc@C[:3,:3].T+C[:3,3]          # chaque cordon reste de son côté, bien droit
        d=np.array([(lambda h:(np.array(h)-p)@fw if h is not None else -9.)(T.ray_cast(Vector(p+fw*3.),Vector(-fw))[0]) for p in L]); d=np.maximum(d+.050,0); d=np.maximum(d,np.convolve(np.pad(d,2,mode='edge'),np.ones(5)/5,'valid')); Q=L+d[:,None]*fw; ar=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; Q=np.stack([np.interp(np.linspace(0,min(ar[-1],1.15),30),ar,Q[:,j]) for j in range(3)],1); W.append(B.sweep(Q,np.r_[np.full(26,.030),np.full(4,.040)],None,8,tuple(fw)))
    B.setv(COR2,np.vstack(W))
from scipy.interpolate import PchipInterpolator; from mathutils import Vector; CORD=[q for q in M.skinned if 'cord' in q['o'].name.lower()]; COR2=B.tubes([(np.c_[np.zeros(30),np.zeros(30),np.linspace(8,7,30)],np.full(30,.03)),(np.c_[np.ones(30),np.zeros(30),np.linspace(8,7,30)],np.full(30,.03))],CORD[0]['o'].data.materials[0],'cordons2',CORD[0]['o'].pass_index); CORD[0]['o'].hide_render=True
a=Acteur(M,(0.,20.),enchainer([trot.clip(10,expression='neutre')])); T0=1.; SCENE='nuit'; cl=[T0+i for i in range(NB)]; lag=a.simule(T0-4,T0+NB+.5,cl); w=int(ARG[1])
for k in ([int(q) for q in ARG[2].split(',')] if len(ARG)>2 else range(NB)):
    if os.path.exists(FIC(k,'pkl')) and len(ARG)<3: continue
    t=T0+k; g=1.95*min(1,max(0.,1-(k-5)/13.)); ventre(g*(1+.10*math.sin(k*1.9))); q=a.P(t); f=dict(peine(k) if k<K0+4 else M.expr('joie')); f.update(gx=0.,gz=0.,clin=1. if k in(6,20) else f.get('clin',0.)); q['face']=f; M.pose(dict(q,lag=lag[t])); cordons()
    y=20-a.T('pf',t); u=max(0,k-K0)/float(NB-K0); P=(2.1+3.3*u,y+1.0+5.*u,6.3+8.5*u-5.2*u*u)                                   # la bûche s'éloigne en tournant
    for o,m in zip(BU,REL): o.hide_render=k<=K0; o.matrix_world=Matrix.Translation(P)@Matrix.Rotation(.75,4,'X')@Matrix.Rotation(.35+(k-K0)*.42,4,'Y')@Matrix.Rotation(-.25,4,'Z')@Matrix.Scale(1.45,4)@m
    to=A(.5,y,6.07); cam=to+A(-4.6,-15.5,-1.9); s.camera(tuple(cam),tuple(to),26.8,.04); s.lights((0,y,6),(.2,1),.95); tt=_t.time(); cc=s.render(FIC(k,'exr'),w,w*16//9); cc.update(focus=16,petit=.5,lisse=0.,recul=float(np.linalg.norm(cam-to)),encrage=dict(scene=SCENE),persos=[encrage.infos(M,f)]); pickle.dump(cc,open(FIC(k,'pkl'),'wb')); print('DESSIN C',k,round(_t.time()-tt,1),flush=True)
