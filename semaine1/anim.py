"""Images 3D ANIMÉES des vidéos du 29/12 au 3/01 (demande de Kilyan, 28/12 : « fais-les bouger un peu plus »).
python3 anim.py DOSSIER city|int|bus : écrire {"plan":"b_bus","d":3.5,"w":810,"ech":4} (d : durée en secondes ; tout24:1 = 24 dessins par seconde, obligatoire quand un perso parle ; plus:[fichiers] = plans en plus ; vue:1 = petit aperçu ; suite:1 = reprend ; tenue:[[t0,t1]] = moins de dessins) dans DOSSIER/job.json. Le décor est calculé une fois, puis seule la zone qui bouge, dessin par dessin.
Ancienne note (images fixes) :
python3 atelier.py DOSSIER city|int          garde les persos chargés ; écrire {"plans":["r_fin"],"w":540,"ech":6} dans DOSSIER/job.json ({"decor":1} : rebâtit l'intérieur ; {"fin":1} : arrête)
python3 atelier.py DOSSIER style [noms]      met en style les images calculées (1080 x 1920, ou PETIT=540)
Chaque plan est contrôlé avant le calcul (verif_croise). Les plans sont dans plans_city.py et plans_int.py (relus à chaque fois)."""
import sys,os,json,time as _t,pickle; ICI_S=os.path.dirname(os.path.abspath(__file__)); D3_S=ICI_S+'/../3d'; ARG_S=sys.argv[1:]; DOS_S=os.path.abspath(ARG_S[0]); MODE_S=ARG_S[1]; os.makedirs(DOS_S,exist_ok=True)
sys.path[:0]=[D3_S+'/scenes',D3_S+'/persos/groupe5',D3_S+'/persos/groupe4',D3_S+'/persos/groupe3',D3_S+'/persos/groupe2',D3_S+'/decors',D3_S+'/objets',D3_S,ICI_S+'/../concours3d']
FIC_S=lambda p,e:DOS_S+'/%s.%s'%(p,e)
class _C:
    def __init__(s,v): s.pixels=v
class _P:
    def __init__(s,ch): s.channels=ch
class _F:
    def __init__(s,parts): s.parts=parts
def brut(path):
    """les couches brutes d'un calcul : [ {canal: image} … ]"""
    import OpenEXR
    return [{k:v.pixels for k,v in q.channels.items()} for q in OpenEXR.File(path).parts]
