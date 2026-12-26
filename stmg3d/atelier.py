"""« Le STMG a réveillé le groupe » (27/12/2026) : images fixes, style mème. Hugo (lunettes) et Kévin (chips) dans une salle de classe.
python3 atelier.py DOSSIER --atelier     garde les persos chargés ; écrire {"plans":["C0"],"w":1080,"ech":4,"decor":1} dans DOSSIER/job.json ; {"fin":1} pour arrêter
python3 atelier.py DOSSIER style         met en style les images calculées"""
import sys,os,json,time as _t,math,pickle; ICI0=os.path.dirname(os.path.abspath(__file__)); D3=ICI0+'/../3d'; ARG=sys.argv[1:]; DOS=os.path.abspath(ARG[0]); os.makedirs(DOS,exist_ok=True)
os.chdir(D3+'/persos/groupe2'); sys.path[:0]=[D3+'/decors',D3+'/objets',D3+'/persos/groupe2',D3+'/persos/groupe4',D3+'/persos/groupe3',D3+'/persos',D3]
from voir2 import *; import expressions,env; from env import texmat,quad,boxo; from vieux import tube; import bpy; from mathutils import Matrix,Vector; from PIL import Image,ImageDraw,ImageFont; A=lambda *a:np.array(a,float); ANT=D3+'/polices/Anton-Regular.ttf'
FIC=lambda p,e:DOS+'/%s.%s'%(p,e)
def ecran(im,pp,cc,cap):
    from telephone import Telephone; t=Telephone.__new__(Telephone); t.M=np.array(cc['tel']); t.cap=cv2.imread(ICI0+'/cap/%s.png'%cap); return t.coller(np.clip(im,0,1).astype(np.float32),pp['Object Index'],cc,im.shape[1],im.shape[0])
def eclaire(pp,cc,g=1.22,li=(-.45,.95,.55)):
    if not cc.get('persos') and 'tel' not in cc: return
    R=cc['cam'][:3,:3]; cc.setdefault('lumiere',li[0]*R[:,0]+li[1]*R[:,2]+A(0,0,li[2])); i=np.round(pp['Object Index']); m=((i>=10)&(i<30)&(i%10<=1))[...,None]; c=pp['Combined'].copy(); c[...,:3]=np.where(m,c[...,:3]*g,c[...,:3]); pp['Combined']=c
