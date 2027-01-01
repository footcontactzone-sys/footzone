"""Images 3D des vidéos du 29/12 au 3/01 (images fixes).
python3 atelier.py DOSSIER city|int          garde les persos chargés ; écrire {"plans":["r_fin"],"w":540,"ech":6} dans DOSSIER/job.json ({"decor":1} : rebâtit l'intérieur ; {"fin":1} : arrête)
python3 atelier.py DOSSIER style [noms]      met en style les images calculées (1080 x 1920, ou PETIT=540)
Chaque plan est contrôlé avant le calcul (verif_croise). Les plans sont dans plans_city.py et plans_int.py (relus à chaque fois)."""
import sys,os,json,time as _t,pickle; ICI_S=os.path.dirname(os.path.abspath(__file__)); D3_S=ICI_S+'/../3d'; ARG_S=sys.argv[1:]; DOS_S=os.path.abspath(ARG_S[0]); MODE_S=ARG_S[1]; os.makedirs(DOS_S,exist_ok=True)
sys.path[:0]=[D3_S+'/scenes',D3_S+'/persos/groupe5',D3_S+'/persos/groupe4',D3_S+'/persos/groupe3',D3_S+'/persos/groupe2',D3_S+'/decors',D3_S+'/objets',D3_S]
FIC_S=lambda p,e:DOS_S+'/%s.%s'%(p,e)
if MODE_S=='style':
    import voir3 as V3; from voir3 import *; import commun5,encrage,style_peau
    from outils import halo; import city
    LS=int(os.environ.get('PETIT',1080)); HS=LS*16//9
    for f in sorted(os.listdir(DOS_S)):
        n=f[:-4]
        if not f.endswith('.pkl') or (ARG_S[2:] and n not in ARG_S[2:]): continue
        if not ARG_S[2:] and os.path.exists(FIC_S(n,'jpg')) and os.path.getmtime(FIC_S(n,'jpg'))>os.path.getmtime(FIC_S(n,'pkl')): continue
        cc=pickle.load(open(FIC_S(n,'pkl'),'rb')); ids=cc['ids']; fem=tuple(i for c,i in ids.items() if c in FILLES); st=propre(style(LS,HS,seuils={i:encre(c) for c,i in ids.items()},doux=fem)); w=V3.StyleG(st); w=commun5.style_propre(w,[i for c,i in ids.items() if c in encrage.SECONDS]+[q['id'] for q in cc.get('persos',()) if q.get('gros_plan')])
        T=FIC_S(n,'exr'); p=w.load(T)
        if cc.get('clarte'):
            R=cc['cam'][:3,:3]; cc.setdefault('lumiere',-.45*R[:,0]+.95*R[:,2]+np.array([0,0,.55])); i=np.round(p['Object Index']); m=((i>=10)&(i<90)&(i%10<=1))[...,None]; c=p['Combined'].copy(); c[...,:3]=np.where(m,c[...,:3]*cc['clarte'],c[...,:3]); p['Combined']=c
        if fem:
            import finition; os.environ['x']='1'; im=finition.styler(st,T,cc,fem,n=3)
        else: im=st.cl(w.grade(p,cc,3))
        if cc.get('halos'):
            P0=st.load(T)
            for h in cc['halos']: im=halo(st,im,P0,cc,LS,HS,*h)
        if 'recruteur' in ids:          # moustache et bouc redessinés à l'encre, comme dans ses images validées
            import recruteur1 as R1_; P0=st.load(T); im=R1_.poils_nets(np.clip(im,0,1).astype(np.float32),P0,LS,HS,cc,cc['HD']['recruteur'],ids['recruteur'])
        im=np.clip(im,0,1).astype(np.float32); cv2.imwrite(FIC_S(n,'jpg'),np.uint8(im*255+.5)[...,::-1],[1,96]); print('STYLE',n,flush=True)
    sys.exit()
import recruteur1 as R1; from recruteur1 import *; import voir3 as V3; from voir3 import *; import garcons as GA,expressions,importlib,commun5,encrage,verif_croise as VC,math; from env import texmat,quad,boxo; from vieux import tube; import bpy; from mathutils import Matrix,Vector; from PIL import Image,ImageDraw,ImageFont; import cv2
A=lambda *a:np.array(a,float); t0=_t.time(); s=scene(8); CITY=MODE_S=='city'; EX=expressions.E; DEC=[]
if CITY: city.lumiere(s)
else:
    for o in list(bpy.data.objects):
        if o.type not in('CAMERA','LIGHT') and o is not s.E.ball: bpy.data.objects.remove(o)
    s.sun.data.energy=0; s.sun2.data.energy=0
PP={}; IDS={}; TR=[0.,0.,0.]
def tr(x,y,z=0.):
    c_,s_=math.cos(TR[2]),math.sin(TR[2]); return (TR[0]+c_*x-s_*y,TR[1]+s_*x+c_*y,z)
def P_(c,**kw):
    """le perso c, chargé une seule fois"""
    if c not in PP:
        i=next(q for q in range(1,9) if q not in IDS.values()); IDS[c]=i; k_=dict(carrure=GROS[c]) if c in GROS else {}; PP[c]=perso(c,i,**dict(k_,**kw)); print('perso',c,i,round(_t.time()-t0),flush=True)
    return PP[c]
