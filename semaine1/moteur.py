"""Moteur de montage des vidéos de la semaine (images fixes 3D, petits zooms, gros textes, vraie appli). Utilisé par v_*.py :
python3 v_recruteur.py SORTIE.mp4 [--prise 1] [--fixes 0,1.2] [--sans-voix] [--son VIDEO]     1080 x 1920, 24 images/s
La voix : ../voix/semaine1-<nom>.mp3. Les temps des mots : mots/<nom>-prise<N>.json."""
import sys,os,json,math,subprocess,re; ICI1=os.path.dirname(os.path.abspath(__file__)); AV=sys.argv[1:]
def _opt(n,d=None):
    if n in AV: q=AV.index(n); v=AV[q+1]; del AV[q:q+2]; return v
    return d
PRISE=_opt('--prise','1'); FX=_opt('--fixes'); FX=[float(x) for x in FX.split(',')] if FX else None; SANS='--sans-voix' in AV; SON=_opt('--son'); AV=[a for a in AV if a!='--sans-voix']; OUT_=AV[0]
sys.argv=['x',OUT_,'-','-']; sys.path.insert(0,ICI1+'/../humilie'); from montage import *; import montage as MT
e=1e-6; IM={}; G3_=ICI1+'/../3d/'; HAND=ICI1+'/../stmg3d/hand.ttf'; MARK=ICI1+'/../stmg3d/marker.ttf'
class Voix:
    """temps des mots de la prise choisie ; edits : blancs raccourcis (négatif) ou allongés (positif), en temps de la prise"""
    def __init__(s,nom,edits=()):
        s.nom=nom; s.M=json.load(open(ICI1+'/mots/%s-prise%s.json'%(nom,PRISE))); s.E=sorted(edits); s.mp3=ICI1+'/../voix/semaine1-%s.mp3'%nom
    def sh(s,t): return t+sum(d for c,d in s.E if t>c+1e-6)
    def _i(s,m,k): L=[i for i,(w,a,b) in enumerate(s.M) if re.sub(r'[.,?]','',w.lower())==m.lower()]; return L[k]
    def __call__(s,m,k=0): return s.sh(s.M[s._i(m,k)][1])
    def fin(s,m,k=0): return s.sh(s.M[s._i(m,k)][2])
    def brut(s,m,k=0): return s.M[s._i(m,k)][1:]
    def total(s): return s.sh(s.M[-1][2])
def pose_a(c,f,op,dx,dy):
    """pose un texte décalé de (dx, dy)"""
    y0,y1,x0,x1=c.b; y0+=int(dy); y1+=int(dy); x0+=int(dx); x1+=int(dx)
    if op>.01 and x0>=0 and y0>=0 and x1<=W and y1<=H: R=f[y0:y1,x0:x1]; R[:]=np.uint8(np.clip(R*(1-c.A*op)+c.C*op+.5,0,255))
SQ_={}
def an(n,t):
    """plan animé n (anim/<n>.mp4), à la seconde t du plan"""
    from anime import Seq
    if n not in SQ_: SQ_.clear() if len(SQ_)>1 else None; SQ_[n]=Seq(n)
    return SQ_[n](t)
def im(n):
    if n not in IM:
        for p in(ICI1+'/rendus/%s.jpg'%n,G3_+'scenes/images/%s.jpg'%n):
            if os.path.exists(p): IM[n]=cv2.imread(p); break
        else: sys.exit('image %s manquante'%n)
        if IM[n].shape[:2]!=(H,W): IM[n]=cv2.resize(IM[n],(W,H),interpolation=cv2.INTER_CUBIC)
    return IM[n]
def tf(f,z=1.,cx=540,cy=960,dx=0.,dy=0.,rot=0.):
    if abs(z-1)<5e-4 and abs(dx)+abs(dy)<.3 and abs(rot)<1e-3: return f.copy()
    M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[:,2]+=(dx,dy); return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4 if z>1.02 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def cadre(n,x,y,z,k=0.):
    """gros plan : le point (x,y) de l'image arrive au centre utile (540, 1060), zoom z ; jamais de bord visible"""
    f=im(n) if isinstance(n,str) else n; w,h=W/z,H/z; x0=min(max(0,x-w/2),W-w); y0=min(max(0,y-h*(1060/H)),H-h); M=np.float32([[z,0,-x0*z],[0,z,-y0*z]]); return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
