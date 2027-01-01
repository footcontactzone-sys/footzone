"""« Blindé 7 » (1/01/2027) : le froid et la foule, posés sur les images 3D. Givre sur l'herbe, brume, nuit plus bleue, buée devant chaque bouche ; le city est plein.
python3 froid2d.py DOSSIER SORTIE plan…   (DOSSIER : images mises en style par anim.py, avec leur <plan>_base.exr)"""
import sys,os,math,pickle; ICB=os.path.dirname(os.path.abspath(__file__)); S1=ICB+'/../semaine1'; sys.path[:0]=[S1]
import cv2,numpy as np,OpenEXR,foule as F
A=lambda *a:np.array(a,float); cl=lambda x,a=0.,b=1.:np.clip(x,a,b)
def ss(a,b,x): t=cl((x-a)/(b-a)); return t*t*(3-2*t)
def bruit(sh,cell,seed,octaves=4):
    r=np.random.default_rng(seed); o=np.zeros(sh,np.float32); am=1.; s=0.
    for k in range(octaves): c=max(1.5,cell/2**k); g=r.random((int(sh[0]/c)+4,int(sh[1]/c)+4)).astype(np.float32); o+=am*cv2.resize(g,(int(g.shape[1]*c),int(g.shape[0]*c)),interpolation=cv2.INTER_CUBIC)[:sh[0],:sh[1]]; s+=am; am*=.55
    return o/s
def carreau(n,cell,seed,octaves=6):          # bruit qui se répète sans couture
    r=np.random.default_rng(seed); o=np.zeros((n,n),np.float32); am=1.
    for k in range(octaves): c=max(2,int(n/cell*2**k)); g=np.pad(r.random((c,c)).astype(np.float32),2,mode='wrap'); e=n/c; M=np.float32([[1/e,0,1.5+.5/e],[0,1/e,1.5+.5/e]]); o+=am*cv2.warpAffine(g,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); am*=.55
    return (o-o.min())/np.ptp(o)
TEX=carreau(1024,150,5); FIN_=np.random.default_rng(8).random((1024,1024)).astype(np.float32)
def monde(t,x,y,e):          # motif accroché au sol : il ne glisse pas quand la caméra bouge
    return cv2.remap(t,np.float32((x*e)%1024),np.float32((y*e)%1024),1,borderMode=cv2.BORDER_WRAP)
def bouffee(n,seed,dens=1.):
    """petit nuage de buée (n x n) : dense près de la bouche, il se défait en montant"""
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j].astype(np.float32); nb=lambda c,k,o=4:(lambda b:(b-b.min())/np.ptp(b))(bruit((n,n),n/c,seed*7+k,o)); u=(x+.72)/1.5; w=cl(u); x_=x+.30*(nb(2.6,1)-.5)*(.25+w); y_=y+.34*(nb(2.6,2)-.5)*(.25+w)          # volutes : le nuage s'élargit et se tord en s'éloignant
    ax=.40-.92*w; la=.10+.50*w**.8; e=np.exp(-((y_-ax)/la)**2*1.3)*ss(-.06,.04,(x_+.72)/1.5)*(1-ss(.45,1.02,(x_+.72)/1.5)); b=.60*nb(3.2,3,5)+.40*nb(8.,4,3); return cl(e*(.25+1.25*ss(.28,.80,b))*(1.05-.40*w)*dens)*ss(1.,.86,np.abs(x))*ss(1.,.86,np.abs(y))
def pose_buee(f,x,y,t,seed,sens=1,dens=1.,op=.80):
    """(x,y) : la bouche ; t : taille en pixels ; sens : 1 vers la droite, -1 vers la gauche"""
    n=max(10,int(t)); m=bouffee(max(48,n),seed,dens); m=m if n>=48 else cv2.resize(m,(n,n),interpolation=cv2.INTER_AREA); n=m.shape[0]; m=m[:,::-1] if sens<0 else m; X=int(x-(n*.15 if sens>0 else n*.85)); Y=int(y-n*.69); H,W=f.shape[:2]; a0,b0,a1,b1=max(0,X),max(0,Y),min(W,X+n),min(H,Y+n)
    if a1<=a0 or b1<=b0: return
    q=m[b0-Y:b1-Y,a0-X:a1-X][...,None]*op; f[b0:b1,a0:a1]=f[b0:b1,a0:a1]*(1-q)+np.float32((255,247,236))*q