def oublie(c):
    import yeux; p=PP.pop(c); IDS.pop(c); L=yeux.TOUS; keep=[q for q in L if q is not p]; L.clear(); [L.add(q) if hasattr(L,'add') else L.append(q) for q in keep]
    for o in p.tout():
        try: bpy.data.objects.remove(o)
        except Exception: pass
    p.skinned.clear(); bpy.data.orphans_purge(do_recursive=True)
def montre_(p,on):
    for o in p.tout():
        if on and 'vis0' in o: o.hide_render=bool(o['vis0'])
        elif not on:
            if 'vis0' not in o: o['vis0']=int(o.hide_render)
            o.hide_render=True
def expr(c,p,e):
    M=importlib.import_module(c) if c in('daronne','daron','petit_frere','gerant','arbitre','recruteur') else None
    if isinstance(e,str) and M is not None and hasattr(M,e): e=getattr(M,e)
    return dict(p.expr(e))
def met(c,P,ex,x,y,z=0.,prep=None):
    """pose le perso c dans la scène"""
    p=P_(c); montre_(p,True)
    for sd in(-1,1):
        for n_,o in p.hand[sd]: o.hide_render=True
    f=expr(c,p,ex); P=dict(P,loc=tr(x,y,z),yaw=P.get('yaw',0.)+TR[2]); g=P.pop('regard',None); f.update(gx=g[0],gz=g[1]) if g else None; P=prep(p,P) if prep else P; P=attrape(p,P); p.pose(dict(P,face=f))
    for o in p.face.parts:
        if any(o.name.split('.')[0].endswith(q) for q in('dh','db','fond')): o.pass_index=IDS[c]*10+1
    G[c]=VC.capture(p); O.append((c,IDS[c],p,f)); return p
def ballon(x,y,z=.64,rot=(.4,.2,.6),tenu=None):
    x,y,z=tr(x,y,z); s.ball((x,y,z),rot); G['ballon']=VC.boule((x,y,z),.64,tenu=tenu)
def bati():
    for o in DEC:
        try: bpy.data.objects.remove(o)
        except Exception: pass
    for n in ('tex_i_',):
        [bpy.data.images.remove(i) for i in list(bpy.data.images) if i.name.startswith(n)]
    [bpy.data.materials.remove(m) for m in list(bpy.data.materials) if m.name.split('.')[0].startswith('i_')]
    DEC.clear(); avant=set(bpy.data.objects); exec(open(ICI_S+'/decor_int.py').read(),globals()); DEC.extend([o for o in bpy.data.objects if o not in avant]); print('décor',len(DEC),flush=True)
print('prêt',round(_t.time()-t0),flush=True)
while True:
    if os.path.exists(DOS_S+'/job.json'):
        _t.sleep(.15); J=json.load(open(DOS_S+'/job.json')); os.remove(DOS_S+'/job.json')
        if J.get('fin'): break
        try:
            if not CITY and (J.get('decor') or not DEC): bati()
            [oublie(c) for c in J.get('oublie',[]) if c in PP]
            exec(open(ICI_S+('/plans_city.py' if CITY else '/plans_int.py')).read(),globals()); w=J.get('w',540); s.S.cycles.samples=J.get('ech',6)
            for q in J['plans']:
                t=_t.time(); O=[]; G={}; [montre_(p,False) for p in PP.values()]; s.ball((0,-900,0)); TR[:]=[0.,0.,0.]; c=globals()[q]() ; bpy.context.view_layer.update(); R_=VC.verifie(dict(G,**{n:VC.objets(L) for n,L in c.get('objets',{}).items()}),dit=False); print('VERIF',q,[(a[0],a[2],a[1],a[3],round(a[5],1)) for a in R_] or 'ok',flush=True)
                if J.get('verif'): continue
                c['cam'],c['to']=tr(*c['cam']),tr(*c['to']); s.camera(c['cam'],c['to'],c['lens'],c.get('roulis',0)); cc=s.render(FIC_S(q,'exr'),w,w*16//9); d=float(np.linalg.norm(A(*c['cam'])-A(*c['to'])))
                cc.update(focus=c.get('focus',d),petit=c.get('petit',.4),recul=d,trait=c.get('trait',.42),finesse=.5,trames=.35,bras_clairs=.75,encrage=dict(scene=c.get('scene','nuit' if CITY else 'jour')),persos=[dict(R1.infos(n,p,f),peau='simple' if n in encrage.SECONDS else '') for n,_,p,f in O],ids={n:i for n,i,_,_ in O},halos=c.get('halos',city.HALOS if CITY else []),clarte=c.get('clarte',0 if CITY else 1.18),HD={n:np.array(p.HD) for n,_,p,_ in O}); pickle.dump(cc,open(FIC_S(q,'pkl'),'wb')); print('DESSIN',q,round(_t.time()-t,1),flush=True)
            open(DOS_S+'/fait','w').write('ok')
        except Exception as e: import traceback; traceback.print_exc(); open(DOS_S+'/fait','w').write('ERREUR '+repr(e))
    _t.sleep(.2)
