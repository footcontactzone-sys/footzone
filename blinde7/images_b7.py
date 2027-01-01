"""Les 7 images fixes de « 1 degré » (étape 5), une par plan.   python3 images_b7.py DOSSIER_STYLE SORTIE [température] [--seul b_tram,tel]"""
import sys,os; D7,S7=sys.argv[1:3]; S=S7; SEUL=sys.argv[sys.argv.index('--seul')+1].split(',') if '--seul' in sys.argv else None; DEG=sys.argv[3] if len(sys.argv)>3 and sys.argv[3][0]!='-' else '1'; ICI7=os.path.dirname(os.path.abspath(__file__)); F_='/tmp/b7/froid'; os.makedirs(F_,exist_ok=True); os.makedirs(S,exist_ok=True)
sys.argv=['images.py',F_,S,DEG]; sys.path[:0]=[ICI7]; import images as I7; from images import *; import froid2d as FR; D,S=D7,S7
TITRE=I7.TITRE; fait=lambda n:SEUL is None or n in SEUL; w=lambda n,f:(cv2.imwrite('%s/%s.jpg'%(S,n),f,[1,95]),print(n,flush=True))
def froid(n): f=FR.Image_(D,n,*FR.PLANS[n])(); cv2.imwrite('%s/%s.png'%(F_,n),f); return f
B2=lambda *L,y=392,e=1.12:Calque([([(a,BL),(b,JA)],s_) for a,b,s_ in L],y,ecart=e,maxi=1000)
def simple(n,nom,V,c): 
    if fait(n): w(nom,finit(pv(froid(n),V),0.,[(0.,9.,c)]))
def tel():
    """la vraie capture de la carte de Lyon, dans le téléphone habituel ; le city flou derrière"""
    im_=cv2.imread('%s/b_debut.png'%F_); fl=np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(im_,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))*.66); MT.Y0=404; f,g=telephone(fl); c=cv2.imread(ICI7+'/../reveillon3d/cap/carte-lyon.png'); h=int(round(c.shape[0]*LE/c.shape[1])); q=cv2.resize(c,(LE,h),interpolation=cv2.INTER_LANCZOS4); q=np.uint8(np.clip(q.astype(np.float32)*1.55-cv2.GaussianBlur(q,(0,0),1.5).astype(np.float32)*.55,0,255))
    y0=MT.Y0; n=min(H-y0,h); m=g[y0:y0+n,X0:X0+LE]; R=f[y0:y0+n,X0:X0+LE]; R[:]=np.uint8(q[:n]*m+R*(1-m)); return f
if __name__=='__main__':
    simple('b_debut','1-debut',VN,TITRE)
    simple('b_gardien','2-gardien',voile(250,560,.72),dit('gardien',('JE PLONGE PAS, MOI.',165),y=392))
    simple('b_claq','3a-claquettes',voile(300,640,.72),B2(('IL EST VENU EN','',140),('','CLAQUETTES-CHAUSSETTES.',112),y=372))
    simple('b_yanis','3b-yanis',voile(300,640,.72),dit('yanis',("C'EST DES CRAMPONS",140),("D'HIVER.",170),y=372,e=1.12))
    simple('b_bonnet','4-bonnet',voile(300,640,.70),B2(('ILS FONT DES PASSES','',132),('','AVEC UN BONNET.',158),y=372))
    simple('b_tram','5-tram',voile(300,640,.72),B2(("TOI, T'AS FAIT",'',132),('','TRENTE MINUTES DE TRAM',118),y=372))
    if fait('tel'): w('6-appli',finit(pv(tel(),voile(260,400,.60)),0.,[(0.,9.,B2(('TU VOIS LES ','CITY AUTOUR DE TOI.',112),y=338))]))
    if fait('b_fin'): froid('b_fin'); f=FI.Bache(coins(),VUE_FIN,marge=.085).pose(cv2.imread(F_+'/b_fin.png')); f=pv(f,voile(330,620,.62)); pop(dit('gardien',('FERMEZ LA CAGE,',150),("Y'A UN COURANT D'AIR.",118),y=262,e=1.10),f,1.); w('7-fin',f)