class Image_:
    def __init__(s,D,plan,gens,bouches):
        """gens : liste de placement.pres ; bouches : {perso: (dx,dy,dz dans la tête, taille, sens, dens)}"""
        s.plan=plan; s.f=cv2.imread('%s/%s_000.jpg'%(D,plan)); s.c=pickle.load(open('%s/%s_000.pkl'%(D,plan),'rb')); p={}
        for q in OpenEXR.File('%s/%s_base.exr'%(D,plan)).parts:
            for k,v in q.channels.items():
                if 'Depth' in k: p['z']=v.pixels
                if 'Object Index' in k: p['i']=v.pixels
        z,i=[(v[...,0] if v.ndim>2 else v).astype(np.float32) for v in(p['z'],p['i'])]; s.H,s.W=s.f.shape[:2]; s.Z=cv2.resize(np.minimum(z,900),(s.W,s.H),interpolation=cv2.INTER_NEAREST); s.I=np.round(cv2.resize(i,(s.W,s.H),interpolation=cv2.INTER_NEAREST)); v=s.c['vue']; s.cam,s.to,s.lens=v['cam'],v['to'],v['lens']; s.gens,s.bouches=gens,bouches
        C,Fw,R,U=F.cam_(s.cam,s.to); X,Y=np.meshgrid(np.arange(s.W)+.5,np.arange(s.H)+.5); fo=s.lens/24*s.H; d=s.Z[...,None]*(Fw+R*((X-s.W/2)/fo)[...,None]-U*((Y-s.H/2)/fo)[...,None]); s.P=np.float32(C+d); s.heros=cv2.dilate((((s.I>=10)&(s.I<90))|(s.I==97)).astype(np.uint8),cv2.getStructuringElement(2,(9,9)))
        s.M=cv2.GaussianBlur(s.heros.astype(np.float32),(0,0),.8); s.sol=(np.abs(s.P[...,2])<.12)&(s.heros==0)&(s.Z<140)&(s.P[...,1]<60)
    def froid_decor(s,f):
        """nuit plus bleue et givre au sol (le décor seulement)"""
        g=f.astype(np.float32); L=g@np.float32([.11,.59,.30]); z=s.Z; hors=(1-s.M)
        mag=cl((np.minimum(g[...,0],g[...,2])-g[...,1])/70.)*hors          # violets et roses : on les ramène vers le bleu nuit
        nav=L[...,None]*np.float32((1.62,.98,.52))+np.float32((14,4,0)); bl=BLEU.get(s.plan,.72); g=g*(1-bl*mag[...,None])+nav*(bl*mag)[...,None]
        x,y=s.P[...,0],s.P[...,1]; pe=cl(26./np.maximum(z,1)); n=monde(TEX,x,y,9.)*.62+monde(TEX,x+31,y+17,34.)*.38; grain=monde(FIN_,x,y,46.)*pe+.5*(1-pe); ve=cl((g[...,1]-np.maximum(g[...,0],g[...,2]))/60.)          # l'herbe, pas les lignes
        k=ss(.30,.60,n)*(.55+.45*grain)*.74+.20; k=k*s.sol*ve; k=cv2.GaussianBlur(np.float32(k),(0,0),.8); g=g*(1-k[...,None])+np.float32((246,238,222))*(.55+.45*cl(L/130.))[...,None]*k[...,None]
        br=(monde(FIN_,x*1.0+3,y,61.)>.985)&s.sol&(n>.45); br=cv2.GaussianBlur(np.float32(br),(0,0),1.0)*1.7*pe; g+=br[...,None]*np.float32((120,110,95)); return np.uint8(cl(g,0,255))
    def brume(s,f):
        z=np.where(s.heros>0,np.minimum(s.Z,400),s.Z); k=(1-np.exp(-cl(z-24,0,400)/150.))*.55*cl(1.15-s.P[...,2]/34.,.25,1.); k=cv2.GaussianBlur(np.float32(k),(0,0),2.2)*(1-.92*s.M*(s.Z<45)); b=.80+.40*cv2.resize(TEX,(s.W,s.H)); k=cl(k*b)[...,None]; return f*(1-k)+np.float32((206,158,112))*k
    def foule(s,f):
        P=F.Plan.__new__(F.Plan); F.W,F.H=s.W,s.H; C,Fw,R,U=F.cam_(s.cam,s.to); G=A(Fw[0],Fw[1],0); G/=np.linalg.norm(G); P.cam,P.to,P.lens,P.L,P.G,P.R,P.C,P.E,P.Z=s.cam,s.to,s.lens,s.gens,G,R,C,f,s.Z; P.m=1; P.silhouette=lambda t:s.M; s.PL=P; return P.image(0.,f)
    def tete(s,g):
        """bouche d'un spectateur sur l'image : haut du dessin, un peu dessous"""
        P=s.PL; u,d=P.ou(g,0.); V=(P.C[0]+P.G[0]*d+P.R[0]*u,P.C[1]+P.G[1]*d+P.R[1]*u,0.); x,y,p,e=F.proj(V,s.cam,s.to,s.lens,s.W,s.H); G=F.gens(g['c']); im=G(g.get('t',0.)); k=e/G.o[3]; a=im[...,3]>120; ys=np.where(a.any(1))[0]; h=ys[-1]-ys[0]; hh=max(3,int(.155*h if h>330 else .20*h)); r=a[ys[0]:ys[0]+hh]; xs=np.where(r.any(0))[0]; cx=xs.mean(); return x+(G.b[2]+cx-G.o[0])*k,y+(G.b[0]+ys[0]+hh*.74-G.o[1])*k,hh*k,p
    def buees(s,f):
        f=f.astype(np.float32); L=[]
        for j,g in enumerate(s.gens):
            x,y,h,p=s.tete(g); xi,yi=int(cl(x,0,s.W-1)),int(cl(y,0,s.H-1))
            if s.Z[yi,xi]<p-3 and s.heros[yi,xi]: continue
            sg=SENS.get(g['c'][2:],1 if j%2 else -1)*(-1 if g.get('inv') else 1); t=h*(1.0+.4*((j*7)%5)/5)
            if (j*3)%4==0 and len(s.gens)>12: continue          # tout le monde ne souffle pas en même temps
            L.append((p,x+sg*h*.40,y+h*.06,t,40+j,sg,.80,False))
        for c,(o,t,sg,de) in s.bouches.items():
            HD=s.c['HD'][c]; w=HD@A(*o,1.); x,y,p,e=F.proj(w[:3],s.cam,s.to,s.lens,s.W,s.H); L.append((p,x,y,t*e,90+len(c),sg,de,True))
        for p,x,y,t,se,sg,de,he in sorted(L,key=lambda q:-q[0]):
            if he: pose_buee(f,x,y,t,se,sg,de,.95); continue
            av=f.copy(); pose_buee(f,x,y,t,se,sg,de); m=s.M[...,None]; f=f*(1-m)+av*m          # la buée des gens du fond reste derrière les persos de devant
        return f
    def ombres_quai(s,f):
        """ombres sous les pieds sur un sol en hauteur (le quai) : celles de trait.py ne marchent qu'à la hauteur de la pelouse"""
        o=np.ones((s.H,s.W),np.float32); X,Y=s.P[...,0],s.P[...,1]
        for x,y,a,b,t in s.c.get('ombres_sol') or (): u,v=(X-x)*np.cos(t)+(Y-y)*np.sin(t),(Y-y)*np.cos(t)-(X-x)*np.sin(t); o*=1-.62*ss(0,1,cl(1.5*(1-np.hypot(u/a,v/b))))
        m=cv2.GaussianBlur(((np.abs(s.P[...,2]-QUAI[s.plan])<.15)&(s.heros==0)).astype(np.float32),(0,0),.8); o=(1-(1-o)*m)[...,None]; return np.uint8(f*(o+(1-o)*np.float32((.30,.14,.12))))
    def __call__(s):
        f=s.froid_decor(s.f); f=s.ombres_quai(f) if s.plan in QUAI else f; f=np.uint8(cl(s.brume(f.astype(np.float32)),0,255)); f=s.foule(f); b=FLOU.get(s.plan,0.)
        if b: m=s.M[...,None]; ho=cv2.GaussianBlur(1-s.M,(0,0),b)[...,None]; f=f*m+cv2.GaussianBlur(f*(1-m),(0,0),b)/np.maximum(ho,.02)*(1-m)          # le fond un peu flou, sans bavure du perso de devant
        import glace2d as GL; f=GL.pose(f.astype(np.float32),s.c,s.cam,s.to,s.lens,s.W,s.H)          # goutte et mini glaçons
        f=s.buees(f); f=f*np.float32((1.03,1.0,.965)); return np.uint8(cl(f,0,255)+.5)
