"""« Il t'a humilié » : montage final 1080x1920, 24 images/s, calé sur la voix de Mehdi (hu_w.json).
python3 montage.py SORTIE.mp4 SCENE.mp4 CLIPS [voix.mp3] [--fixes 0,1.2,4.5]
SCENE = dribble-4s-hd.mp4 ; CLIPS = dossier avec plan2.mp4, plan4.mp4, mehdi.mp4 (sortie de 3d/humilie5.py clips)"""
import sys,os,json,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
ICI=os.path.dirname(os.path.abspath(__file__))+'/'; G3=[p for p in(ICI+'../3d/',ICI) if os.path.exists(p+'polices')][0]; ANT=G3+'polices/Anton-Regular.ttf'
AR=sys.argv[1:]; FIX=None
if '--fixes' in AR: q=AR.index('--fixes'); FIX=[float(x) for x in AR[q+1].split(',')]; del AR[q:q+2]
OUT,SCENE,CLIPS=AR[:3]; VOIX=AR[3] if len(AR)>3 else None; W,H,FPS=1080,1920,24
# ---- temps : blancs raccourcis (coupes.json, 1,06 s au total, uniquement dans les silences) + 0,6 s sans voix pour le cri de Rayan
sys.path.insert(0,ICI); from temps import sh,mot,T2,T3,T4,T5,FIN
BL,JA,NUIT,VERT=(255,255,255),(250,204,21),(10,6,38),(25,230,140); rgb=lambda c:c[::-1]
def lire(p):
    c=cv2.VideoCapture(p); L=[]
    while 1:
        ok,i=c.read()
        if not ok: return L
        L.append(i if i.shape[:2]==(H,W) else cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC))
class Calque:
    """texte Anton + ombre douce (pas de contour), prêt à poser"""
    def __init__(s,lignes,y,ecart=1.12,cx=540,maxi=900,ombre=.82):
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        for i,(mots,t) in enumerate(lignes):
            f=ImageFont.truetype(ANT,t); tot=sum(f.getlength(a) for a,_ in mots)
            if tot>maxi: t=int(t*maxi/tot); f=ImageFont.truetype(ANT,t); tot=sum(f.getlength(a) for a,_ in mots)
            if i: y+=int(t*ecart)
            x=cx-tot/2
            for a,c in mots: d.text((x,y),a,font=f,fill=c,anchor='ls'); x+=f.getlength(a)
        q=np.float32(im); a=q[...,3]/255; o=np.clip(np.maximum(cv2.GaussianBlur(a,(0,0),16)*1.25,np.roll(cv2.GaussianBlur(a,(0,0),5),6,0)*.95),0,1)*ombre; s.fini(q[...,2::-1],a,o)
    def fini(s,bgr,a,o):
        A=1-(1-o)*(1-a); C=np.float32(rgb(NUIT))*(o*(1-a))[...,None]+bgr*a[...,None]; yy,xx=np.where(A>.004); s.b=(yy.min(),yy.max()+1,xx.min(),xx.max()+1); y0,y1,x0,x1=s.b; s.A=A[y0:y1,x0:x1][...,None].astype(np.float32); s.C=C[y0:y1,x0:x1].astype(np.float32); s.v={}
    def pose(s,f,op=1.,z=1.):
        if z!=1.:
            k=round(z,3)
            if k not in s.v: s.v[k]=[cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR) for q in(s.A[...,0],s.C)]
            A,C=s.v[k]; A=A[...,None]; cy,cx=(s.b[0]+s.b[1])/2,(s.b[2]+s.b[3])/2; y0=int(cy-A.shape[0]/2); x0=int(cx-A.shape[1]/2)
        else: A,C=s.A,s.C; y0,x0=s.b[0],s.b[2]
        a0,b0=max(0,-y0),max(0,-x0); y1=min(H,y0+A.shape[0]); x1=min(W,x0+A.shape[1]); y0,x0=max(y0,0),max(x0,0); A=A[a0:a0+y1-y0,b0:b0+x1-x0]*op; C=C[a0:a0+y1-y0,b0:b0+x1-x0]*op; r=f[y0:y1,x0:x1]; r[:]=np.clip(r*(1-A)+C+.5,0,255).astype(np.uint8)
def image(p,cx,cy,w):
    l=np.float32(cv2.imread(p,-1)); hh=int(w*l.shape[0]/l.shape[1]); l=cv2.resize(l,(w,hh),interpolation=cv2.INTER_AREA); q=np.zeros((H,W,4),np.float32); x,y=int(cx-w/2),int(cy-hh/2); q[y:y+hh,x:x+w]=l; c=Calque.__new__(Calque); a=q[...,3]/255; c.fini(q[...,:3],a,np.clip(cv2.GaussianBlur(a,(0,0),9)*1.1,0,1)*.6); return c
