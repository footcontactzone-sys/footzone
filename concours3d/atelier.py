"""« Concours » en 3D (26/12/2026). Deux mondes : studio promo (rayons, estrade, maillots) et city.
python3 atelier.py DOSSIER studio|city --atelier     garde les persos chargés ; écrire {"plans":["P0"],"w":720,"ech":9,"encrage":"jour"} dans DOSSIER/job.json ; {"fin":1} pour arrêter
python3 atelier.py DOSSIER style                     met en style les images calculées"""
import sys,os,json,time as _t,math,pickle; ICI0=os.path.dirname(os.path.abspath(__file__)); D3=ICI0+'/../3d'; ARG=sys.argv[1:]; DOS=os.path.abspath(ARG[0]); os.makedirs(DOS,exist_ok=True)
os.chdir(D3+'/persos/groupe2'); sys.path[:0]=[D3+'/decors',D3+'/objets',D3+'/persos/groupe2',D3+'/persos',D3]
from voir2 import *; import expressions,env; from env import texmat,quad,boxo; from vieux import tube; import bpy; from mathutils import Matrix,Vector; from PIL import Image,ImageDraw,ImageFont; A=lambda *a:np.array(a,float); ANT=D3+'/polices/Anton-Regular.ttf'
FIC=lambda p,e:DOS+'/%s.%s'%(p,e); SEUIL={}
def ecran(im,pp,cc,n):
    """vraie capture de l'appli dans le téléphone : démarrage, le classement, puis la page du concours"""
    from telephone import Telephone; t=Telephone.__new__(Telephone); t.M=np.array(cc['tel']); k=int(n[1:]); c=cv2.imread(ICI0+'/cap/%s.png'%('classement' if k<7 else 'concours'))
    if k<4: q=cv2.imread(ICI0+'/../reveillon3d/cap/demarrage.png'); h=int(q.shape[1]*c.shape[0]/c.shape[1]); f=np.zeros((h,q.shape[1],3),np.uint8)+q[2:3,2:3]; y=(h-q.shape[0])//2; f[y:y+q.shape[0]]=q; c=f
    t.cap=c; return t.coller(np.clip(im,0,1).astype(np.float32),pp['Object Index'],cc,1080,1920)
def eclaire(pp,cc,g=1.3,li=(-.45,.95,.55)):
    """style « encrage » dans le salon : lumière plus de face et peau un peu plus claire, sinon la tête baissée est dans l'ombre"""
    if not cc.get('encrage') or not cc.get('persos') or cc.get('monde')=='city': return
    R=cc['cam'][:3,:3]; cc.setdefault('lumiere',li[0]*R[:,0]+li[1]*R[:,2]+A(0,0,li[2])); i=np.round(pp['Object Index']); m=((i>=10)&(i<70)&(i%10<=1))[...,None]; c=pp['Combined'].copy(); c[...,:3]=np.where(m,c[...,:3]*g,c[...,:3]); pp['Combined']=c
def complet(f):
    """image de calcul entièrement écrite (le calcul continue pendant la mise en style)"""
    return os.path.exists(f) and _t.time()-os.path.getmtime(f)>1.5
def sans_points(cc,n):
    """Karim : traits et ombres gardés, plus de gros points sur la joue (25/12)"""
    if n[0]=='K': import encrage; encrage.SCENES['sanspoints']=dict(raies=.8,points=0.,ombre=1.,couleur=1.); cc['encrage']=dict(scene='sanspoints',dosage='moyen')          # même réglage pendant tout le plan : rien ne change d'un coup