BLEU=dict(k_gele=.40)          # part de bleu nuit sur les violets et les roses : moins fort quand on veut garder les couleurs décalées du décor
FLOU=dict(b_gardien=2.4,b_fin=.75,b_debut=.6)          # léger flou de profondeur : les bords des gens du fond sont doux
QUAI=dict(b_tram=.90)
SENS=dict(hugo=-1,ravi=1,moussa=1,nassim=1,kevin=-1,ines=-1,rayan=-1,lucas=1)
def pres(L): return [dict(c=c,u=u,d=d,t=q[0] if q else 0.) for c,u,d,*q in L]
PLANS=dict(
 b_debut=(pres([('f_ibrahim',-8.0,47.,.5),('f_mehdi',-10.6,58.,.3),('f_kevin',-5.4,66.,.0),('f_hugo',-14.4,72.,.2),('f_moussa',-9.0,78.,.0),('f_ancien',-17.6,90.,.0),('f_yanis',-14.6,92.,.0),('f_mathis',-11.6,91.,.1),('f_bilal',-6.4,93.,.2),('f_theo',-3.4,92.,.3),('f_ravi',6.9,70.,.4),('f_jordan',9.4,58.,.0),('f_wei',7.0,86.,.0),('f_ines',10.,92.,.4),('f_aminata',13.2,92.,.1),('g_rayan',12.6,64.,.0),('h_lucas',16.,76.,.2)]),dict(karim=((0.,-1.20,-.62),2.5,-1,.80),sofiane=((0.,-1.2,-.62),2.6,1,.9))),
 b_gardien=(pres([('f_karim',-3.05,23.1,.0),('f_hugo',3.0,23.4,.2),('f_ibrahim',4.95,28.4,.5),('f_mehdi',-5.3,28.2,.2),('f_yanis',2.0,29.,.0),('f_ancien',-2.0,29.2,.0)]),dict(sofiane=((.10,-1.25,-.72),3.3,1,1.75))),
 b_fin=(pres([('f_karim',-5.1,33.0,.1),('f_hugo',-2.55,33.3,.2),('f_mehdi',.0,33.0,.4),('f_ravi',2.55,33.3,.4),('f_ibrahim',5.2,33.0,.5),('f_yanis',-4.0,37.4,.0),('f_ancien',-1.35,37.8,.0),('f_mathis',1.3,37.4,.1),('f_moussa',4.0,37.7,.0),('f_theo',6.9,37.4,.2),('f_jordan',-6.9,37.6,.0)]),dict(sofiane=((.10,-1.25,-.72),3.3,1,1.6))))
