"""Les plans animés (28/12) : vrais dessins calculés par anim.py (24 par seconde quand ça bouge vite, 12 sinon), et l'image du milieu fabriquée en suivant le mouvement -> 24 images par seconde.
python3 anime.py range DOSSIER plan…      range les dessins (JPG de DOSSIER) dans anim/<plan>.mp4 (presque sans perte) + anim/<plan>.json (temps des dessins)
Seq('b_bus')(t) -> image 1080 x 1920 à la seconde t du plan (la dernière tient)"""
import sys,os,json,subprocess,glob,cv2,numpy as np; ICA=os.path.dirname(os.path.abspath(__file__))+'/anim/'
def ranger(D,plan,fps=24.):
    F=sorted(glob.glob('%s/%s_[0-9][0-9][0-9].jpg'%(D,plan))); I=[int(f[-7:-4]) for f in F]; h,w=cv2.imread(F[0]).shape[:2]; os.makedirs(ICA,exist_ok=True); tm=ICA+plan+'_tmp.mp4'
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(w,h),'-r','12','-i','-','-c:v','libx264','-crf','11','-preset','medium','-pix_fmt','yuv444p',tm],stdin=subprocess.PIPE)
    for f in F: q.stdin.write(cv2.imread(f).tobytes())
    q.stdin.close(); assert q.wait()==0; os.rename(tm,ICA+plan+'.mp4'); json.dump(dict(t=[round(i/fps,4) for i in I]),open(ICA+plan+'.json','w')); print(plan,len(F),'dessins',round(os.path.getsize(ICA+plan+'.mp4')/1e6,1),'Mo')
class Seq:
    def __init__(s,plan,entre=True,brut=False):
        D=ICA if brut or not os.path.exists(ICA[:-1]+'_f/'+plan+'.json') else ICA[:-1]+'_f/'; entre=entre and D==ICA          # anim_f : le même plan avec les gens derrière (foule.py), déjà à 24 images/s
        s.t=np.array(json.load(open(D+plan+'.json'))['t']); c=cv2.VideoCapture(D+plan+'.mp4'); s.I=[]
        while True:
            ok,f=c.read()
            if not ok: break
            s.I.append(cv2.imencode('.jpg',f,[1,97])[1])
        s.C={}; s.M={}; s.entre=entre; s.plan=plan; assert len(s.I)==len(s.t),(plan,len(s.I),len(s.t))
    def brut(s,i):
        if i not in s.C:
            if len(s.C)>6: s.C.clear()
            s.C[i]=cv2.imdecode(s.I[i],1)
        return s.C[i]
    def flux(s,i):
        if i not in s.M:
            if len(s.M)>2: s.M.clear()
            a,b=[cv2.cvtColor(s.brut(j),cv2.COLOR_BGR2GRAY) for j in(i,i+1)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); s.M[i]=(d.calc(a,b,None),d.calc(b,a,None))
        return s.M[i]
    def milieu(s,i,u):
        a,b=s.brut(i),s.brut(i+1); df=cv2.absdiff(a,b).max(2)
        if (df>12).mean()<2e-5: return a
        f,g=s.flux(i); h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); wa=lambda im,v,k:cv2.remap(im,X-v[...,0]*k,Y-v[...,1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        A_,B_=wa(a,f,u),wa(b,g,1-u); d=cv2.GaussianBlur(cv2.absdiff(A_,B_).max(2).astype(np.float32),(0,0),2.); e=np.clip((d-26)/30,0,1)[...,None]          # là où les deux ne sont pas d'accord : le dessin le plus proche
        m=A_.astype(np.float32)*(1-u)+B_.astype(np.float32)*u; n=(A_ if u<.5 else B_).astype(np.float32)
        s.figes=getattr(s,'figes',{}); s.figes[i,round(u,2)]=bool((d>40).mean()>.0025)
        if s.figes[i,round(u,2)]: return a          # geste trop rapide : on garde le vrai dessin
        return np.uint8(np.clip(m*(1-e)+n*e+.5,0,255))
    def fige(s,i,u): return getattr(s,'figes',{}).get((i,round(float(min(1.,u)),2)),False)
    def fluide(s,t):
        i=int(np.searchsorted(s.t,t+1e-4)-1); i=max(0,min(i,len(s.t)-1)); f=s.brut(i)
        if i<len(s.t)-1:
            u=(t-s.t[i])/(s.t[i+1]-s.t[i])
            if u>.04 and s.entre: f=s.milieu(i,float(min(1.,u)))
        return f
    def __call__(s,t,taille=(1080,1920)):
        f=s.fluide(t)
        if f.shape[1]>=taille[0]: return f.copy()          # déjà calculé en 1080 : rien à agrandir
        r=cv2.resize(f,taille,interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(r,(0,0),1.3); return cv2.addWeighted(r,1.45,b,-.45,0)          # un peu de netteté après l'agrandissement
if __name__=='__main__' and sys.argv[1]=='range': [ranger(sys.argv[2],p) for p in sys.argv[3:]]