def signature():                                                                                # identique à celle de la scène 3D
    S=3; f=ImageFont.truetype(ANT,58*S); t='footzone.app'; w_=int(f.getlength(t)); L=Image.new('L',(W,H)); im=Image.new('L',(w_+60*S,120*S)); ImageDraw.Draw(im).text((30*S,60*S),t,font=f,fill=255,anchor='lm'); im=im.resize((im.width//S,im.height//S),Image.LANCZOS); L.paste(im,(34,136)); a=np.float32(L)/255; o=np.clip(np.maximum(cv2.GaussianBlur(a,(0,0),7)*1.5,cv2.GaussianBlur(a,(0,0),2.5)*.9),0,1)*.75; c=Calque.__new__(Calque); c.fini(np.ones((H,W,3),np.float32)*255,a,o); return c
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); DOTS=(np.hypot((XX%14)-7,(YY%14)-7)<3.).astype(np.float32); DOTS=cv2.GaussianBlur(DOTS,(0,0),.7)
def bande(poly_l,poly_b):
    """bande de case BD (même dessin que le plan 2 de la scène 3D)"""
    m=lambda P:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(np.array(P)*8)],255,cv2.LINE_AA,3).astype(np.float32)/255
    l,b=m(poly_l),m(poly_b); a=np.maximum(l,b); col=np.float32(rgb(VERT))*(l*(1-b))[...,None]+(np.float32(rgb(NUIT))*(1-DOTS[...,None]*.55)+np.float32((102,26,42))*DOTS[...,None]*.55)*b[...,None]; c=Calque.__new__(Calque); c.fini(col/np.maximum(a,1e-3)[...,None],a,np.zeros_like(a)); return c
# ---- éléments
SIG=signature()
TITRE=Calque([([("IL T'A HUMILIÉ.",BL)],188),([('TU CONNAIS MÊME PAS',JA)],136),([('SON NOM.',JA)],150)],850)
BANDE2=bande([(-5,-5),(W+5,-5),(W+5,350),(-5,404)],[(-5,-5),(W+5,-5),(W+5,338),(-5,392)]); TITRE2=Calque([([('TU CONNAIS MÊME PAS SON NOM.',JA)],96)],332,ombre=.4)
X0,Y0,LE=125,404,830; ECH=LE/402.; BAS=1466
BANDE3=bande([(-5,BAS+10),(W+5,BAS-8),(W+5,H+5),(-5,H+5)],[(-5,BAS+22),(W+5,BAS+4),(W+5,H+5),(-5,H+5)]); EXEMPLE=Calque([([('Exemple',BL)],46)],1541,ombre=0)
sous=lambda a,b='':Calque([([(a,BL),(b,JA)],100)],358)
SOUS=[(T3+.05,sh(8.74),sous('TU CHOISIS ','TON CITY')),(sh(8.74),sh(9.78),sous('TU REGARDES ','LE CLASSEMENT')),(sh(9.78),sh(11.14),sous('LES MEILLEURS ','DU TERRAIN')),(sh(11.14),sh(12.45),sous('VOTÉS PAR ','LES GARS DU COIN')),(sh(12.45),sh(13.72),sous('PREMIER : ','MEHDI')),(sh(13.72),sh(15.75),sous('TON TRAUMATISME ','A UN PRÉNOM')),(sh(15.75),sh(17.12),sous('SEPTIÈME : ','RAYAN')),(sh(17.12),T4,sous('3 VOTES, ','QUE SES COUSINS')),
    (3.5,4.0,Calque([([('TU SAIS MÊME PAS',BL)],112)],1470)),(4.0,sh(5.2),Calque([([('COMMENT IL ',BL),("S'APPELLE",JA)],112)],420)),(sh(5.2),sh(6.14),Calque([([('AVEC ',BL),('FOOTZONE',JA)],118)],362)),(sh(6.14),T3,Calque([([('AVEC ',BL),('FOOTZONE',JA)],118),([("C'EST FINI L'ANONYMAT",BL)],92)],362,ecart=1.13)),
    (mot('il',2),T5,Calque([([('IL DEMANDE',BL)],118),([('LA REVANCHE',JA)],168)],1300,ecart=1.10))]
