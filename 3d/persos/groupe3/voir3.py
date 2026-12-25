"""aperçu et visages du groupe 3 : python3 voir3.py SORTIE.jpg larg ech cle [vues…]"""
import sys,os; ICI3=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICI3,ICI3+'/../groupe2']
from voir2 import *; import finition; FILLES=('samira','aminata','ines','fatou','linh','chloe','daronne')
class StyleF:
    """style des filles : même interface que post.py pour voir2.vue"""
    def __init__(s,st): s.st=st; s.cl=st.cl
    def load(s,T): return T
    def grade(s,T,cc,n): return finition.styler(s.st,T,cc,(1,),n=n)
class StyleG:
    """garçons : style habituel, ombres de la peau un peu plus lisses"""
    def __init__(s,st): s.st=st; s.cl=st.cl; s.load=st.load
    def grade(s,p,cc,n): return s.st.grade(p,dict(cc,lisse=.6),n)
def propre(st,k=.026):
    """enlève les tout petits points d'encre isolés (creux du nez, poils, tissu) : seuls les vrais traits restent"""
    base=st.edges
    def edges(p,s):
        r=list(base(p,s)); idx=np.round(p['Object Index']); L_=k*idx.shape[1]; bord=cv2.dilate(((idx>=90)|(idx<10)).astype(np.uint8),np.ones((5,5),np.uint8))>0
        for i in(0,1):
            e=r[i]; n_,lb,sta,_=cv2.connectedComponentsWithStats(cv2.dilate(((e>.12)&(idx>=10)&(idx<90)).astype(np.uint8),np.ones((3,3),np.uint8)),connectivity=8); fr=np.bincount(lb.ravel(),bord.ravel().astype(float))/np.maximum(np.bincount(lb.ravel()),1); tis=np.bincount(lb.ravel(),((idx%10>=4)&(idx%10<7)).ravel().astype(float))/np.maximum(np.bincount(lb.ravel()),1); pt=np.array([False]+[max(a[2],a[3])<L_*(2.2 if tis[j+1]>.9 else 1)+2 for j,a in enumerate(sta[1:])]); r[i]=np.where((pt&(fr<.45))[lb],0,e).astype(np.float32)
        return tuple(r)
    st.edges=edges; return st
def style3(cle): st=propre(style(seuils={1:encre(cle)},doux=(1,) if cle in FILLES else ())); return (StyleF if cle in FILLES else StyleG)(st)
if __name__=='__main__':
    t=time.time(); out,larg,ech,cle=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; s=scene(ech); p=perso(cle); st=style3(cle); print('perso',round(time.time()-t),flush=True); I=[]
    for v in sys.argv[5:] or ['face','profil']: w,e=(v+'=neutre').split('=')[:2]; I.append(vue(s,p,st,w,e,{},larg))
    cv2.imwrite(out,np.hstack(I),[1,95]); print('ok',round(time.time()-t),flush=True)
