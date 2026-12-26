"""« Le STMG a réveillé le groupe » : python3 monte.py SORTIE.mp4 IMAGES [--fixes 0,1.2]     images fixes, petits zooms, gros textes (24 images/s, 1080 x 1920)"""
import sys,os,json,math,subprocess; ICI2=os.path.dirname(os.path.abspath(__file__)); ARGV=sys.argv[1:]; FX=None
if '--fixes' in ARGV: q=ARGV.index('--fixes'); FX=[float(x) for x in ARGV[q+1].split(',')]; del ARGV[q:q+2]
OUT_,HD=ARGV[:2]; sys.argv=['x',OUT_,'-','-']; sys.path.insert(0,ICI2+'/../humilie'); from montage import *; import montage as MT; ICI=ICI2+'/'
sys.path.insert(0,ICI2); from cadence import *
e=1e-6; IM={}; G3_=ICI2+'/../3d/'
def im(n):
    if n not in IM:
        IM[n]=cv2.imread('%s/%s.jpg'%(HD,n))
        if IM[n] is None or IM[n].shape[:2]!=(H,W): sys.exit('image %s manquante ou trop petite'%n)
    return IM[n]
def tf(f,z=1.,cx=540,cy=960,dx=0.,dy=0.,rot=0.):
    if abs(z-1)<5e-4 and abs(dx)+abs(dy)<.3 and abs(rot)<1e-3: return f.copy()
    M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[:,2]+=(dx,dy); return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT_101)
def sec(t,t0,a=26.,d=.30):
    u=t-t0
    if u<0 or u>d: return 0.,0.
    k=a*(1-u/d)**2; n=int(round(u*24)); return k*(1 if n%2 else -1),k*.8*(1 if (n//2)%2 else -1)
blanc=lambda f,a:cv2.addWeighted(f,1-a,np.full_like(f,255),a,0); ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
def voile(h0,h1,k,coul,bas=None):
    a=k*np.clip((h1-YY)/(h1-h0),0,1)**1.1
    if bas: a=np.maximum(a,bas[2]*np.clip((YY-bas[0])/(bas[1]-bas[0]),0,1)**1.1)
    Q=np.uint8(np.round(a*255))[...,None].repeat(3,2); return cv2.bitwise_not(Q),np.uint8(np.float32(rgb(coul))*a[...,None]+.5)
pv=lambda f,V:cv2.add(cv2.multiply(f,V[0],scale=1/255.),V[1])
VN=voile(300,760,.80,NUIT); VB=voile(560,800,.88,NUIT); VA=voile(330,640,.62,NUIT); VD=voile(430,640,.90,NUIT); VZ=voile(560,800,.88,NUIT,(1230,1430,.90))
haut=lambda L,y=360,e=1.10,m=980:Calque([([(a,BL),(b,JA)],s_) for a,b,s_ in L],y,ecart=e,maxi=m)
bas=lambda a,b='',y=1556,s_=78:Calque([([(a,BL),(b,JA)],s_)],y,maxi=980,ombre=.95)
# --- appli : vraies captures (cap/), même téléphone que d'habitude, la carte du match au milieu de l'écran
IF=json.load(open(ICI2+'/cap/info.json')); YT=-330; MT.Y0=YT; HT=int(874*ECH); GR={}
def cap_(n): i=GR[n]=cv2.imread(ICI2+'/cap/%s.png'%n); return cv2.resize(i,(LE,int(round(i.shape[0]*LE/i.shape[1]))),interpolation=cv2.INTER_AREA)[:HT]
CAPS={n:cap_(n) for n in ['nouveau','cree']+['j%d'%i for i in range(1,11)]}; TEL_=[]
def arrondi(h_,w_,r,S=3): i=Image.new('L',(w_*S,h_*S)); ImageDraw.Draw(i).rounded_rectangle([0,0,w_*S-1,h_*S-1],r*S,fill=255); return np.float32(i.resize((w_,h_),Image.LANCZOS))/255
def doigt(f,x,y,u):
    if not 0<=u<=1: return
    r=int(50-14*np.sin(np.pi*min(u*1.6,1))); a=.34*np.sin(np.pi*u)**.5; y0,x0=int(y)-70,int(x)-70; R=f[y0:y0+140,x0:x0+140]; q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),-1,cv2.LINE_AA); R[:]=cv2.addWeighted(q,a,R,1-a,0); q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),5,cv2.LINE_AA); R[:]=cv2.addWeighted(q,min(1,a*2.4),R,1-min(1,a*2.4),0)