def sec(t,t0,a=26.,d=.30):
    u=t-t0
    if u<0 or u>d: return 0.,0.
    k=a*(1-u/d)**2; n=int(round(u*24)); return k*(1 if n%2 else -1),k*.8*(1 if (n//2)%2 else -1)
blanc=lambda f,a:cv2.addWeighted(f,1-a,np.full_like(f,255),a,0); ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
def flash(f,t,t0,a=.62,d=.22): return blanc(f,a*(1-(t-t0)/d)) if 0<=t-t0<d else f
def voile(h0,h1,k,coul=NUIT,bas=None):
    a=k*np.clip((h1-YY)/(h1-h0),0,1)**1.1
    if bas: a=np.maximum(a,bas[2]*np.clip((YY-bas[0])/(bas[1]-bas[0]),0,1)**1.1)
    Q=np.uint8(np.round(a*255))[...,None].repeat(3,2); return cv2.bitwise_not(Q),np.uint8(np.float32(rgb(coul))*a[...,None]+.5)
pv=lambda f,V:cv2.add(cv2.multiply(f,V[0],scale=1/255.),V[1])
VN=voile(300,760,.80); VZ=voile(560,800,.88,NUIT,(1230,1430,.90))
haut=lambda *L,y=392,e=1.10,m=1000:Calque([([(a,BL),(b,JA)],s_) for a,b,s_ in L],y,ecart=e,maxi=m)
def pop(c,f,u,z0=1.12,d=.13):
    if u<0: return
    k=min(1.,u/d); c.pose(f,min(1.,.35+k),1+(z0-1)*(1-ez(k)) if k<1 else 1.)
# --- la vraie appli : captures de cap/, même téléphone que d'habitude
YT=-330; HT=int(874*ECH)
def cap(n):
    i=cv2.imread(ICI1+'/cap/%s.png'%n); return cv2.resize(i,(LE,int(round(i.shape[0]*LE/i.shape[1]))),interpolation=cv2.INTER_AREA)[:HT]
def arrondi(h_,w_,r,S=3): i=Image.new('L',(w_*S,h_*S)); ImageDraw.Draw(i).rounded_rectangle([0,0,w_*S-1,h_*S-1],r*S,fill=255); return np.float32(i.resize((w_,h_),Image.LANCZOS))/255
class Tel:
    """téléphone ; yt : décalage vertical de l'écran (la partie utile au milieu)"""
    def __init__(s,fond,yt=YT):
        s.yt=yt; MT.Y0=yt; fl=np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(im(fond),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),6),(W,H))*.62); s.f,s.g=telephone(fl); s.C={}
    def frame(s,n,n2=None,k=0.):
        for q in(n,n2):
            if q and q not in s.C: s.C[q]=cap(q)
        f=s.f.copy(); I=s.C[n] if not n2 else cv2.addWeighted(s.C[n],1-k,s.C[n2],k,0); y0=max(0,s.yt); y1=min(H,s.yt+HT); R=f[y0:y1,X0:X0+LE]; g=s.g[y0:y1,X0:X0+LE]; R[:]=np.uint8(I[y0-s.yt:y1-s.yt]*g+R*(1-g)); return f
    def ligne(s,f,b,k,m=8):
        """entoure l'élément cité d'un halo vert ; b = [gauche, haut, largeur, hauteur] de la capture"""
        if k<=0: return
        x0,y0,x1,y1=[int(v*ECH) for v in(b[0]-m,b[1]-m,b[0]+b[2]+m,b[1]+b[3]+m)]; y0+=s.yt; y1+=s.yt; x0+=X0; x1+=X0; y0,y1=max(0,y0),min(H,y1); o=np.zeros((H,W),np.uint8); a=arrondi(y1-y0,x1-x0,26); o[y0:y1,x0:x1]=np.uint8(a*255); g=cv2.dilate(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); an=np.float32(cv2.subtract(g,o))/255*k; ha=np.float32(cv2.GaussianBlur(g,(0,0),16))/255*(1-np.float32(o)/255)*.55*k; q=np.maximum(an,ha)[...,None]; f[:]=np.uint8(f*(1-q)+np.float32((127,240,61))*q)
    def doigt(s,f,b,u):
        if not 0<=u<=1: return
        x,y=X0+(b[0]+b[2]/2)*ECH,s.yt+(b[1]+b[3]/2)*ECH; r=int(50-14*np.sin(np.pi*min(u*1.6,1))); a=.34*np.sin(np.pi*u)**.5; y0,x0=int(y)-70,int(x)-70; R=f[y0:y0+140,x0:x0+140]
        if R.shape[:2]!=(140,140): return
        q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),-1,cv2.LINE_AA); R[:]=cv2.addWeighted(q,a,R,1-a,0); q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),5,cv2.LINE_AA); R[:]=cv2.addWeighted(q,min(1,a*2.4),R,1-min(1,a*2.4),0)
    def habille(s,f): BD_.pose(f); EX_.pose(f); return f
