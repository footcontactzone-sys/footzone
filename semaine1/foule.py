"""Remplit le city (29/12, Kilyan : « le city est trop vide, j'ai pas fait 20 personnages pour rien »).
python3 foule.py range_gens DOSSIER        range les spectateurs calculés par anim.py (gestes_foule.py) dans gens/<nom>.npz
python3 foule.py range_fonds DOSSIER       range les fonds vides (anim.py, "vide":1) dans fonds/<plan>.jpg + .npz (distance, caméra)
python3 foule.py essai PLAN t1,t2… SORTIE.jpg      images de contrôle
python3 foule.py fait PLAN…                fabrique anim_f/<plan>.mp4 (24 images/s) : les montages le prennent tout seul
Placement : placement.py (u : à gauche/à droite, d : distance de la caméra, en unités de la scène). Les persos du plan passent devant ; ce qui est devant dans le décor (but, poteaux) cache les gens."""
import sys,os,glob,json,pickle,subprocess,math,cv2,numpy as np; ICF=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path[:0]=[ICF]
import anime; from anime import Seq; W,H=810,1440; A=lambda *a:np.array(a,float); SC=((0.,-55.,8.2),(0.,0.,5.35),90.)          # caméra des spectateurs (405 x 720)
def cam_(cam,to):
    C=A(*cam); F=A(*to)-C; F/=np.linalg.norm(F); R=np.cross(F,[0,0,1.]); R/=np.linalg.norm(R); return C,F,R,np.cross(R,F)
def proj(V,cam,to,lens,w,h):
    C,F,R,U=cam_(cam,to); v=A(*V)-C; d=v@F; f=lens/24*h; return w/2+v@R/d*f,h/2-v@U/d*f,d,f/d
def range_gens(D):
    os.makedirs(ICF+'gens',exist_ok=True); V=json.load(open(D+'/vitesses.json')) if os.path.exists(D+'/vitesses.json') else {}
    for n in sorted({os.path.basename(f)[:-9] for f in glob.glob(D+'/*_[0-9][0-9][0-9].webp')}):
        F=sorted(glob.glob(D+'/%s_[0-9][0-9][0-9].webp'%n)); I=[cv2.imread(f,-1) for f in F]; M=np.max([i[...,3] for i in I],0)>8; y,x=np.where(M); b=(max(0,y.min()-3),min(720,y.max()+4),max(0,x.min()-3),min(405,x.max()+4)); T=[int(f[-8:-5])/24 for f in F]
        np.savez(ICF+'gens/%s.npz'%n,t=np.float32(T),b=b,v=V.get(n[2:],18.3 if n[0] in 'gh' else 0.),n=len(I),**{'i%02d'%k:cv2.imencode('.webp',i[b[0]:b[1],b[2]:b[3]],[cv2.IMWRITE_WEBP_QUALITY,90])[1] for k,i in enumerate(I)}); print(n,len(I),b,round(float(V.get(n[2:],0.)),1),os.path.getsize(ICF+'gens/%s.npz'%n)//1000,'ko')
def range_fonds(D):
    import OpenEXR; os.makedirs(ICF+'fonds',exist_ok=True)
    for f in sorted(glob.glob(D+'/*_000.jpg')):
        n=os.path.basename(f)[:-8]; c=pickle.load(open(D+'/%s_000.pkl'%n,'rb')); Z=next(v.pixels for q in OpenEXR.File(D+'/%s_base.exr'%n).parts for k,v in q.channels.items() if 'Depth' in k); Z=Z[...,0] if Z.ndim>2 else Z; cv2.imwrite(ICF+'fonds/%s.jpg'%n,cv2.imread(f),[1,96]); np.savez_compressed(ICF+'fonds/%s.npz'%n,z=np.float16(np.minimum(Z,900)),cam=c['vue']['cam'],to=c['vue']['to'],lens=c['vue']['lens']); print(n,end=' ')
    print()
class Gens:
    """un spectateur : ses dessins, et l'image du milieu qui suit le mouvement"""
    M={}
    def __init__(s,n): z=np.load(ICF+'gens/%s.npz'%n); s.n=n; s.t=z['t']; s.b=z['b']; s.v=float(z['v']); s.I=[cv2.imdecode(z['i%02d'%k],-1) for k in range(int(z['n']))]; s.cyc=n[0] in 'gh'; s.F={}; s.o=proj((0,0,0),*SC,405,720)
    def flux(s,i,j):
        if (i,j) not in s.F:
            g=lambda im:cv2.cvtColor(np.uint8(im[...,:3]*(im[...,3:]/255.)+127*(1-im[...,3:]/255.)),cv2.COLOR_BGR2GRAY); d=cv2.DISOpticalFlow_create(1); d.setFinestScale(0); a,b=g(s.I[i]),g(s.I[j]); s.F[i,j]=(d.calc(a,b,None),d.calc(b,a,None))
        return s.F[i,j]
    def __call__(s,t):
        n=len(s.t)
        if s.cyc: p=s.t[1]-s.t[0]; q=(t/p)%n; i=int(q); u=q-i; j=(i+1)%n
        else:
            T=float(s.t[-1]); t=t%(2*T); t=2*T-t if t>T else t; i=min(n-2,max(0,int(np.searchsorted(s.t,t+1e-4))-1)); j=i+1; u=float(np.clip((t-s.t[i])/(s.t[j]-s.t[i]),0,1))          # après le geste il revient en douceur à sa pose de départ
        a,b=s.I[i],s.I[j]
        if u<.06: return a
        if u>.94: return b
        f,g=s.flux(i,j); h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); wa=lambda im,v,k:cv2.remap(im,X-v[...,0]*k,Y-v[...,1]*k,1,borderMode=0); pr=lambda im:np.dstack([np.uint8(im[...,:3]*(im[...,3:]/255.)),im[...,3]]); a_,b_=wa(pr(a),f,u),wa(pr(b),g,1-u); e=cv2.absdiff(a_,b_).max(2); r=cv2.addWeighted(a_,1-u,b_,u,0) if (e>45).mean()<.02 else (a_ if u<.5 else b_); al=np.maximum(r[...,3:],1)/255.; return np.dstack([np.uint8(np.clip(r[...,:3]/al,0,255)),r[...,3]])