def ligne(f,boite,k):
    """entoure l'élément cité d'un halo vert (rien n'est écrit sur l'écran)"""
    if k<=0: return
    x0,y0,x1,y1=[int(v*ECH) for v in boite]; y0+=YT; y1+=YT; x0+=X0; x1+=X0; o=np.zeros((H,W),np.uint8); m=arrondi(y1-y0,x1-x0,26); o[y0:y1,x0:x1]=np.uint8(m*255); g=cv2.dilate(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); an=np.float32(cv2.subtract(g,o))/255*k; ha=np.float32(cv2.GaussianBlur(g,(0,0),16))/255*(1-np.float32(o)/255)*.55*k; q=np.maximum(an,ha)[...,None]; f[:]=np.uint8(f*(1-q)+np.float32((127,240,61))*q)
def appli(t):
    if not TEL_: fl=np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(im('D0'),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),6),(W,H))*.62); TEL_.extend(telephone(fl))
    f=TEL_[0].copy(); n='nouveau' if t<TOK-e else 'cree' if t<TJ0-.12 else 'j%d'%min(10,2+int((t-TJ0+.12)/(TJ1-TJ0+.10)*9+e)); I=CAPS[n]; R=f[0:YT+HT,X0:X0+LE]; g=TEL_[1][0:YT+HT,X0:X0+LE]; s=I[-YT:-YT+len(R)]; R[:]=np.uint8(s*g+R*(1-g)); x,y,w_,h_=IF['card']
    if t<TOK-e: doigt(f,X0+IF['box'][0]*ECH,YT+IF['box'][1]*ECH,(t-TOK+.30)/.32)
    elif TJ0-.12<=t<TH-e: ligne(f,(x+302,y+11,x+w_-12,y+41),1.)
    elif TH-e<=t<TOKK-e: ligne(f,(x+3,y+11,x+190,y+41),ez((t-TH)/.10))
    elif t>=TOKK-e: ligne(f,(x,y,x+w_,y+h_),ez((t-TOKK)/.08))
    u=(t-TE)/.18
    if u<1: v=ez(u); f=np.uint8(cv2.warpAffine(f,np.float32([[1,0,0],[0,1,(1-v)*900]]),(W,H),borderMode=cv2.BORDER_REPLICATE)*1.) if u>=0 else f
    BD_.pose(f); EX_.pose(f); return f
EX_=Calque([([('Exemple',BL)],46)],1560,ombre=.8); BD_=bande([(-5,-5),(W+5,-5),(W+5,386),(-5,440)],[(-5,-5),(W+5,-5),(W+5,374),(-5,428)]); MENTION=Calque([([('appli gratuite',JA)],50)],216,cx=520,ombre=.75); LOGO3=image(G3_+'logo_word.png',540,1476,430); APP3=Calque([([('FOOTZONE.APP',JA)],112)],1626)
ET1=Calque([([('LE STMG',JA)],92)],1000,cx=250,ombre=.9)
TIT=haut([('LE STMG A ','RÉVEILLÉ',150),('LE GROUPE DU CITY','',150)],388,1.12,1000)
# (début, fin, calque) : les sous-titres disent exactement les mots de Mehdi ; sur la 1re image, seulement le gros titre ; ensuite les sous-titres au-dessus du téléphone, rien par-dessus
S2=[(0.,1.32,TIT),(1.32,TA1,haut([('IL EST MORT','',150),('','DEPUIS DEUX MOIS',150)],388,1.12,1000)),(TA1,TB,haut([("ET C'EST ",'LE STMG',150)],400)),(TB,TC,haut([("QUI L'A RÉVEILLÉ,",'',138),('','WALLAH.',190)],398,1.10)),
 (TC,TC2,haut([('LE GARS ','EN GÉNÉRAL',150)],390)),(TC2,TC3,haut([('IL A FAIT ','UN SONDAGE',140)],390)),(TC3,TC4,haut([('','UN TABLEAU',170)],400)),(TC4,TC1,haut([('TROIS ','GRAPHIQUES',160)],395)),(TC1,TD,haut([('','ZÉRO MATCH.',230)],478)),
 (TD,TD1,haut([('LE STMG, ','LUI,',170)],410)),(TD1,TA2,haut([('IL A COLORIÉ ','LE TERRAIN',140)],385)),(TA2,TE,haut([('ET APRÈS, IL A OUVERT','',104),('','FOOTZONE',190)],362,1.02)),
 (TE,TJ0-.12,haut([('','UN MATCH,',124)],366)),(TJ0-.12,TH,haut([('','DIX JOUEURS,',124)],366)),(TH,TOKK,haut([('','DIX-HUIT HEURES.',124)],366)),(TOKK,TF,haut([('','TERMINÉ.',124)],366)),
 (TF,TZ,haut([("ALORS, C'EST QUI",'',140),('','LE GÉNIE MAINTENANT, HEIN ?',150)],392,1.06))]
