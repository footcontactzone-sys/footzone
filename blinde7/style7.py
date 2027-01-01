"""Style de « 1 degré » (1/01, 12 h 55) : même style que tout le monde (semaine1/anim.py DOSSIER style), avec quatre réglages pour cette vidéo seulement.
   python3 style7.py DOSSIER          1. peau sans vert ni rose   2. ombre douce sur les maillots (plus de carré noir)   3. pas de trait noir le long des cordons ni sur le front entre les mèches   4. petits traits du front légers"""
import sys,os,runpy,pickle; I7=os.path.dirname(os.path.abspath(__file__)); D3=I7+'/../3d'; D=sys.argv[1]
sys.path[:0]=[D3+'/scenes',D3+'/persos/groupe5',D3+'/persos/groupe4',D3+'/persos/groupe3',D3+'/persos/groupe2',D3+'/decors',D3+'/objets',D3,I7+'/../semaine1',I7+'/../concours3d']
import numpy as np,cv2; sys.argv=['anim.py',D,'style']+sys.argv[2:]
import voir3,commun5,encrage,trait
def peau7(p):
    """peau : la lumière et les ombres du calcul, mais sans la couleur des projecteurs (commun5.peau_propre aplatit tout : les bras croisés se confondaient)"""
    i=np.round(p['Object Index']); em=p['Emission'][...,:3].sum(-1)>.0015; C=p['Combined'].copy(); al=np.maximum(p['Diffuse Color'][...,:3],0); lu=np.float32([.2126,.7152,.0722])
    for n in range(1,9):
        m=(i//10==n)&(i%10==1)&~em
        if m.sum()<50: continue
        l=(np.maximum(C[m][:,:3],0)@lu)/np.maximum(al[m]@lu,.004); k=np.percentile(l,60); l=np.clip(k*(l/k)**.80,k*.34,k*1.35); C[m,:3]=al[m]*l[:,None]*np.float32([1.05,.985,.92])
    p['Combined']=C; return p
def sp7(st,qui=None):
    u=st.st; l=u.load; u.load=lambda T:peau7(l(T))
    if 'load' in st.__dict__: st.load=u.load
    return st
commun5.style_propre=sp7
for d in encrage.DOSAGES.values(): d['traits']*=.38
load0=pickle.load
def load(f,*a,**k):
    c=load0(f,*a,**k)
    if isinstance(c,dict) and 'persos' in c:
        for q in c['persos']: q['souple']=max(q.get('souple',0.),.85); q['ombre_douce']=0.
    return c
pickle.load=load
po0=trait.poser
def poser(m,s,E,N,p,c,idx,*a):
    E,N=E.copy(),N.copy(); H,W=idx.shape; u=W/1080; k=lambda n:cv2.getStructuringElement(2,(2*int(n*u)+1,)*2); al=p['Diffuse Color'][...,:3]; al=cv2.resize(al.astype(np.float32),(W,H)).min(-1) if al.shape[:2]!=(H,W) else al.min(-1)
    per=(idx>=10)&(idx<90); k10=idx%10
    for q in c.get('persos',()):
        i=q['id']; M=per&(idx//10==i)
        if not M.any(): continue
        ded=cv2.distanceTransform(M.astype(np.uint8),cv2.DIST_L2,5)>7*u          # à l'intérieur : le contour du perso reste
        if q.get('capuche'): z=M&(al>.55)&((k10==4)|(k10==5)); zi=cv2.dilate((z&(k10==4)).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_RECT,(2*int(9*u)+1,2*int(130*u)+1)))>0; z=((cv2.dilate(z.astype(np.uint8),k(7))>0)|(zi&(k10==4)))&(k10!=7)&~(cv2.dilate((M&(k10==7)).astype(np.uint8),k(3))>0)          # cordons blancs et fermeture : pas de trait noir à côté
        else: ch=(M&(k10==2)).astype(np.uint8); pe=(M&(k10<=1)).astype(np.uint8); z=((cv2.dilate(ch,k(5))>0)&(cv2.dilate(pe,k(9))>0))|(ch>0)          # mèches sur le front
        z&=ded; E[z]=0; N[z]=0
    return po0(m,s,E,N,p,c,idx,*a)
trait.poser=poser
runpy.run_path(I7+'/../semaine1/anim.py',run_name='__main__')
