"""Montage du réveillon 3D : python3 monte.py SORTIE.mp4 DOSSIER_IMAGES CITY.mp4 [--fixes 0,1.2]"""
import sys,os,json,math,subprocess; ICI2=os.path.dirname(os.path.abspath(__file__)); ARGV=sys.argv[1:]; FX=None
if '--fixes' in ARGV: q=ARGV.index('--fixes'); FX=[float(x) for x in ARGV[q+1].split(',')]; del ARGV[q:q+2]
OUT_,HD,CITY=ARGV[:3]; sys.argv=['x',OUT_,'-','-']; sys.path.insert(0,ICI2+'/../humilie'); from montage import *; import montage as MT; ICI=ICI2+'/'
sys.path.insert(0,ICI2); from cadence import *
e=1e-6
IM={}
def im(n):
    if n not in IM: i=cv2.imread('%s/%s.jpg'%(HD,n)); IM[n]=i if i is None or i.shape[:2]==(H,W) else cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC)
    if IM[n] is None: k=int(n[1:]); p=[q for q in range(40) if os.path.exists('%s/%s%d.jpg'%(HD,n[0],q))]; IM[n]=im('%s%d'%(n[0],min(p,key=lambda q:abs(q-k)))) if p else np.zeros((H,W,3),np.uint8)+70
    return IM[n]