if 'style' in ARG:
    ID={c:i+1 for i,c in enumerate(('mehdi','karim','enzo','jordan','moussa','nassim'))}; LS=int(os.environ.get('PETIT',1080)); st=style(LS,LS*16//9,{i:encre(c) for c,i in ID.items()})          # PETIT=540 : brouillon
    for f in sorted(os.listdir(DOS)):
        n=f[:-4]
        if not f.endswith('.pkl') or not complet(DOS+'/'+f) or (os.path.exists(FIC(n,'jpg')) and os.path.getmtime(FIC(n,'jpg'))>os.path.getmtime(FIC(n,'pkl'))): continue
        cc=pickle.load(open(FIC(n,'pkl'),'rb')); sans_points(cc,n); pp=st.load(FIC(n,'exr')); eclaire(pp,cc); im=st.grade(pp,cc,sum(map(ord,n))%50); im=ecran(im,pp,cc,n) if 'tel' in cc else im; cv2.imwrite(FIC(n,'jpg'),np.uint8(np.clip(im,0,1)*255+.5)[...,::-1],[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); print('STYLE',n,flush=True)
    sys.exit()
import importlib,encrage; lin=B.lin; t0=_t.time(); MONDE='city' if 'city' in ARG else 'studio'; s=scene(10); import moteur; sys.path.insert(0,D3+'/persos/groupe3')
if MONDE=='studio':
    for o in list(bpy.data.objects):
        if o.type not in('CAMERA','LIGHT') and o is not s.E.ball: bpy.data.objects.remove(o)
    s.sun.data.energy=0; s.sun2.data.energy=0
P_={}
def _garde(q):
    o=q.pose
    def pose(P,*a,**k):
        if P.get('face'): q.face_=P['face']
        return o(P,*a,**k)
    q.pose=pose
for i_,c_ in enumerate(('mehdi',) if MONDE=='studio' else ('mehdi','karim','enzo','jordan','moussa','nassim')): P_[c_]=perso(c_,i_+1); _garde(P_[c_]); print(c_,round(_t.time()-t0),flush=True)
M=P_['mehdi']; DEC=[]
def bati():
    for o in DEC:
        try: bpy.data.objects.remove(o)
        except Exception: pass
    DEC.clear(); avant=set(bpy.data.objects); exec(open(ICI0+'/decor.py').read(),globals()) if MONDE=='studio' else None; DEC.extend([o for o in bpy.data.objects if o not in avant]); print('décor',len(DEC),flush=True)
def vers(p,P,m,W,k_=None):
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
            if J.get('decor') or (MONDE=='studio' and not DEC): bati()
            exec(open(ICI0+'/plans.py').read(),globals()); w=J.get('w',360); s.S.cycles.samples=J.get('ech',6)
            if J.get('code'): exec(open(J['code']).read(),globals()); open(DOS+'/fait','w').write('ok'); continue
            if J.get('verif'):                                                                   # rien ne se traverse : contrôle de chaque dessin, sans calcul d'image
                import verif_croise as VC; L_=[]
                for p in J['plans']:
                    plan(p[0],int(p[1:])); bpy.context.view_layer.update(); G_={c:VC.capture(q) for c,q in P_.items() if getattr(q,'on',True)}
                    if MONDE=='studio': G_.update({n:VC.objets(L) for n,L in dict(maillot=MA[0][:2],e50=ET50[:1],e0=ET0[:1]).items() if not L[0].hide_render})
                    R_=VC.verifie(G_,dit=False); L_+=[(p,)+q for q in R_]; print('VERIF',p,len(G_),[(q[0],q[2],q[1],q[3],round(q[5],1)) for q in R_] or 'ok',flush=True)
                open(DOS+'/fait','w').write('ok %d'%len(L_)); continue
            for p in J['plans']:
                if J.get('saute') and os.path.exists(FIC(p,'pkl')): continue
                t=_t.time(); v=plan(p[0],int(p[1:])); s.camera(tuple(v['cam']),tuple(v['to']),v['lens'],v.get('roulis',0)); cc=s.render(FIC(p,'exr'),w,w*16//9,J.get('bord')); cc.update(focus=v['focus'],petit=v.get('petit',0.),lisse=0.,monde=MONDE); cc.update(tel=v['tel']) if 'tel' in v else None; cc.update(recul=float(np.linalg.norm(A(*v['cam'])-A(*v['to']))),encrage=dict(scene=v.get('scene',J['encrage'])),persos=[encrage.infos(q,getattr(q,'face_',None)) for q in P_.values() if getattr(q,'on',True) and hasattr(q,'face_')]) if J.get('encrage') else None; pickle.dump(cc,open(FIC(p,'pkl'),'wb')); print('DESSIN',p,round(_t.time()-t,1),flush=True)
            open(DOS+'/fait','w').write('ok')
        except Exception as e: import traceback; traceback.print_exc(); open(DOS+'/fait','w').write('ERREUR '+repr(e))
    _t.sleep(.2)
