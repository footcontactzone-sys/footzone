"""« Réveillon » en 3D (24/12/2026) : Mehdi coincé à table entre tonton et mamie.
python3 salon.py DOSSIER --atelier     les persos restent chargés ; écrire {"plans":["a0","c3"],"w":720,"ech":10,"decor":1} dans DOSSIER/job.json (ajouter "encrage":"nuit" pour le style choisi le 24/12 : encrage + trait fin), decor.py et plans.py sont relus
python3 salon.py DOSSIER style         met en style encre + trames les images calculées
Tonton = double de Kévin (perso validé) sans casquette, avec moustache et pull bordeaux. Avec "buche":1, sert aussi à la vidéo de la bûche (../buche3d). Mamie : on ne voit que son bras (même corps, hors champ)."""
import sys,os,json,time as _t,math,pickle; ICI0=os.path.dirname(os.path.abspath(__file__)); D3=ICI0+'/../3d'; ARG=sys.argv[1:]; DOS=os.path.abspath(ARG[0]); os.makedirs(DOS,exist_ok=True)
os.chdir(D3+'/persos/groupe2'); sys.path[:0]=[D3+'/decors',D3+'/objets',D3+'/persos/groupe2',D3+'/persos',D3]
from voir2 import *; import expressions,env; from env import texmat,quad,boxo; from vieux import tube; import bpy; from mathutils import Matrix,Vector; from PIL import Image,ImageDraw,ImageFont; A=lambda *a:np.array(a,float); ANT=D3+'/polices/Anton-Regular.ttf'
FIC=lambda p,e:DOS+'/%s.%s'%(p,e); SEUIL={1:.085,2:.10}
def ecran(im,pp,cc,n):
    """vraie capture de l'appli dans le téléphone : démarrage, puis la carte dès la 4e seconde"""
    from telephone import Telephone; t=Telephone.__new__(Telephone); t.M=np.array(cc['tel']); k=int(n[1:]); c=cv2.imread(ICI0+'/cap/carte-lyon.png')
    if k<4: q=cv2.imread(ICI0+'/cap/demarrage.png'); h=int(q.shape[1]*c.shape[0]/c.shape[1]); f=np.zeros((h,q.shape[1],3),np.uint8)+q[2:3,2:3]; y=(h-q.shape[0])//2; f[y:y+q.shape[0]]=q; c=f
    t.cap=c; return t.coller(np.clip(im,0,1).astype(np.float32),pp['Object Index'],cc,1080,1920)
def eclaire(pp,cc,g=1.3,li=(-.45,.95,.55)):
    """style « encrage » dans le salon : lumière plus de face et peau un peu plus claire, sinon la tête baissée est dans l'ombre"""
    if not cc.get('encrage') or not cc.get('persos'): return
    R=cc['cam'][:3,:3]; cc.setdefault('lumiere',li[0]*R[:,0]+li[1]*R[:,2]+A(0,0,li[2])); i=np.round(pp['Object Index']); m=((i>=10)&(i<30)&(i%10<=1))[...,None]; c=pp['Combined'].copy(); c[...,:3]=np.where(m,c[...,:3]*g,c[...,:3]); pp['Combined']=c
if 'style' in ARG:
    st=style(1080,1920,SEUIL)
    for f in sorted(os.listdir(DOS)):
        n=f[:-4]
        if not f.endswith('.pkl') or (os.path.exists(FIC(n,'jpg')) and os.path.getmtime(FIC(n,'jpg'))>os.path.getmtime(FIC(n,'pkl'))): continue
        cc=pickle.load(open(FIC(n,'pkl'),'rb')); pp=st.load(FIC(n,'exr')); eclaire(pp,cc); im=st.grade(pp,cc,sum(map(ord,n))%50); im=ecran(im,pp,cc,n) if 'tel' in cc else im; cv2.imwrite(FIC(n,'jpg'),np.uint8(np.clip(im,0,1)*255+.5)[...,::-1],[1,96]); print('STYLE',n,flush=True)
    sys.exit()