def tf(f,z=1.,cx=540,cy=960,dx=0.,dy=0.,rot=0.):
    if abs(z-1)<5e-4 and abs(dx)+abs(dy)<.3 and abs(rot)<1e-3: return f.copy()
    M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[:,2]+=(dx,dy); return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def sec(t,t0,a=26.,d=.30):
    u=t-t0
    if u<0 or u>d: return 0.,0.
    k=a*(1-u/d)**2; n=int(round(u*24)); return k*(1 if n%2 else -1),k*.8*(1 if (n//2)%2 else -1)
blanc=lambda f,a:cv2.addWeighted(f,1-a,np.full_like(f,255),a,0)
OMBH=np.float32(1-.62*np.clip((820-YY)/520,0,1)**.8)[...,None]; ombre_haut=lambda f,k=1.:np.uint8(f*(1-k*(1-OMBH)))
# vrai city filmé la nuit (Pexels 16009028)
n_=int(round((TA-TC)*24))+2; r=subprocess.run(['ffmpeg','-v','error','-ss','2','-i',CITY,'-t',str(n_/24+.3),'-vf','fps=24,crop=1215:2160:1250:0,scale=1080:1920:flags=lanczos,eq=contrast=1.12:saturation=1.25:brightness=.03','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; CP=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
# appli : même téléphone que « Il t'a humilié »
def cap_(n):
    i=cv2.imread(ICI2+'/cap/%s.png'%n) if n!='carte' else cv2.imread(ICI2+'/../3d/objets/captures/carte-lyon.png'); i=cv2.resize(i,(LE,int(i.shape[0]*LE/i.shape[1])),interpolation=cv2.INTER_AREA if i.shape[1]>LE else cv2.INTER_CUBIC); f=np.zeros((H-Y0,LE,3),np.uint8)+i[-3:-2,3:4]; f[:min(len(i),H-Y0)]=i[:H-Y0]; return f
CAPS={n:cap_(n) for n in('demarrage','carte','chauds','nouveau','cree')}; d_=cv2.imread(ICI2+'/cap/demarrage.png'); BT=json.load(open(ICI2+'/cap/info.json'))['box']
fl=np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(im('e3'),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))*.50); TELF,TELM=telephone(fl); TELG=TELM[Y0:H,X0:X0+LE]; DO=Appli.doigt
def appli(t):
    f=TELF.copy(); fx=lambda a,b,u:cv2.addWeighted(CAPS[a],1-min(1,max(0,u)),CAPS[b],min(1,max(0,u)),0)
    if t<A1: g=fx('demarrage','carte',(t-A1+.12)/.12)
    elif t<A3-e: g=fx('carte','chauds',(t-A2)/.12)
    elif t<A4-e: g=fx('chauds','nouveau',(t-A3)/.12)
    else: g=fx('nouveau','cree',(t-A4)/.10)
    R=f[Y0:H,X0:X0+LE]; R[:]=np.uint8(g*TELG+R*(1-TELG)); DO(None,f,(BT[0],BT[1]-2),(t-A4+.26)/.36); DO(None,f,(201,700) if False else (201,470),(t-A2+.24)/.32) if False else None; BANDE3.pose(f); EXEMPLE.pose(f); return f
MENTION=Calque([([('appli gratuite',JA)],50)],216,cx=520,ombre=.75); G3_=ICI2+'/../3d/'
ACC=Calque([([('RÉVEILLON.',BL)],128),([('TONTON QUI TE DEMANDE',BL)],112),([('POUR LA DIXIÈME FOIS',BL)],112),([("SI T'AS UNE COPINE",JA)],150)],332,ecart=1.10,maxi=960)
TIT=Calque([([('ALORS, ',BL),('LA COPINE ?',JA)],210)],420,maxi=1000); LOGO3=image(G3_+'logo_word.png',540,1530,400); APP3=Calque([([('FOOTZONE.APP',JA)],104)],1674); BOOM=Calque([([('MATCH DEMAIN',JA)],100)],300) if False else None
COUV=im('z0'); OMB=np.float32(1-.80*np.clip((YY-1330)/330,0,1)**1.2-.50*np.clip((520-YY)/420,0,1))[...,None]; COUV=np.uint8(COUV*OMB+np.float32(rgb(NUIT))*(1-OMB))
def couverture(t):
    u=t-T6; v=t-T7; z=1.03+.27*(1-min(1,u/.13))**2-.03*min(1,u/1.5) if v<0 else 1.+.03*v/1.95; dx,dy=[a+b for a,b in zip(sec(t,T6,22,.25),sec(t,T7,38,.35))]; f=tf(COUV,z,540,1000,dx,dy)
    if u<.10: f=blanc(f,.8*(1-u/.10))
    if 0<=v<.12: f=blanc(f,.55*(1-v/.12))
    pop(LOGO3,f,u-DAPP['footzone'],1.18); pop(APP3,f,u-DAPP['point'],1.22); pop(TIT,f,v+.02,1.45); return f
haut=lambda a,b='',t=118,y=352:Calque([([(a,BL),(b,JA)],t)],y); W_=[(sh(m['start']),sh(m['end'])) for m in MOTSR]
S2=[(0.,TB1,ACC)]
for n,(a,b,x,y,pl) in enumerate(SOUSTITRES):
    t0=W_[a][0]-.03; suiv=W_[SOUSTITRES[n+1][0]][0]-.03 if n+1<len(SOUSTITRES) else T6; t1=min(suiv,W_[b][1]+.40)
    if b<8: continue
    S2.append((max(t0,TB1) if a<9 else t0,t1,sous(x,y) if pl=='p' else haut(x,y))); print('%5.2f-%5.2f  %s%s'%(t0,t1,x,y))
def image2(i):
    t=i/24
    if t<TB1-e: k=int(t*12+e)%8; f=ombre_haut(tf(im('a%d'%k),1.+.035*t/TB1,540,1100))
    elif t<TC1-e: u=t-TB1; k=int(u*12+e)%8; f=tf(im('b%d'%k),1.18-.14*min(1,u/.10)+.05*u,560,1150)
    elif t<TD-e: u=t-TC1; k=min(7,int(u*7+e)); bo=mot('copine'); f=tf(im('c%d'%k),1.+.10*u/(TD-TC1)+(.07 if t>=bo else 0),540,980,*sec(t,bo,24,.3))
    elif t<TE-e:
        for q,(a,b) in enumerate(zip(CYC,CYC[1:]+[TE])):
            if a-e<=t<b-e: u=t-a; k=q*4+(0 if u<PAS[0] else 1 if u<PAS[1] else 2 if u<PAS[2] else 3); f=tf(im('d%d'%k),1.+.02*q+.02*u,620,1200,*sec(t,a+PAS[0],10+14*(q==2),.22))
    elif t<TC-e: u=(t-TE)/(TC-TE); k=[0,0,1,2,3,4,5,5][min(7,int(u*8))]; f=tf(im('e%d'%k),1.+.07*u,540,850)
    elif t<TA-e: n=int(round((t-TC)*24)); u=(t-TC)/(TA-TC); f=tf(CP[min(n,len(CP)-1)],1.12-.12*(1-(1-u)**3),540,960); f=blanc(f,.9*(1-(t-TC)/.16)) if t-TC<.16 else f
    elif t<TH-e: f=appli(t)
    elif t<TI-e: u=t-TH; k=int(u*8+e)%8; f=tf(im('h%d'%k),1.22-.20*min(1,u/.14)+.02*u,540,980,*sec(t,TH,18,.25))
    elif t<T6-e: k=0 if t<TK0 else min(10,int((t-TK0)/(TK1-TK0)*10+e)); u=(t-TI)/(T6-TI); f=tf(im('i%d'%k),1.+.05*u,560,1000,*(sec(t,TK1,14,.25)))
    else: f=couverture(t)
    SIG.pose(f)
    if TA-e<=t<TH-e or t>=TI-e: MENTION.pose(f)
    for a,b,c in S2:
        if a-e<=t<b-e: pop(c,f,t-a+(1. if a==0 else 0),1.12)
    return f
if FX is not None:
    for t in FX: cv2.imwrite('%s_%05.2f.jpg'%(OUT_[:-4],t),image2(int(round(t*24))),[1,92])
    sys.exit()
N=int(round(FIN_*24)); AU=OUT_[:-4]+'.wav'; subprocess.run([sys.executable,ICI2+'/son.py',AU],check=True)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-i',AU,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(FIN_),OUT_[:-4]+'_tmp.mp4'],stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(image2(i).tobytes())
p.stdin.close(); p.wait(); os.rename(OUT_[:-4]+'_tmp.mp4',OUT_) if p.returncode==0 else sys.exit('ffmpeg'); print('ok',OUT_)