def monte_ecran(f,u,d=.18):
    """le téléphone monte dans l'image"""
    if u>=d: return f
    v=ez(u/d); return cv2.warpAffine(f,np.float32([[1,0,0],[0,1,(1-v)*900]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
EX_=Calque([([('Exemple',BL)],46)],1560,ombre=.8); EXB_=Calque([([('Exemple',BL)],46)],1826,ombre=.8); BD_=bande([(-5,-5),(W+5,-5),(W+5,386),(-5,440)],[(-5,-5),(W+5,-5),(W+5,374),(-5,428)]); MENTION=Calque([([('appli gratuite',JA)],50)],216,cx=520,ombre=.75); LOGO3=image(G3_+'logo_word.png',540,1476,430); APP3=Calque([([('FOOTZONE.APP',JA)],112)],1626)
def fin_scene(n,t,TZ,TIT,V,apres=None,z=.08):
    """fin dans la scène (30/12) : le logo est déjà sur l'objet du décor (fins_fait.py), pas de petite ligne du haut ; il reste le titre, un voile léger derrière lui et le petit coup de zoom sur le boom"""
    u=t-TZ; f=pv(tf(an(n,u),1.+z*(1-min(1,u/.14))**2,540,900,*sec(t,TZ,16,.26)),V); f=blanc(f,.45*(1-u/.10)) if u<.10 else f; f=apres(f,u) if apres else f; pop(TIT,f,u+.02,1.35); return f
def couverture(f0,t,TZ,TIT,z=.08):
    u=t-TZ; f=pv(tf(f0,1.+z*(1-min(1,u/.14))**2,540,900,*sec(t,TZ,22,.28)),VZ); f=blanc(f,.6*(1-u/.10)) if u<.10 else f; pop(TIT,f,u+.02,1.35); pop(LOGO3,f,u-.10,1.18); pop(APP3,f,u-.45,1.22); return f
from scipy.io import wavfile; from scipy.signal import butter,sosfilt; from scipy.ndimage import uniform_filter1d,minimum_filter1d
SFX=ICI1+'/../sfx/'; A2D=ICI1+'/../anim2/'; SR=48000; db=lambda v:10**(v/20); TT=lambda d:np.arange(int(d*SR))/SR; pi=np.pi
def lireson(p,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); return x.reshape(-1,ch) if ch>1 else x
lisse=lambda q,d:uniform_filter1d(q,int(d*SR),mode='nearest'); un=lambda x:x/np.abs(x).max(); nm=lambda p:un(lireson(p)); rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x); rgs=np.random.default_rng(7)
def tampon(txt,y,coul=(214,38,54),s=170,ang=-7.,cx=540,maxi=900):
    """coup de tampon : texte encadré, un peu penché"""
    f=ImageFont.truetype(ANT,s); w=f.getlength(txt)
    if w>maxi: s=int(s*maxi/w); f=ImageFont.truetype(ANT,s); w=f.getlength(txt)
    m=34; L=Image.new('L',(int(w)+4*m,int(s*1.18)+2*m),0); d=ImageDraw.Draw(L); d.rounded_rectangle((8,8,L.width-9,L.height-9),26,outline=255,width=16); d.text((L.width/2,L.height/2),txt,font=f,fill=255,anchor='mm'); L=L.rotate(-ang if 0 else ang*-1,expand=True,resample=Image.BICUBIC); Q=Image.new('L',(W,H),0); Q.paste(L,(int(cx-L.width/2),int(y-L.height/2))); a=np.float32(Q)/255; r=np.random.default_rng(2); g=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),2.2); g/=g.std(); a*=np.clip(1.05-.22*np.clip(g-1.1,0,2),0,1); o=np.clip(cv2.GaussianBlur(np.float32(Q)/255,(0,0),12)*1.4,0,1)*.70; c=Calque.__new__(Calque); c.fini(np.full((H,W,3),np.float32(coul)[::-1],np.float32),a,o); return c