def detoure(idx,L,H,ids):
    """transparence d'un spectateur : le perso et son trait"""
    import cv2,numpy as np; i=np.round(idx); m=(np.isin(i//10,list(ids))&(i>=10)|(i==97)).astype(np.uint8); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))); a=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(L,H),interpolation=cv2.INTER_AREA),(0,0),.7); return np.uint8(np.clip((a-.15)/.7,0,1)*255)
if MODE_S=='style':
    """style des dessins calculés, au fur et à mesure (deux programmes possibles : --part 0/2 et 1/2) ; s'arrête quand FINI existe et que tout est fait"""
    import voir3 as V3; from voir3 import *; import commun5,encrage,style_peau,cv2,numpy as np; cv2.setNumThreads(1)
    from outils import halo; import city
    PART=[int(v) for v in ARG_S[2].split('/')] if len(ARG_S)>2 else [0,1]; LS=int(os.environ.get('PETIT',1080)); HS=LS*16//9; BASES={}; import OpenEXR; VRAI=OpenEXR.File; COUR=[None]; OpenEXR.File=lambda q,*a:COUR[0] if q=='x' else VRAI(q,*a)
    while True:
        L=[f[:-4] for f in sorted(os.listdir(DOS_S)) if f.endswith('.npz') and f[0]!='_' and not os.path.exists(DOS_S+'/'+f[:-4]+'.jpg')]; L=[n for n in L if int(n.split('_')[-1])%PART[1]==PART[0]]
        if not L:
            if os.path.exists(DOS_S+'/FINI'): break
            _t.sleep(1); continue
        n=L[0]; plan=n.rsplit('_',1)[0]
        try: z=dict(np.load(FIC_S(n,'npz'))); cc=pickle.load(open(FIC_S(n,'pkl'),'rb'))
        except Exception: _t.sleep(1); continue
        t=_t.time(); ids=cc['ids']; fem=tuple(i for c,i in ids.items() if c in FILLES); st=propre(style(LS,HS,seuils={i:encre(c) for c,i in ids.items()},doux=fem)); ch=st.load
        if plan not in BASES: BASES.clear(); BASES[plan]=[{k:v.pixels.copy() for k,v in q.channels.items()} for q in VRAI(DOS_S+'/%s_base.exr'%plan).parts]
        y0,y1,x0,x1=z['b']; L_=[]
        for j,q in enumerate(BASES[plan]):
            r={}
            for k,v in q.items():
                if '%d|%s'%(j,k) in z: v=v.copy(); v[y0:y1,x0:x1]=z['%d|%s'%(j,k)].astype(v.dtype)          # la zone qui bouge, remise dans le fond calculé une fois
                r[k]=_C(v)
            L_.append(_P(r))
        COUR[0]=_F(L_); w=V3.StyleG(st); w=commun5.style_propre(w,[i for c,i in ids.items() if c in encrage.SECONDS+encrage.PROPRES]+[q['id'] for q in cc.get('persos',()) if q.get('gros_plan') or q.get('propre')]); T='x'; p=w.load(T)
        if cc.get('clarte'):
            R=cc['cam'][:3,:3]; cc.setdefault('lumiere',-.45*R[:,0]+.95*R[:,2]+np.array([0,0,.55])); i=np.round(p['Object Index']); m=((i>=10)&(i<90)&(i%10<=1))[...,None]; c=p['Combined'].copy(); c[...,:3]=np.where(m,c[...,:3]*cc['clarte'],c[...,:3]); p['Combined']=c
        if fem: import finition; im=finition.styler(st,T,cc,fem,n=3)
        else: im=st.cl(w.grade(p,cc,3))
        if cc.get('halos'):
            P0=st.load(T)
            for h in cc['halos']: im=halo(st,im,P0,cc,LS,HS,*h)
        if 'recruteur' in ids:
            import recruteur1 as R1_; P0=st.load(T); im=R1_.poils_nets(np.clip(im,0,1).astype(np.float32),P0,LS,HS,cc,cc['HD']['recruteur'],ids['recruteur'])
        im=np.clip(im,0,1).astype(np.float32); (cv2.imwrite(FIC_S(n,'webp'),np.dstack([np.uint8(im*255+.5)[...,::-1],detoure(st.load(T)['Object Index'],LS,HS,ids.values())]),[cv2.IMWRITE_WEBP_QUALITY,92]) if cc.get('alpha') else None); cv2.imwrite(FIC_S(n,'tmp.jpg'),np.uint8(im*255+.5)[...,::-1],[1,95]); os.rename(FIC_S(n,'tmp.jpg'),FIC_S(n,'jpg')); (None if os.environ.get('GARDE') else os.remove(FIC_S(n,'npz'))); print('STYLE',n,round(_t.time()-t,1),flush=True)
    sys.exit()
import recruteur1 as R1; from recruteur1 import *; import voir3 as V3; from voir3 import *; import garcons as GA,expressions,importlib,commun5,encrage,verif_croise as VC,math; from env import texmat,quad,boxo; from vieux import tube; import bpy; from mathutils import Matrix,Vector; from PIL import Image,ImageDraw,ImageFont; import cv2
A=lambda *a:np.array(a,float); t0=_t.time(); s=scene(8); CITY=MODE_S=='city'; EX=expressions.E; DEC=[]
if CITY: city.lumiere(s)
elif MODE_S=='int':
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
        if globals().get('J',{}).get('propres'): import habits; habits.propre(PP[c])          # manches et dessous de bras nets en gros plan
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
import jeu as JM; from jeu import trajet,tourne,doux; T_=0.
def tj(v0,*M): return trajet(v0,*M)(T_)
def sens(v0,*M): return tourne(v0,*M)(T_)
def souffle(P,ph=0.,k=1.):
    """respiration légère"""
    r=k*math.sin(2*math.pi*(T_/3.4+ph)); P=dict(P); c=P.get('chest',(0,0,0)); P['epaules']=P.get('epaules',0.)+.020*r; P['chest']=(c[0]-.007*r,c[1],c[2]); return P
def met2(c,P,ex,x,y,z=0.,prep=None,clins=(),ph=0.,**k):
    """met, avec respiration et clignements ; ex : expression, ou [(t0,t1,expression)…] pour passer de l'une à l'autre en douceur"""
    from persos import melange; p=P_(c)
    if isinstance(ex,list):
        e=expr(c,p,ex[0]); 
        for a,b,e2 in ex[1:]: u=doux((T_-a)/(b-a)); e=melange(e,expr(c,p,e2),u) if u>0 else e
    else: e=expr(c,p,ex)
    e=dict(e); q=JM.clin(T_,clins)
    if q>0: e['clin']=max(e.get('clin',0.),q)
    return met(c,souffle(P,ph),e,x,y,z,prep)
if MODE_S=='bus':
    import bus as BU; BU.rue_du_bus(s)
s.S.render.use_persistent_data=True
class Faux:
    k=1.; n='x'; P_={}; O=np.zeros(3); c={}
    def P(s,t): return dict(loc=(0.,0.,0.),yaw=0.)
    def mat(s,t): return Matrix.Translation((0,-900,0))
def sans_persos():
    """les plans ne posent plus aucun perso ni ballon : il reste la caméra, la lumière et le décor vide"""
    F=Faux(); g=globals(); g['PP']=type('Vide',(dict,),dict(__missing__=lambda s,k:F))(); rien=lambda *a,**k:F; g.update(P_=rien,met=rien,met2=rien,met3=rien,met_b=rien,pose_joueur=rien,ballon=rien,K_=lambda p:(1.,1.,1.),dribble=lambda *a,**k:(F,F,F,[0.]),solo=lambda *a,**k:(F,F,[0.]),coureur=rien)
print('prêt',round(_t.time()-t0),flush=True)
while True:
    if os.path.exists(DOS_S+'/job.json'):
        _t.sleep(.15); J=json.load(open(DOS_S+'/job.json')); os.remove(DOS_S+'/job.json')
        if J.get('fin'): break
        try:
            if MODE_S=='int' and (J.get('decor') or not DEC): bati()
            [oublie(c) for c in J.get('oublie',[]) if c in PP]
            exec(open(ICI_S+('/plans_int.py' if MODE_S=='int' else '/plans_city.py')).read(),globals()); exec(open(ICI_S+'/gestes.py').read(),globals()); exec(open(ICI_S+'/gestes_%s.py'%MODE_S).read(),globals()); [exec(open(x_).read(),globals()) for x_ in J.get('plus',[])]; w=J.get('w',1080); h=w*16//9; s.S.cycles.samples=J.get('ech',4); (sans_persos() if J.get('vide') else None)
            if J.get('py'): exec(open(J['py']).read(),globals())          # essai : un petit script lancé dans l'atelier
            for job in (J['plans'] if 'plans' in J else [J] if 'plan' in J else []):
                q=job['plan']; fps=24; n=int(round(job['d']*24)) if 'd' in job else job['n']*2; I=job['images24'] if 'images24' in job else list(range(0,n)) if job.get('tout24') else [2*v for v in job['images']] if 'images' in job else sorted(set([i for i in range(0,n+2,2) if not any(a<=i/24<b and i%4 for a,b in job.get('tenue',[]))])); f=globals()[q]
                def pose(i):
                    global O,G,T_
                    O=[]; G={}; T_=i/fps; [montre_(p,False) for p in PP.values()]; s.ball((0,-900,0)); boite_salon(0) if 'boite_salon' in globals() else None; TR[:]=[0.,0.,0.]; c=f(); c.update(J.get('cadre',{})); bpy.context.view_layer.update(); c['cam'],c['to']=tr(*c['cam']),tr(*c['to']); return c
                if J.get('masque'):          # silhouettes exactes des persos du plan, pour poser les gens derrière (foule.py)
                    import base64; Tm=json.load(open(ICI_S+'/anim/%s.json'%q))['t']; B_=[]; t=_t.time(); os.makedirs(ICI_S+'/masques',exist_ok=True)
                    for tt in Tm:
                        c=pose(int(round(tt*24))); m=np.zeros((1440,810),np.uint8)
                        for v in VC.ecran({k:v for k,v in G.items() if k!='bus'},c['cam'],c['to'],c['lens'],810,1440).values(): m|=v
                        B_.append(np.packbits(m,axis=None))
                    np.savez_compressed(ICI_S+'/masques/%s.npz'%q,t=np.float32(Tm),m=np.array(B_)); print('MASQUE',q,len(Tm),round(_t.time()-t),'s',flush=True); continue
                # 1. contrôle et zone qui bouge
                bx=[]; t=_t.time()
                for i in (I if J.get('tout') else sorted(set(I[::(5 if J.get('vue') else 3)]+[I[-1]]))):
                    c=pose(i); R_=VC.verifie(dict(G),dit=False); print('VERIF',q,i,[(a[0],a[2],a[1],a[3],round(a[5],1)) for a in R_] or 'ok',flush=True); bo=c.get('bouge') or list(G); import loupe; Z=loupe.boites({k:v for k,v in G.items() if k in bo},c['cam'],c['to'],c['lens'],270,480,8); bx+=list(Z.values())
                b=np.array(bx if bx else [(3,3,267,466)]); b=[max(0,b[:,0].min()-3)/270,min(270,b[:,2].max()+3)/270,max(0,b[:,1].min()-3)/480,min(480,b[:,3].max()+c.get('ombre',14))/480]; print('ZONE',q,[round(v,2) for v in b],'contrôle',round(_t.time()-t),'s',flush=True)
                if J.get('vue'):
                    import post; av=s.S.cycles.samples; s.S.cycles.samples=2; L_=[]; I2=[2*v for v in job['vues']] if 'vues' in job else [int(round(v*24)) for v in job['vt']] if 'vt' in job else I[::max(1,len(I)//8)]
                    for i in I2:
                        c=pose(i); s.camera(c['cam'],c['to'],c['lens'],c.get('roulis',0)); s.render(DOS_S+'/_v.exr',J.get('taille',270),J.get('taille',270)*16//9); a=next(v for q_ in brut(DOS_S+'/_v.exr') for k,v in q_.items() if 'Combined' in k) if False else post.load(DOS_S+'/_v.exr')['Combined'][...,:3]; a=np.uint8(255*np.clip(a*1.6,0,1)**(1/2.2)).copy(); cv2.putText(a,'%.2f'%(i/fps),(8,24),0,.7,(255,255,0),2); L_.append(a)
                    n6=min(6,len(L_)); 
                    while len(L_)%n6: L_.append(np.zeros_like(L_[0]))
                    cv2.imwrite(DOS_S+'/vue_%s.jpg'%q,np.vstack([np.hstack(L_[a:a+n6]) for a in range(0,len(L_),n6)])[...,::-1]); s.S.cycles.samples=av; print('VUE',q,flush=True)
                if J.get('verif') or J.get('vue'): continue
                def donnees(c,cc):
                    if 'lumiere' in c or 'lumiere' in J: R_=cc['cam'][:3,:3]; l_=c.get('lumiere') or J['lumiere']; cc['lumiere']=tuple(l_[0]*R_[:,0]+l_[1]*R_[:,2]+np.array([0,0,l_[2]]))          # lumière dessinée : droite, vers la caméra, vers le haut (un visage sous une capuche reste clair)
                    d=float(np.linalg.norm(A(*c['cam'])-A(*c['to']))); cc.update(focus=c.get('focus',d),petit=c.get('petit',.4),recul=d,trait=c.get('trait',.42),finesse=.5,trames=c.get('trames',.35),grain=c.get('grain',J.get('grain',1.)),bras_clairs=.75,encrage=dict(scene=c.get('scene','jour' if MODE_S=='int' else 'nuit'),gros=c.get('gros',J.get('gros',0.))),persos=[dict(dict(R1.infos(n_,p,fa),peau='simple' if n_ in encrage.SECONDS else '',moustache=n_=='daron',ombre_douce=.9 if n_=='petit_frere' else .8 if J.get('propres') else 0.,**(dict(propre=1,ombre_peau=(.80,.70,.64),raies_peau=.55,visage_seul=1,points_k=1.9 if n_=='petit_frere' else 1.1,bande_k=1.35 if n_=='petit_frere' else 1.) if n_ in encrage.PROPRES or J.get('propres') else {}),meches=n_=='enzo'),**c.get('perso',{})) for n_,_,p,fa in O],ids={n_:i for n_,i,_,_ in O},ombres_sol=c.get('ombres_sol'),halos=c.get('halos',city.HALOS if MODE_S=='city' else []),clarte=c.get('clarte',1.18 if MODE_S=='int' else 0),alpha=c.get('alpha'),vue=dict(cam=tuple(map(float,c['cam'])),to=tuple(map(float,c['to'])),lens=c['lens']),HD={n_:np.array(p.HD) for n_,_,p,_ in O},glace=c.get('glace',())); return cc
                c=pose(I[0]); s.camera(c['cam'],c['to'],c['lens'],c.get('roulis',0)); base=DOS_S+'/%s_base.exr'%q; t=_t.time()
                if not os.path.exists(base) or not J.get('suite'): s.render(DOS_S+'/_b.exr',w,h); os.rename(DOS_S+'/_b.exr',base)
                print('FOND',q,round(_t.time()-t,1),flush=True)
                PTS={}
                def points(c):
                    z=A(*c['cam'])-A(*c['to']); z/=np.linalg.norm(z); x=np.cross([0,0,1.],z); x/=np.linalg.norm(x); y=np.cross(z,x); fo=c['lens']/24*1440; r={}
                    for n_,_,p,_ in O:
                        V=[np.array(p.HD)[:3,3]]+[np.array(p.world['a',sd]) for sd in(-1,1)]+[np.array(next(o for _,o in p.hand[sd] if not o.hide_render).matrix_world)[:3,3] for sd in(-1,1)]
                        for j,v in enumerate(V): d_=v-A(*c['cam']); r[n_,j]=A(d_@x,d_@y)/max(.1,-(d_@z))*fo
                    d_=np.array(s.E.ball.matrix_world)[:3,3]-A(*c['cam']); r['b',0]=A(d_@x,d_@y)/max(.1,-(d_@z))*fo; return r
                def dessins():
                    yield from I
                    if job.get('milieu',True):
                        K=sorted(PTS)
                        for a,b in zip(K,K[1:]):
                            if b-a==2 and max(np.linalg.norm(PTS[a][k]-PTS[b][k]) for k in PTS[a] if k in PTS[b])>J.get('vite',34): yield a+1
                for i in dessins():
                    nm='%s_%03d'%(q,i)
                    if J.get('suite') and (os.path.exists(FIC_S(nm,'npz')) or os.path.exists(FIC_S(nm,'jpg'))): PTS[i]=points(pose(i)); continue
                    t=_t.time(); c=pose(i); t1=_t.time(); PTS[i]=points(c); s.camera(c['cam'],c['to'],c['lens'],c.get('roulis',0)); cc=s.render(DOS_S+'/_z.exr',w,h,(b[0],b[1],1-b[3],1-b[2])); t2=_t.time(); q_=brut(DOS_S+'/_z.exr'); x0,x1,y0,y1=int(b[0]*w)+2,int(b[1]*w)-2,int(b[2]*h)+2,int(b[3]*h)-2; x0=0 if b[0]==0 else x0; x1=w if b[1]==1 else x1; y0=0 if b[2]==0 else y0; y1=h if b[3]==1 else y1
                    np.savez(DOS_S+'/_z.npz',b=(y0,y1,x0,x1),**{'%d|%s'%(j,k):(v[y0:y1,x0:x1] if 'Depth' in k else v[y0:y1,x0:x1].astype(np.float16)) for j,u_ in enumerate(q_) for k,v in u_.items() if 'Noisy' not in k}); pickle.dump(donnees(c,cc),open(FIC_S(nm,'pkl'),'wb')); os.rename(DOS_S+'/_z.npz',FIC_S(nm,'npz')); print('DESSIN',nm,'pose %.1f calcul %.1f lecture %.1f'%(t1-t,t2-t1,_t.time()-t2),flush=True)
            open(DOS_S+'/fait','w').write('ok')
        except Exception as e: import traceback; traceback.print_exc(); open(DOS_S+'/fait','w').write('ERREUR '+repr(e))
    _t.sleep(.2)