def couverture(t):
    u=t-TZ; f=pv(tf(im('F'),1.+.08*(1-min(1,u/.14))**2,540,900,*sec(t,TZ,22,.28)),VZ); f=blanc(f,.6*(1-u/.10)) if u<.10 else f; pop(TIT,f,u+.02,1.35); pop(LOGO3,f,u-.10,1.18); pop(APP3,f,u-.45,1.22); return f
def image2(i):
    t=i/24; pz=lambda n,a,b,z=.05,cx=540,cy=1000,V=VN,c0=1.:pv(tf(im(n),c0+z*(t-a)/(b-a),cx,cy),V)          # petit zoom lent
    if t<TA1-e: f=pz('A_0',0,TA1,.045,540,1100)
    elif t<TB-e: f=pv(tf(im('A_1'),1.045+.03*(t-TA1)/(TB-TA1),540,1100,*sec(t,TA1,10,.25)),VN)
    elif t<TC-e: f=pv(tf(im('B'),1.+.06*ez((t-TW)/.12)+.03*(t-TB)/(TC-TB),610,930,*sec(t,TW,16,.25)),VB)
    elif t<TC2-e: f=pz('C0',TC,TC2)
    elif t<TC3-e: f=pz('C2',TC2,TC3,.04)
    elif t<TC4-e: f=pz('C3',TC3,TC4,.04)
    elif t<TC1-e: f=pz('C4',TC4,TC1,.05,540,1180,VN,1.10)
    elif t<TD-e: f=pv(tf(im('C1'),1.+.05*ez((t-TC1)/.12)+.015*(t-TC1),540,1010,*sec(t,TC1+.02,24,.30)),VN); f=blanc(f,.6*(1-(t-TC1)/.10)) if t-TC1<.10 else f
    elif t<TD1-e: f=pz('D0',TD,TD1,.07,560,1080,VD)
    elif t<TA2-e: f=pz('D1',TD1,TA2,.05)
    elif t<TE-e: f=pz('A_2',TA2,TE,.06,540,1300)
    elif t<TF-e: f=appli(t); f=blanc(f,.62*(1-(t-TOKK)/.22)) if 0<=t-TOKK<.22 else f                                   # « Terminé » : flash blanc du snipe
    elif TCR-.04<=t<TZ-e: f=pv(tf(im('F'),1.42+.03*(t-TCR)/(TZ-TCR),1080,1120),VB) if t>TCR+.04 else pv(tf(im('F'),1.25,1080,1120),VB)          # « hein ? » : Kévin croque sa chips
    elif t<TZ-e: f=pv(tf(im('F'),1.+.035*ez((t-TG)/.14),540,900,*sec(t,TG+.02,18,.28)),VB)
    else: f=couverture(t)
    SIG.pose(f)
    MENTION.pose(f)
    for a,b,c in S2:
        if a-e<=t<b-e: pop(c,f,t-a+(1. if a==0 else 0),1.12)
    return f
if FX is not None:
    for t in FX: cv2.imwrite('%s_%05.2f.jpg'%(OUT_[:-4],t),image2(int(round(t*24))),[1,94])
    sys.exit()
N=int(round(FIN*24)); AU=OUT_[:-4]+'.wav'; subprocess.run([sys.executable,ICI2+'/son.py',AU],check=True)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-i',AU,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','slow','-x264-params','aq-mode=3:aq-strength=0.9:deblock=-1,-1:psy-rd=1.0,0.15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(FIN),OUT_[:-4]+'_tmp.mp4'],stdin=subprocess.PIPE)
GRAIN=np.random.default_rng(5); GR_=[GRAIN.integers(-1,2,(H,W,1),np.int16).repeat(3,2) for _ in range(5)]
for i in range(N): p.stdin.write(np.clip(image2(i).astype(np.int16)+GR_[i%5],0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); os.rename(OUT_[:-4]+'_tmp.mp4',OUT_) if p.returncode==0 else sys.exit('ffmpeg'); print('ok',OUT_)
