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
from mouvement import *; from mouvements import enchainer,course; import env; from env import texmat,quad,boxo; from vieux import tube; import bpy; from mathutils import Matrix; from PIL import Image,ImageDraw,ImageFont; ANT=D3+'/polices/Anton-Regular.ttf'; lin=B.lin; mt=lambda n,c,**k:B.mat('d_'+n,c,**k); ZT=0.
s=scene(ECH); M=perso('mehdi',1); src=open(ICI0+'/../reveillon3d/decor.py').read(); exec(src[src.index('def tour('):src.index('# --- murs')],globals()); src=open(ICI0+'/decor.py').read(); exec(src[src.index('def buche('):src.index('BU=[')],globals()); av=set(bpy.data.objects); BU=buche(0,0,0); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in av and o.name.startswith('ass')]; REL=[o.matrix_world.copy() for o in BU]
src=open(ICI0+'/plans.py').read(); exec(src[src.index('def ventre('):src.index('def cache(')],globals())
a=Acteur(M,(0.,20.),enchainer([course.sprint(10,expression='effort',balle=False)])); T0=1.; cl=[T0+i for i in range(NB)]; lag=a.simule(T0-4,T0+NB+.5,cl); w=int(ARG[1])
for k in ([int(q) for q in ARG[2].split(',')] if len(ARG)>2 else range(NB)):
    if os.path.exists(FIC(k,'pkl')) and len(ARG)<3: continue
    t=T0+k; g=1.95*min(1,max(0.,1-(k-5)/13.)); ventre(g*(1+.10*math.sin(k*1.9))); q=a.P(t); f=M.expr('effort') if k<K0+4 else M.expr('joie'); f.update(gx=0.,gz=0.); q['face']=f; M.pose(dict(q,lag=lag[t]))
    y=20-a.T('pf',t); u=max(0,k-K0)/float(NB-K0); P=(2.1+3.3*u,y+1.0+5.*u,6.3+8.5*u-5.2*u*u)                                   # la bûche s'éloigne en tournant
    for o,m in zip(BU,REL): o.hide_render=k<=K0; o.matrix_world=Matrix.Translation(P)@Matrix.Rotation(.75,4,'X')@Matrix.Rotation(.35+(k-K0)*.42,4,'Y')@Matrix.Rotation(-.25,4,'Z')@Matrix.Scale(1.45,4)@m
    to=A(.5,y,6.07); cam=to+A(-4.6,-15.5,-1.9); s.camera(tuple(cam),tuple(to),26.8,.04); s.lights((0,y,6),(.2,1),.95); tt=_t.time(); cc=s.render(FIC(k,'exr'),w,w*16//9); cc.update(focus=16,petit=.5,lisse=0.); pickle.dump(cc,open(FIC(k,'pkl'),'wb')); print('DESSIN C',k,round(_t.time()-tt,1),flush=True)