# ---- téléphone : vraies captures de l'appli
cap=lambda n:cv2.imread(ICI+'cap/%s.jpg'%n)
def telephone(fond):
    S=2; b=17; r=92; hh=int(874*ECH); C=Image.new('L',(W*S,H*S)); rr=lambda e,rad,v:ImageDraw.Draw(C).rounded_rectangle([(X0-e)*S,(Y0-e)*S,(X0+LE+e)*S,(Y0+hh+e)*S],rad*S,fill=v)
    def m(e,rad): global C_; C_=Image.new('L',(W*S,H*S)); ImageDraw.Draw(C_).rounded_rectangle([(X0-e)*S,(Y0-e)*S,(X0+LE+e)*S,(Y0+hh+e)*S],rad*S,fill=255); return np.float32(C_.resize((W,H),Image.LANCZOS))[...,None]/255
    f=np.float32(fond); o=cv2.warpAffine(cv2.GaussianBlur(m(b,r)[...,0],(0,0),40),np.float32([[1,0,0],[0,1,24]]),(W,H))[...,None]*.75; f=f*(1-o)+np.float32((15,3,5))*o; a=m(b,r); f=f*(1-a)+np.linspace(158,96,H)[:,None,None]*np.float32((1.08,1.02,1))*a; a=m(b-4,r-4); f=f*(1-a)+np.float32((12,7,7))*a
    for y,h_ in((620,70),(730,120),(880,120)): f[y:y+h_,X0-b-5:X0-b]=(98,92,92)
    f[760:960,X0+LE+b:X0+LE+b+5]=(98,92,92); return np.uint8(np.clip(f,0,255)),m(0,r-b)
class Appli:
    def __init__(s,fond):
        s.f,g=telephone(fond); s.g=g[Y0:H,X0:X0+LE]; s.a0,s.m9,s.t0=cap('a0'),cap('m9'),cap('t0'); s.m=[cap('m%d'%i) for i in range(4)]; s.s=[cap('s%02d'%i) for i in range(31)]; s.p=[cap('p%02d'%i) for i in range(21)]; s.b=[cap('b%d'%i) for i in range(9)]; s.h=[s.s[30]]+[cap('h%d'%i) for i in range(1,9)]; s.I=json.load(open(ICI+'cap/info.json'))['box']
    def doigt(s,f,p,u):
        if not 0<=u<=1: return
        x,y=X0+p[0]*ECH,Y0+p[1]*ECH; r=int(50-14*np.sin(np.pi*min(u*1.6,1))); a=.34*np.sin(np.pi*u)**.5; y0,x0=int(y)-70,int(x)-70; R=f[y0:y0+140,x0:x0+140]; q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),-1,cv2.LINE_AA); R[:]=cv2.addWeighted(q,a,R,1-a,0); q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),5,cv2.LINE_AA); R[:]=cv2.addWeighted(q,min(1,a*2.4),R,1-min(1,a*2.4),0)
    def frame(s,t):
        f=s.f.copy()
        ap=T3+.55; sel=T3+1.17; mo=mot("t'as"); pr=mot('prénom')+.02; de=pr+.36; co=mot('cousins')              # appui, choix du terrain, podium au milieu, boom, descente, snipe
        if t<ap: e=s.a0
        elif t<ap+4/24: e=s.m[int((t-ap)*24+1e-6)]
        elif t<sel: e=s.m9
        elif t<sel+.12: e=cv2.addWeighted(s.m9,1-(t-sel)/.12,s.t0,(t-sel)/.12,0)
        elif t<mo: e=s.t0
        elif t<mo+.70: e=s.p[int(round((t-mo)/.70*20))]
        elif t<pr: e=s.p[20]
        elif t<de: e=s.b[int(round(np.interp(t-pr,[0,.07,.17,.34],[2,8,7,0])))]
        elif t<de+.66: e=s.s[int(round((t-de)/.66*30))]
        else: e=s.h[0 if t<co else int(round(np.interp(t-co,[0,.05,.35,.7],[5,8,8,5])))]
        e=e[:H-Y0]; R=f[Y0:H,X0:X0+LE]; R[:]=(e*s.g+R*(1-s.g)).astype(np.uint8) if False else np.where(s.g>.995,e,(e*s.g+R*(1-s.g)).astype(np.uint8))
        s.doigt(f,s.I['btn'],(t-ap+.22)/.34); s.doigt(f,s.I['par'],(t-sel+.28)/.36); BANDE3.pose(f); EXEMPLE.pose(f); return f