_HO={}
def horloge(f,h,cx=790,cy=800,r=190,k=1.):
    """grande horloge murale ; h : heure en décimal (22.1 = 22 h 06) ; k : apparition"""
    S=3; q=(round(h*60),r)
    if q not in _HO:
        n=int(2*r*1.16)*S; c=n/2; R=r*S; m=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(m); d.ellipse((c-R*1.08,c-R*1.08,c+R*1.08,c+R*1.08),fill=(24,18,52,255)); d.ellipse((c-R,c-R,c+R,c+R),fill=(255,249,234,255))
        for i in range(12):
            a=i*math.pi/6; a0,a1,w=(.80,.93,9) if i%3==0 else (.86,.93,5); d.line((c+R*a0*math.sin(a),c-R*a0*math.cos(a),c+R*a1*math.sin(a),c-R*a1*math.cos(a)),fill=(24,18,52,255),width=w*S//2)
        for a,l,w,co in((2*math.pi*(h%12)/12,.52,17,(24,18,52,255)),(2*math.pi*(h%1),.78,11,(222,44,66,255))): d.line((c-R*.10*math.sin(a),c+R*.10*math.cos(a),c+R*l*math.sin(a),c-R*l*math.cos(a)),fill=co,width=w*S)
        d.ellipse((c-R*.07,c-R*.07,c+R*.07,c+R*.07),fill=(24,18,52,255)); _HO[q]=np.float32(m.resize((n//S,n//S),Image.LANCZOS))
    m=_HO[q]; n=max(2,int(m.shape[0]*k)); m=cv2.resize(m,(n,n),interpolation=cv2.INTER_AREA) if n!=m.shape[0] else m; x0,y0=int(cx-n/2),int(cy-n/2); a0,b0=max(0,-y0),max(0,-x0); y1,x1=min(H,y0+n),min(W,x0+n); y0,x0=max(0,y0),max(0,x0); m=m[a0:a0+y1-y0,b0:b0+x1-x0]; a=m[...,3:]/255; f[y0:y1,x0:x1]=np.uint8(f[y0:y1,x0:x1]*(1-a)+m[...,2::-1]*a); return f
def lim(t,a,b): return min(1.,max(0.,(t-a)/(b-a)))
def tic(): t=TT(.06); return un(np.sin(2*pi*2100*t)*np.exp(-t*90)+.6*np.sin(2*pi*900*t)*np.exp(-t*70))
def grille(d=.9): t=TT(d); return bp(rgs.normal(0,1,len(t)),3800,4900)*(np.clip(np.sin(2*pi*30*t),0,1)**2)*.25
def ronfle(d=1.1): t=TT(d); return un(bp(rgs.normal(0,1,len(t)),90,900)*(.5+.5*np.sin(2*pi*26*t))*np.sin(pi*np.clip(t/d,0,1))**1.2)
def ouie(B): return B.ahhh*np.interp(np.arange(len(B.ahhh))/SR,[0,.60,.88],[1,1,0])
def feu(d=1.0): t=TT(d); return un(bp(rgs.normal(0,1,len(t)),60,900)*np.exp(-t*7)+.35*bp(rgs.normal(0,1,len(t)),2500,9000)*np.exp(-t*3.2)*(rgs.random(len(t))>.985)*6)
def sifflet(d=.55): t=TT(d); return un(np.sin(2*pi*(2900+70*np.sin(2*pi*38*t))*t)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)+.2*bp(rgs.normal(0,1,len(t)),2400,3600))
def marteau(): t=TT(.35); return un(np.sin(2*pi*np.cumsum(190+260*np.exp(-t*60))/SR)*np.exp(-t*22)+.7*bp(rgs.normal(0,1,len(t)),500,3500)*np.exp(-t*55))
# ------------------------------------------------------------------ son
wh=lambda d=.22,a=500,b=5200:un(bp(rgs.normal(0,1,int(d*SR)),a,b)*np.sin(pi*np.clip(TT(d)/d,0,1))**2)
def toc(k=1.): t=TT(.18); return un(bp(rgs.normal(0,1,len(t)),250,2400)*np.exp(-t*42)+.8*k*np.sin(2*pi*np.cumsum(70+140*np.exp(-t*40))/SR)*np.exp(-t*26))
def tinte(f0=2350,d=.5): t=TT(d); return un(sum(np.sin(2*pi*f0*r*t)*np.exp(-t*(9+5*i))/(i+1) for i,r in enumerate((1,2.76,5.4))))
def stylo(d=.30): t=TT(d); return un(bp(rgs.normal(0,1,len(t)),1500,6200)*np.abs(np.sin(2*pi*9*t))**.6*np.sin(pi*t/d)**.3)
def porte_bus(): t=TT(.75); return un(bp(rgs.normal(0,1,len(t)),1200,9000)*np.exp(-t*5.5)*np.minimum(1,t/.02)+.5*np.sin(2*pi*95*t)*np.exp(-t*30))
class Bande:
    """bruitages posés sur la bande : B.pose(son, temps, niveau en dB)"""
    def __init__(s,FIN): s.FIN=FIN; s.N=int(round(FIN*SR)); s.F=np.zeros((s.N,2)); s.boom=nm(SFX+'vineboom1.mp3'); s.boom=s.boom[max(0,int(np.argmax(np.abs(s.boom)>.1))-200):]; s.snipe=nm(A2D+'snipe.wav'); s.ahhh=nm(A2D+'ahhh-seul.mp3'); s.tap,s.poc,s.succes,s.notif,s.rires,s.buzz=[nm(SFX+q+'.mp3') for q in('ui-tap','ui-pop','ui-succes','ui-notif','rires-foule','buzzer')]
    def pose(s,x,t,g,B=None):
        B=s.F if B is None else B; i=max(0,int(t*SR)); j=min(len(B),i+len(x)); x=x[:max(0,j-i)]; B[i:j]+=db(g)*(x if x.ndim==2 else x[:,None])
    def court(s,x,d,f=.25): n=int(d*SR); x=x[:n].copy(); k=min(int(f*SR),n); x[-k:]*=np.linspace(1,0,k); return x
def mixe(sortie,V,B,forts,musique,FIN,niveau=-24.5,coupes=(),silence=None):
    """voix (blancs réglés, mots forts montés) + bruitages + musique : la voix passe toujours devant. musique : liste (fichier, début dans le fichier, t0, t1, dB en plus). coupes : (t0, t1, réduction 0 à 1). silence : (t0, t1), plus aucun son entre les deux (musique et bruitages compris)"""
    N=B.N; T_=np.arange(N)/SR; vo=np.zeros(N); port=lambda a,b,x,y:np.clip((T_-a)/x,0,1)*np.clip((b-T_)/y,0,1)
    if not SANS and os.path.exists(V.mp3):
        v=nm(V.mp3); M=[]; p=0; f=int(.008*SR)
        for c,d in V.E:
            q=int(c*SR); x=v[p:q].copy(); x[-f:]*=np.linspace(1,0,f); M.append(x)
            if d>0: M.append(np.zeros(int(round(d*SR))))
            p=q+(int(round(-d*SR)) if d<0 else 0); v[p:p+f]*=np.linspace(0,1,f)
        M.append(v[p:]); v=np.concatenate(M); n=min(N,len(v)); vo[:n]=v[:n]; G=np.ones(N)
        for w,g in forts:
            for m,a,b in V.M:
                if re.sub(r'[.,?]','',m.lower())==w: q=slice(int(max(0,V.sh(a)-.03)*SR),int((V.sh(b)+.05)*SR)); G[q]=np.maximum(G[q],db(g))
        vo*=lisse(G,.03); vo*=db(-17.5)/np.sqrt((vo[np.abs(lisse(np.abs(vo),.05))>.02]**2).mean())
    m_=np.zeros((N,2))
    for fic,d0,a,b,g in musique:
        mu=lireson(SFX+fic+'.mp3',2); ref=np.sqrt((mu[int(16*SR):int(22*SR)]**2).mean()); mu=mu/ref*db(niveau+g); x=np.zeros((N,2)); k=0; i=max(0,int(a*SR)); src=mu[int(d0*SR):]
        while len(src)<N-i: src=np.vstack([src,src])
        x[i:]=src[:N-i]; m_+=x*port(a,b,.03,.10)[:,None]
    for a,b,k in coupes: m_*=(1-k*port(a,b,.04,.06))[:,None]
    F=B.F.copy()
    if vo.any(): env=lisse(np.abs(vo),.12); m_*=lisse(1-.42*np.clip(env/.05,0,1),.08)[:,None]; F*=(1-.28*np.clip(lisse(np.abs(vo),.10)/.05,0,1))[:,None]
    if silence: q=1-port(silence[0],silence[1],.02,.004); m_*=q[:,None]; F*=q[:,None]
    x=vo[:,None]+F+m_; LIM=db(-1.5); g=np.minimum(1,LIM/np.maximum(np.abs(x).max(1),1e-9)); g=minimum_filter1d(g,int(.012*SR)); g=np.minimum(lisse(g,.010),1); x*=g[:,None]; x*=np.clip((FIN-T_)/.25,0,1)[:,None]; wavfile.write(sortie,SR,np.int16(np.clip(x,-1,1)*32767))
    if vo.any(): P=np.abs(lisse(np.abs(vo),.05))>.02; print('durée %.2f | voix %.1f dB | musique sous la voix %.1f | effets sous la voix %.1f'%(FIN,rms(vo[P]),rms(m_[P]),rms(F[P])))
    return vo,m_,F
def sort(image2,FIN,son):
    """fixes de contrôle ou vidéo complète"""
    if FX is not None:
        for t in FX: cv2.imwrite('%s_%05.2f.jpg'%(OUT_[:-4],t),image2(t),[1,92])
        sys.exit()
    N=int(round(FIN*24)); AU=OUT_[:-4]+'.wav'; son(AU)
    if SON:          # --son VIDEO : même prise, images déjà calculées, on ne refait que le son
        subprocess.run(['ffmpeg','-y','-v','error','-i',SON,'-i',AU,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(FIN),OUT_],check=True); print('ok son',OUT_); sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-i',AU,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','15','-preset','medium','-x264-params','aq-mode=3:aq-strength=0.9:deblock=-1,-1:psy-rd=1.0,0.15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(FIN),OUT_[:-4]+'_tmp.mp4'],stdin=subprocess.PIPE)
    R=np.random.default_rng(5); GR_=[R.integers(-1,2,(H,W,1),np.int16).repeat(3,2) for _ in range(5)]
    for i in range(N): p.stdin.write(np.clip(image2(i/24).astype(np.int16)+GR_[i%5],0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); os.rename(OUT_[:-4]+'_tmp.mp4',OUT_) if p.returncode==0 else sys.exit('ffmpeg'); print('ok',OUT_)
def finit(f,t,ST):
    """signature footzone.app et mention « appli gratuite » du début à la fin, puis les sous-titres"""
    SIG.pose(f); MENTION.pose(f)
    for a,b,c in ST:
        if a-e<=t<b-e: pop(c,f,t-a+(1. if a==0 else 0))
    return f