PLANS.update(          # 1/01, Footzone 2 : Yanis et le bonnet
 b_yanis=(pres([('f_karim',-7.2,31.,.0),('f_ibrahim',8.2,31.5,.5),('f_mehdi',-11.6,38.,.2),('f_hugo',11.6,37.,.2),('f_moussa',-5.2,46.,.0),('f_kevin',5.4,45.,.0),('f_ravi',-15.,51.,.4),('f_jordan',15.5,49.,.0),('f_ancien',-9.6,57.,.0),('f_mathis',9.4,57.,.1),('f_theo',-3.0,61.,.3),('f_bilal',18.6,61.,.2),('f_ines',3.2,62.,.4),('f_nassim',-19.5,62.,.2),('g_rayan',-16.5,70.,.0),('h_lucas',16.,72.,.2)]),dict(yanis=((.30,-1.25,-.72),1.7,1,.75))),
 b_bonnet=(pres([('f_karim',-11.0,47.,.0),('f_ibrahim',3.0,45.,.5),('f_mehdi',11.6,49.,.2),('f_hugo',15.0,56.,.2),('f_kevin',-7.6,57.,.0),('f_ancien',-13.8,61.,.0),('f_mathis',6.6,61.,.1),('f_theo',-.6,62.,.3),('f_ravi',-10.4,70.,.4),('f_bilal',10.8,68.,.2),('f_yanis',-4.4,72.,.0),('f_ines',16.6,71.,.4),('f_nassim',3.4,74.,.2),('g_rayan',-17.5,74.,.0),('h_lucas',18.,79.,.2)]),dict(moussa=((.1,-1.25,-.66),2.5,1,.9),jordan=((.0,-1.25,-.66),2.5,-1,.9))),
 b_tram=([],dict(theo=((.42,-1.25,-.80),1.7,1,.85))))
FLOU.update(b_yanis=1.0,b_bonnet=.9,b_tram=.7)
if __name__=='__main__':
    D,S=sys.argv[1:3]; os.makedirs(S,exist_ok=True)
    for n in sys.argv[3:] or PLANS: cv2.imwrite('%s/%s.png'%(S,n),Image_(D,n,*PLANS[n])()); print(n,flush=True)
