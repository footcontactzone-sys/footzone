"""Les deux couvertures à comparer de « 1 degré » (étape 3) : même titre, seule l'image change.   python3 couvertures.py DOSSIER_STYLE SORTIE [température]"""
import sys,os; D,S=sys.argv[1:3]; DEG=sys.argv[3] if len(sys.argv)>3 else '1'; ICI7=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICI7,ICI7+'/../semaine1']; sys.argv=['x','/tmp/b7/_.mp4']
import glace2d as GL, froid2d as FR; from froid2d import *; from moteur import *
G=[dict(g,z=-.42) for g in pres([('f_karim',-2.64,18.3,.0),('f_hugo',2.92,18.3,.2)])]
Y=pres([('f_ibrahim',-9.,46.,.5),('f_karim',-5.4,50.,.0),('f_mehdi',-12.5,52.,.2),('f_hugo',6.,48.,.2),('f_jordan',9.6,52.,.0),('f_ravi',-1.8,56.,.4),('f_kevin',2.6,58.,.0)])
PL=dict(k_gele=(G,dict(sofiane=((.10,-1.25,-.80),2.3,1,1.10)),2.6,.78),k_claquettes=(Y,dict(yanis=((.15,-1.15,-.66),1.7,1,.80)),9.,.66))
def givre(s,f,y0=None):
    """givre sur ce qui regarde vers le haut (capuche, épaules, manches) : des petits cristaux, pas une couche de peinture"""
    P=cv2.GaussianBlur(s.P,(0,0),2.); dx=np.gradient(P,axis=1); dy=np.gradient(P,axis=0); N=np.cross(dy,dx); N/=np.linalg.norm(N,axis=2)[...,None]+1e-6; N*=np.sign((N@np.float32(F.cam_(s.cam,s.to)[1]))*-1)[...,None]; up=ss(.30,.80,N[...,2]); k=s.I%10; tis=((s.I>=10)&(s.I<90)&(k>=4)).astype(np.float32); n=bruit((s.H,s.W),70,3,6); n=(n-n.min())/np.ptp(n); g=np.random.default_rng(2).random((s.H,s.W)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1.1); g=(g-g.min())/np.ptp(g); m=up*tis*ss(.40,.62,n)*ss(.40,.62,g)*.72; m=cv2.GaussianBlur(np.float32(m),(0,0),.7)[...,None]; return f*(1-m)+np.float32((255,250,240))*m
def couture(s):
    """efface le trait entre la chaussette du pied et celle du tibia (retouche de cette image fixe seulement)"""
    R=np.zeros((s.H,s.W),np.uint8); cv2.fillPoly(R,[np.int32([(446,1541),(484,1549),(490,1642),(470,1664),(434,1660),(440,1640)])],1); g=s.f@np.float32([.11,.59,.30]); m=((g<cv2.GaussianBlur(np.float32(g),(0,0),7)-9)&(R>0)).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5),np.uint8))*R; s.f=cv2.inpaint(s.f,m,5,cv2.INPAINT_TELEA)
def image(n):
    gens,b,fl,so=PL[n]; s=Image_(D,n,gens,b); (couture(s) if n=='k_claquettes' else None); f=s.froid_decor(s.f); f=np.uint8(cl(s.brume(f.astype(np.float32)),0,255)); f=s.foule(f).astype(np.float32); m=s.M[...,None]; ho=cv2.GaussianBlur(1-s.M,(0,0),fl)[...,None]; fond=cv2.GaussianBlur(f*(1-m),(0,0),fl)/np.maximum(ho,.02)
    yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); v=1-.35*ss(.45,1.05,np.hypot((xx-s.W/2)/s.W*1.1,(yy-s.H*.52)/s.H)); L=fond@np.float32([.11,.59,.30]); fond=(fond*.84+L[...,None]*np.float32((1.5,.95,.55))*.16)*so*v[...,None]          # fond simple : flou, plus sombre, bleu nuit ; le sujet ressort
    ld=cv2.GaussianBlur(s.M,(0,0),38)[...,None]*np.float32((90,62,30))*.55; f=givre(s,f); f=f*m+(fond+ld)*(1-m); f=GL.pose(f,s.c,s.cam,s.to,s.lens,s.W,s.H); f=s.buees(f); return np.uint8(cl(f*np.float32((1.02,1.,.985)),0,255))
def buees(s,f):
    f=f.astype(np.float32)
    for c,(o,t,sg,de) in s.bouches.items(): HD=s.c['HD'][c]; w=HD@A(*o,1.); x,y,p,e=F.proj(w[:3],s.cam,s.to,s.lens,s.W,s.H); pose_buee(f,x,y,t*e,90+len(c),sg,de,.95)
    return f
Image_.buees=buees
MOT={'0':'ZÉRO DEGRÉ,','1':'1 DEGRÉ,'}.get(DEG,DEG+' DEGRÉS,')
if __name__=='__main__':
    os.makedirs(S,exist_ok=True); TI=haut((MOT,'',168),('','CITY BLINDÉ',168),y=418,e=1.13); V=voile(300,700,.62)
    for n,q in(('k_gele','couverture-1-gardien-gele'),('k_claquettes','couverture-2-claquettes')): f=pv(image(n),V); SIG.pose(f); TI.pose(f); cv2.imwrite('%s/%s.jpg'%(S,q),f,[1,95]); print(q)