import style_peau,garcons as GA
ECRANS=('chat1','chat2','demarrage2')
if 'style' in ARG:
    LS=int(os.environ.get('PETIT',1080)); st=style(LS,LS*16//9,{1:encre('kevin'),2:encre('hugo')})
    for f in sorted(os.listdir(DOS)):
        n=f[:-4]
        if not f.endswith('.pkl') or (os.path.exists(FIC(n,'jpg')) and os.path.getmtime(FIC(n,'jpg'))>os.path.getmtime(FIC(n,'pkl'))): continue
        cc=pickle.load(open(FIC(n,'pkl'),'rb')); pp=st.load(FIC(n,'exr')); eclaire(pp,cc); im=np.clip(st.grade(pp,cc,sum(map(ord,n))%50),0,1).astype(np.float32); ix_=np.round(pp['Object Index']); im=style_peau.chaude(im,cv2.resize(np.float32(ix_==11),(LS,LS*16//9)),'#dda07c',1. if 'tel' in cc else .75); im=style_peau.chaude(im,cv2.resize(np.float32(ix_==21),(LS,LS*16//9)),GA.config('hugo')['skin'],.75); im=style_peau.chaude(im,cv2.resize(np.float32(ix_==150),(LS,LS*16//9)),'#e2a866',.9) if 'tel' in cc else im; ec=lambda q,i:cv2.imwrite(FIC(q,'jpg'),np.uint8(np.clip(i,0,1)*255+.5)[...,::-1],[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
        if 'tel' in cc: [ec('%s_%d'%(n,i),ecran(im,pp,cc,c)) for i,c in enumerate(ECRANS)]
        ec(n,im); print('STYLE',n,flush=True)
    sys.exit()
import importlib,encrage,accessoires as AC; lin=B.lin; t0=_t.time(); s=scene(10); import moteur
for o in list(bpy.data.objects):
    if o.type not in('CAMERA','LIGHT') and o is not s.E.ball: bpy.data.objects.remove(o)
s.sun.data.energy=0; s.sun2.data.energy=0
import garcons as GA
KV=perso('kevin',1); print('kevin',round(_t.time()-t0),flush=True); HG=perso('hugo',2,accessoires=GA.config('hugo')['accessoires']+[('lunettes','#17191f','rond',.030)]); print('hugo',round(_t.time()-t0),flush=True)
import mains_poses as MP
MP.ajoute(KV,'posee'); MP.ajoute(KV,'sachet'); MP.ajoute(KV,'ecrit',(1,)); POINTE=MP.objet_feutre(KV,'#22a24a',1); MP.ajoute(HG,'ecartee'); MP.ajoute(HG,'posee',(1,))
def _garde(q):
    o=q.pose
    def pose(P,*a,**k):
        if P.get('face'): q.face_=P['face']
        return o(P,*a,**k)
    q.pose=pose
[_garde(q) for q in(KV,HG)]; DEC=[]
def bati():
    for o in DEC:
        try: bpy.data.objects.remove(o)
        except Exception: pass
    [bpy.data.images.remove(i) for i in list(bpy.data.images) if i.name.startswith(('tex_stab','tex_feuille','tex_smur'))]; [bpy.data.materials.remove(m) for m in list(bpy.data.materials) if m.name.split('.')[0] in('stab0','stab1','feuille','smur')]          # sinon l'ancienne image reste
    DEC.clear(); avant=set(bpy.data.objects); exec(open(ICI0+'/decor.py').read(),globals()); DEC.extend([o for o in bpy.data.objects if o not in avant]); print('décor',len(DEC),flush=True)
def vers(p,P,m,W):
    """pose la main m (l ou r) du perso p sur le point W du monde"""
    p.pose(dict(P,face={}),False); g_=p.c.get('gabarit',(1,1)); k=getattr(p,'k',1.)*A(g_[0],g_[0],g_[1]); l=A(*P.get('loc',(0,0,0))); w=l+(A(*W)-l)/k; P['hand'+m]=tuple((np.linalg.inv(np.array(p.B['chest']))@np.r_[w,1])[:3]-p.J['s',-1 if m=='l' else 1]); return P
def montre(p,on):
    if hasattr(p,'visible'): p.visible(on)
    p.on=on
    for o in p.tout(): o.hide_render=not on
while True:
    if os.path.exists(DOS+'/job.json'):
        _t.sleep(.15); J=json.load(open(DOS+'/job.json')); os.remove(DOS+'/job.json')
        if J.get('fin'): break
        try:
            if J.get('decor') or not DEC: bati()
            exec(open(ICI0+'/plans.py').read(),globals()); w=J.get('w',360); s.S.cycles.samples=J.get('ech',6)
            if J.get('code'): exec(J['code'],globals())
            if J.get('verif'):
                import verif_croise as VC; L_=[]
                for p in J['plans']:
                    plan(p); bpy.context.view_layer.update(); G_={c:VC.capture(q) for c,q in(('kevin',KV),('hugo',HG)) if q.on}; G_.update({n:VC.objets(L) for n,L in OBJ().items()}); R_=VC.verifie(G_,dit=False); L_+=R_; print('VERIF',p,[(q[0],q[2],q[1],q[3],round(q[5],1)) for q in R_] or 'ok',flush=True)
                open(DOS+'/fait','w').write('ok %d'%len(L_)); continue
            for p in J['plans']:
                t=_t.time(); v=plan(p); s.camera(tuple(v['cam']),tuple(v['to']),v['lens'],v.get('roulis',0)); cc=s.render(FIC(p,'exr'),w,w*16//9); cc.update(focus=v['focus'],petit=v.get('petit',0.),lisse=0.); cc.update(tel=v['tel']) if 'tel' in v else None
                cc.update(recul=float(np.linalg.norm(A(*v['cam'])-A(*v['to']))),encrage=dict(scene=v.get('scene','jour'),**({'dosage':v['dosage']} if 'dosage' in v else {})),persos=[encrage.infos(q,getattr(q,'face_',None)) for q in(KV,HG) if q.on]); pickle.dump(cc,open(FIC(p,'pkl'),'wb')); print('DESSIN',p,round(_t.time()-t,1),flush=True)
            open(DOS+'/fait','w').write('ok')
        except Exception as e: import traceback; traceback.print_exc(); open(DOS+'/fait','w').write('ERREUR '+repr(e))
    _t.sleep(.2)