def gens(n):
    if n not in Gens.M: Gens.M[n]=Gens(n)
    return Gens.M[n]
class Plan:
    def __init__(s,n,L):
        z=np.load(ICF+'fonds/%s.npz'%n); s.E=cv2.imread(ICF+'fonds/%s.jpg'%n); s.Z=np.float32(z['z']); s.cam,s.to,s.lens=tuple(z['cam']),tuple(z['to']),float(z['lens']); s.L=L; C,F,R,U=cam_(s.cam,s.to); G=A(F[0],F[1],0); G/=np.linalg.norm(G); s.G,s.R,s.C=G,R,C; s.q=Seq(n,brut=True); s.m=None; global W,H; H,W=s.q.brut(0).shape[:2]          # 810 x 1440 ou 1080 x 1920
        if s.Z.shape!=(H,W): s.Z=cv2.resize(s.Z,(W,H),interpolation=cv2.INTER_NEAREST); s.E=cv2.resize(s.E,(W,H),interpolation=cv2.INTER_CUBIC)
        if os.path.exists(ICF+'masques/%s.npz'%n): z=np.load(ICF+'masques/%s.npz'%n); s.m=z['m']; s.K=cv2.getStructuringElement(2,(7,7)); s.mc={}
    def ou(s,g,t):
        """place au sol au temps t"""
        u,d=g['u'],g['d']
        if g['c'][0] in 'gh': a=1.15*(1 if g['c'][0]=='g' else -1); v=gens(g['c']).v*g.get('vit',1.); u+=math.sin(a)*v*t; d-=math.cos(a)*v*t*g.get('vers',.35)
        return u,d
    def silhouette(s,t):
        """silhouette exacte (calculée en 3D), trait compris ; entre deux dessins elle suit le même mouvement que l'image"""
        q=s.q; i=int(np.searchsorted(q.t,t+1e-4)-1); i=max(0,min(i,len(q.t)-1)); g=lambda j:cv2.resize(cv2.dilate(np.unpackbits(s.m[j])[:810*1440].reshape(1440,810),s.K).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); a=g(i); u=0.
        if i<len(q.t)-1: u=float((t-q.t[i])/(q.t[i+1]-q.t[i]))
        if u>.04:
            f=q.flux(i) if (cv2.absdiff(q.brut(i),q.brut(i+1)).max(2)>12).mean()>=2e-5 else None
            if f is not None: X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); wa=lambda im,v,k:cv2.remap(im,X-v[...,0]*k,Y-v[...,1]*k,1,borderMode=1); a=np.maximum(wa(a,f[0],u),wa(g(i+1),f[1],1-u)) if not q.fige(i,u) else a
        return cv2.GaussianBlur(a,(0,0),.7)
    def devant(s,f):
        """ce qui bouge dans le plan : les persos principaux (tout ce qui n'est ni le fond ni une ombre)"""
        d=cv2.absdiff(f,s.E).max(2); m=(cv2.GaussianBlur(d,(0,0),.9)>40); r=(f.astype(np.float32)+4)/(s.E.astype(np.float32)+4); lo,hi=r.min(2),r.max(2); om=(hi<1.03)&(lo>.42)&(hi-lo<.16); m&=~om; m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(7,7))); C_,hi_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=np.zeros_like(m)
        if hi_ is None: return o.astype(np.float32)
        for c,h in zip(C_,hi_[0]):
            if h[3]<0 and cv2.contourArea(c)>260: cv2.drawContours(o,[c],-1,1,-1)
        for c,h in zip(C_,hi_[0]):
            if h[3]>=0 and cv2.contourArea(c)>300:
                x,y,w,k=cv2.boundingRect(c); q=np.zeros((k,w),np.uint8); cv2.drawContours(q,[c-[x,y]],-1,1,-1); q=cv2.erode(q,np.ones((3,3),np.uint8))
                if q.sum()>150 and np.percentile(d[y:y+k,x:x+w][q>0],75)<40: o[y:y+k,x:x+w][q>0]=0          # un vrai trou (entre le bras et le corps) : on voit derrière
        return cv2.GaussianBlur(o.astype(np.float32),(0,0),.7)
    def image(s,t,f=None,tq=None):
        f=s.q.fluide(t) if f is None else f; M=(s.silhouette(t if tq is None else tq) if s.m is not None else s.devant(f))[...,None]; B=f.astype(np.float32); P=[]
        for g in s.L:
            u,d=s.ou(g,t); V=(s.C[0]+s.G[0]*d+s.R[0]*u,s.C[1]+s.G[1]*d+s.R[1]*u,g.get('z',0.)); x,y,p,e=proj(V,s.cam,s.to,s.lens,W,H); P.append((p,x,y,e,g))
        for p,x,y,e,g in P:          # ombres au sol
            a=e*(1.75 if 'wei' not in g['c'] and 'sofiane' not in g['c'] else 2.6); b=max(2.,a*min(.30,s.C[2]/p*.95)); x0,x1,y0,y1=[int(v) for v in(max(0,x-2*a),min(W,x+2*a),max(0,y-3*b),min(H,y+3*b))]
            if x1-x0<4 or y1-y0<4: continue
            X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); o=np.exp(-(((X-x)/a)**2+((Y-y)/b)**2)*1.3)*.62*(s.Z[y0:y1,x0:x1]>p-2.5); B[y0:y1,x0:x1]*=(1-o)[...,None]
        for p,x,y,e,g in sorted(P,key=lambda v:-v[0]):
            G_=gens(g['c']); im=G_(max(0.,t-g['des']) if 'des' in g else t+g.get('t',0.));          # « des » : il attend sans bouger, puis son geste part à cette seconde du plan (réaction au petit pont)
            k=e/G_.o[3]; X0=x+(G_.b[2]-G_.o[0])*k; Y0=y+(G_.b[0]-G_.o[1])*k; w,h=im.shape[1]*k,im.shape[0]*k; x0,y0,x1,y1=int(math.floor(X0)),int(math.floor(Y0)),int(math.ceil(X0+w)),int(math.ceil(Y0+h))
            if x1<=0 or x0>=W or y1<=0 or y0>=H: continue
            pm=np.dstack([im[...,:3].astype(np.float32)*(im[...,3:]/255.),im[...,3]/255.]); 
            if k<.75: pm=cv2.GaussianBlur(pm,(0,0),.42/k)
            r=cv2.warpAffine(pm,np.float32([[k,0,X0-x0],[0,k,Y0-y0]]),(x1-x0,y1-y0),flags=1); a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x1),min(H,y1); r=r[b0-y0:b1-y0,a0-x0:a1-x0]; dc=max(1,int(round(1.0*min(1.6,p/45)))); dl=lambda v,q:cv2.warpAffine(v,np.float32([[1,0,q],[0,1,0]]),(v.shape[1],v.shape[0])); r=np.dstack([dl(r[...,0],-dc),r[...,1],dl(r[...,2],dc),r[...,3]]); z=s.Z[b0:b1,a0:a1]; oc=cv2.GaussianBlur((z>p-1.5).astype(np.float32),(0,0),.6); br=min(.24,.05+.0035*max(0,p-22)); c=r[...,:3]*(1-br)*.95+np.float32((120,62,72))*br*r[...,3:];          # un voile de nuit : la scène reste devant
            al=(r[...,3]*oc)[...,None]; B[b0:b1,a0:a1]=B[b0:b1,a0:a1]*(1-al)+c*oc[...,None]
        return np.uint8(np.clip(B*(1-M)+f*M,0,255)+.5)