# ---- affiche de fin : Mehdi et Rayan dans le city de nuit, coupés par une diagonale
LIM=540+(960-YY)*.17; KD=np.clip((XX-LIM)/2+.5,0,1)[...,None].astype(np.float32); TRAIT=np.clip(1-np.abs(XX-LIM)/7,0,1)[...,None]
BASG=(np.clip((YY-1080)/330,0,1)*.93)[...,None]; HAUT=(np.clip((470-YY)/330,0,1)*.62)[...,None]; VOILE=1-(1-BASG)*(1-HAUT)
MATCH=Calque([([('MATCH ',BL),('RETOUR',JA)],176)],412); ENV1=Calque([([('ENVOIE ÇA À CELUI',BL)],122)],1218); ENV2=Calque([([("QUI T'A MIS ",BL),('DANS LE VENT',JA)],122)],1340)
PIN=image(G3+'logo_pin.png',540,1428,64); LOGO=image(G3+'logo_word.png',540,1512,420)
def affiche(t,me,ra):
    u=t-T5; k=min(1,u/.17); d=int(560*(1-k)**3); f=np.empty((H,W,3),np.float32); z=1.09; al=lambda im,cx,x,y:cv2.warpAffine(im,np.float32([[z,0,x-cx*z],[0,z,y]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=al(me,540,268-d,28); b=al(ra,556,800+d,-22); f=a*(1-KD)+b*KD; f=f*(1-VOILE)+np.float32(rgb(NUIT))*VOILE; f=f*(1-TRAIT)+255*TRAIT
    if u<.25: f=f+(255-f)*max(0,.75*(1-u/.25))
    f=np.uint8(np.clip(f,0,255)); pop(MATCH,f,u-.12,1.30); pop(ENV1,f,t-mot('envoie'),1.12); pop(ENV2,f,t-mot('qui',1),1.12); pop(PIN,f,t-mot('footzone',1),1.25); pop(LOGO,f,t-mot('footzone',1)-.04,1.18); return f
def pop(c,f,u,z0=1.10):
    if u<0: return
    n=int(u*FPS); z=[z0,1+(z0-1)*.35,1-(z0-1)*.12][n] if n<3 else 1.; c.pose(f,[.55,.9,1.][n] if n<3 else 1.,z)
if __name__=='__main__':
    SC,P2,P4,ME=lire(SCENE),lire(CLIPS+'/plan2.mp4'),lire(CLIPS+'/plan4.mp4'),lire(CLIPS+'/mehdi.mp4'); print(len(SC),len(P2),len(P4),len(ME)); fond=cv2.imread(ICI+'fond.jpg'); AP=Appli(fond); PP=list(range(12))+list(range(10,0,-1))
    def zoom(im,z,cx,cy): return im.copy() if z<=1.0005 else cv2.warpAffine(im,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def image_(i):
        t=i/FPS
        if t<T2:
            f=SC[min(i,len(SC)-1)].copy()
            if t<1.0: pop(TITRE,f,t+1)
            elif t<1.5: BANDE2.pose(f); SIG.pose(f); TITRE2.pose(f)
        elif t<T3: k=int((t-T2)*12+1e-6); f=zoom(P2[min(k,len(P2)-1)],1+.045*(t-T2)/(T3-T2),540,1000); SIG.pose(f)
        elif t<T4: f=AP.frame(t); SIG.pose(f)
        elif t<T5: k=int((t-T4)*12+1e-6); f=zoom(P4[min(k,len(P4)-1)],1+.05*(t-T4)/(T5-T4),550,900); SIG.pose(f)
        else: k=int((t-T5)*12+1e-6); f=affiche(t,ME[min(k,len(ME)-1)],P4[len(P4)-12+PP[k%22]]); SIG.pose(f)
        for a,b,c in SOUS:
            if a<=t<b: pop(c,f,t-a,1.10)
        u=t-mot('cousins')                                                                        # flash blanc du « snipe »
        if 0<=u<.13: f=cv2.addWeighted(f,1-(.8-.8*u/.13),np.full_like(f,255),.8-.8*u/.13,0)
        return f
    if FIX is not None:
        for t in FIX: cv2.imwrite('%s_%05.2f.jpg'%(OUT[:-4],t),image_(int(round(t*FPS))),[1,92])
        sys.exit()
    N=int(round(FIN*FPS)); AU=OUT[:-4]+'.wav'; subprocess.run([sys.executable,ICI+'son.py',AU,SCENE]+([VOIX] if VOIX else []),check=True)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-i',AU,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(FIN),OUT],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(image_(i).tobytes())
    p.stdin.close(); p.wait(); print('ok',OUT)