import importlib; import kevin as KV; import coiffures as K,accessoires as AC
@AC.acc
def moustache(s):
    """grosse moustache poivre et sel, posée sur la lèvre"""
    f=s.face; u=np.linspace(-1,1,25); x=u*.335; z=-.575-.12*np.abs(u)**1.7+.012*np.cos(u*3); y=f.S(x,z,.030); r=.082*(1-.80*np.abs(u)**2.6); m=B.mat(s.n+'moustm',vcol=True,rough=.6); V=B.sweep(np.c_[x,y,z],r*.62,r); n=len(V)//25; a=np.tile(np.arange(n)/n*2*np.pi,25); q=np.repeat(u,n); st_=.5+.5*np.sin(q*70+3*np.sin(a*2)); C=lin('#4b4643')*(1-st_)[:,None]+lin('#a8a29e')*st_[:,None]; f.parts.append(B.obj(s.n+'moustache',V,B.tube_faces(25),m,s.I+2,C))
TONTON=dict(KV.PERSO,cle='tonton',nom='Tonton',name='tonton',skin='#c08a5c',lip='#a4523c',hc='#8f8984',blush=.55,zip=1,top='#7f1d2d',topd='#4c0f1b',pants='#2b2f3d',shoe='#3a2417',sole='#1a1210',accessoires=[('barbe3j',),('col_zip','#4c0f1b','#e9d8b4'),('moustache',),('bidon',)],pose0={},expression='content')
lin=B.lin
t0=_t.time(); s=scene(10); import moteur
for o in list(bpy.data.objects):                                                             # on garde seulement la caméra, les lumières et le ballon
    if o.type not in('CAMERA','LIGHT') and o is not s.E.ball: bpy.data.objects.remove(o)
s.sun.data.energy=0; s.sun2.data.energy=0
M=perso('mehdi',1); GAR=__import__('garcons'); T=GAR.Perso(dict(TONTON,bras='v2'),2) if hasattr(GAR,'Perso') else None
P_=dict(m=M,t=T); import encrage
def _garde(q):
    o=q.pose                                                                                 # le style a besoin de l'expression du perso posé (traits d'encre)
    def pose(P,*a,**k):
        if P.get('face'): q.face_=P['face']
        return o(P,*a,**k)
    q.pose=pose
[_garde(q) for q in (M,T)]
print('persos chargés',round(_t.time()-t0,1),flush=True)
DEC=[]
def bati():
    """reconstruit le décor à partir de decor.py"""
    for o in DEC:
        try: bpy.data.objects.remove(o)
        except Exception: pass
    DEC.clear(); avant=set(bpy.data.objects); exec(open(ICI0+'/decor.py').read(),globals()); exec(open(ICI0+'/../buche3d/decor.py').read(),globals()) if J.get('buche') else None; DEC.extend([o for o in bpy.data.objects if o not in avant]); print('décor',len(DEC),flush=True)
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
            if J.get('decor') or not DEC: bati()
            exec(open(ICI0+'/plans.py').read(),globals()); exec(open(ICI0+'/../buche3d/plans.py').read(),globals()) if J.get('buche') else None; w=J.get('w',360); s.S.cycles.samples=J.get('ech',6)
            for p in J['plans']:
                if J.get('saute') and os.path.exists(FIC(p,'pkl')): continue
                t=_t.time(); v=(plan2 if p[0].isupper() else plan)(p[0],int(p[1:])); s.camera(tuple(v['cam']),tuple(v['to']),v['lens'],v.get('roulis',0)); cc=s.render(FIC(p,'exr'),w,w*16//9); cc.update(focus=v['focus'],petit=v.get('petit',0.),lisse=0.); cc.update(tel=v['tel']) if 'tel' in v else None; cc.update(recul=float(np.linalg.norm(A(*v['cam'])-A(*v['to']))),encrage=dict(scene=v.get('scene',J['encrage'])),persos=[encrage.infos(q,getattr(q,'face_',None)) for q in (M,T) if getattr(q,'on',True) and hasattr(q,'face_')]) if J.get('encrage') else None; pickle.dump(cc,open(FIC(p,'pkl'),'wb')); print('DESSIN',p,round(_t.time()-t,1),flush=True)
            open(DOS+'/fait','w').write('ok')
        except Exception as e: import traceback; traceback.print_exc(); open(DOS+'/fait','w').write('ERREUR '+repr(e))
    _t.sleep(.2)