def fait(n,L,fps=24):
    P=Plan(n,L); os.makedirs(ICF+'anim_f',exist_ok=True); T=np.arange(0,float(P.q.t[-1])+1e-3,1/fps); tm=ICF+'anim_f/%s_tmp.mp4'%n; q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv444p',tm],stdin=subprocess.PIPE)
    from placement import TEMPS; w=TEMPS.get(n)
    for t in T: q.stdin.write(P.image(float(t),P.q.fluide(w(float(t))) if w else None,w(float(t)) if w else None).tobytes())
    q.stdin.close(); assert q.wait()==0; os.rename(tm,ICF+'anim_f/%s.mp4'%n); json.dump(dict(t=[round(float(t),4) for t in T]),open(ICF+'anim_f/%s.json'%n,'w')); print(n,len(T),'images',len(L),'personnes',round(os.path.getsize(ICF+'anim_f/%s.mp4'%n)/1e6,1),'Mo',flush=True)
def vide(n,L,nom,duree,fps=24):
    """le même endroit sans les persos principaux, avec les gens : anim_f/<nom>"""
    P=Plan(n,L); T=np.arange(0,duree+1e-3,1/fps); P.silhouette=lambda t:np.zeros((H,W),np.float32); P.m=1; tm=ICF+'anim_f/%s_tmp.mp4'%nom; q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv444p',tm],stdin=subprocess.PIPE)
    for t in T: q.stdin.write(P.image(float(t),P.E).tobytes())
    q.stdin.close(); assert q.wait()==0; os.rename(tm,ICF+'anim_f/%s.mp4'%nom); json.dump(dict(t=[round(float(t),4) for t in T]),open(ICF+'anim_f/%s.json'%nom,'w')); print(nom,len(T),'images')
if __name__=='__main__':
    q=sys.argv[1]
    if q=='range_gens': range_gens(sys.argv[2])
    elif q=='range_fonds': range_fonds(sys.argv[2])
    else:
        from placement import PLACES
        if q=='vide': vide(sys.argv[2],PLACES[sys.argv[2]],sys.argv[3],float(sys.argv[4]))
        elif q=='essai': P=Plan(sys.argv[2],PLACES[sys.argv[2]]); cv2.imwrite(sys.argv[4],np.hstack([P.image(float(t)) for t in sys.argv[3].split(',')]),[1,93])
        else: [fait(n,PLACES[n]) for n in sys.argv[2:]]
