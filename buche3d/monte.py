"""Montage de la bûche 3D : python3 monte.py SORTIE.mp4 DOSSIER_IMAGES CITY.mp4 [--fixes 0,1.2]"""
import sys,os,json,math,subprocess; ICI2=os.path.dirname(os.path.abspath(__file__)); ARGV=sys.argv[1:]; FX=None
if '--fixes' in ARGV: q=ARGV.index('--fixes'); FX=[float(x) for x in ARGV[q+1].split(',')]; del ARGV[q:q+2]
OUT_,HD,CITY=ARGV[:3]; sys.argv=['x',OUT_,'-','-']; sys.path.insert(0,ICI2+'/../humilie'); from montage import *; import montage as MT; ICI=ICI2+'/'
sys.path.insert(0,ICI2); from cadence import *
e=1e-6; DEBUT,CADX=os.environ.get('DEBUT','11.35'),os.environ.get('CADX',"'2050-1250*min(t/0.9,1)'")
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
# vrai city filmé la nuit (Pexels 17393780, ils courent rejoindre le buteur)
n_=int(round((TR-TV)*24))+2; r=subprocess.run(['ffmpeg','-v','error','-ss',DEBUT,'-i',CITY,'-t',str(n_/24+.3),'-vf','fps=24,crop=1215:2160:CADX:0,scale=1080:1920:flags=lanczos,eq=contrast=1.08:saturation=1.15:brightness=.02'.replace('CADX',CADX),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; CP=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
# appli : même téléphone que « Il t'a humilié »
def cap_(n):
    i=cv2.imread(ICI2+'/cap/%s.png'%n) if n!='carte' else cv2.imread(ICI2+'/../reveillon3d/cap/carte-lyon.png'); i=cv2.resize(i,(LE,int(i.shape[0]*LE/i.shape[1])),interpolation=cv2.INTER_AREA if i.shape[1]>LE else cv2.INTER_CUBIC); f=np.zeros((H-Y0,LE,3),np.uint8)+i[-3:-2,3:4]; f[:min(len(i),H-Y0)]=i[:H-Y0]; return f
CAPS={n:cap_(n) for n in('carte','nouveau','repete','cree')}; BT=json.load(open(ICI2+'/cap/info.json'))['box']
fl=np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(im('A4'),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))*.50); TELF,TELM=telephone(fl); TELG=TELM[Y0:H,X0:X0+LE]; DO=Appli.doigt
def appli(t):
    f=TELF.copy(); fx=lambda a,b,u:cv2.addWeighted(CAPS[a],1-min(1,max(0,u)),CAPS[b],min(1,max(0,u)),0)
    if t<A3-e: g=CAPS['carte']
    elif t<A4-e: g=fx('carte','nouveau',(t-A3)/.12)
    elif t<A5-e: g=fx('nouveau','repete',(t-A4)/.10)
    else: g=fx('repete','cree',(t-A5)/.10)
    R=f[Y0:H,X0:X0+LE]; R[:]=np.uint8(g*TELG+R*(1-TELG)); DO(None,f,(BT[0],BT[1]-2),(t-A5+.26)/.36); DO(None,f,(201,446),(t-A4+.24)/.34); BANDE3.pose(f); EXEMPLE.pose(f); return f
MENTION=Calque([([('appli gratuite',JA)],50)],216,cx=520,ombre=.75); G3_=ICI2+'/../3d/'
ACC=Calque([([("WESH, T'AS MANGÉ",BL)],128),([('TROIS BÛCHES',JA)],150),([('ET LA DINDE ENTIÈRE',BL)],116)],366,ecart=1.10,maxi=960)
TIT=Calque([([('LE BUFFET,',BL)],168),([("C'EST TOI.",JA)],196)],412,ecart=1.08,maxi=960); LOGO3=image(G3_+'logo_word.png',540,1530,400); APP3=Calque([([('FOOTZONE.APP',JA)],104)],1674); BOOM=Calque([([('MATCH DEMAIN',JA)],100)],300) if False else None
COUV=im('Z0'); OMB=np.float32(1-.80*np.clip((YY-1240)/280,0,1)**1.2-.50*np.clip((520-YY)/420,0,1))[...,None]; COUV=np.uint8(COUV*OMB+np.float32(rgb(NUIT))*(1-OMB))
def couverture(t):
    u=t-T6; v=t-T7; z=1.03+.27*(1-min(1,u/.13))**2-.03*min(1,u/1.5) if v<0 else 1.+.03*v/1.95; dx,dy=[a+b for a,b in zip(sec(t,T6,22,.25),sec(t,T7,38,.35))]; f=tf(COUV,z,540,1000,dx,dy)
    if u<.10: f=blanc(f,.8*(1-u/.10))
    if 0<=v<.12: f=blanc(f,.55*(1-v/.12))
    pop(LOGO3,f,u-DAPP['footzone'],1.18); pop(APP3,f,u-DAPP['point'],1.22); pop(TIT,f,v+.02,1.45); return f
haut=lambda a,b='',t=118,y=352:Calque([([(a,BL),(b,JA)],t)],y); W_=[(sh(m['start']),sh(m['end'])) for m in MOTSR]
S2=[(0.,TF,ACC)]
for n,(a,b,x,y,pl) in enumerate(SOUSTITRES):
    t0=W_[a][0]-.03; suiv=W_[SOUSTITRES[n+1][0]][0]-.03 if n+1<len(SOUSTITRES) else T6; t1=min(suiv,W_[b][1]+.40)
    if b<9: continue
    S2.append((max(t0,TF) if a<10 else t0,t1,sous(x,y) if pl=='p' else haut(x,y))); print('%5.2f-%5.2f  %s%s'%(t0,t1,x,y))
def image2(i):
    t=i/24
    if t<TF-e:
        k=0 if t<MANGE[0]-e else 1 if t<MANGE[1]-e else 2 if t<MANGE[2]-e else 3 if t<MANGE[3]-e else 4; q=[sec(t,m,12 if n<3 else 26,.18 if n<3 else .3) for n,m in enumerate(MANGE)]; u=t/TF; f=ombre_haut(tf(im('A%d'%k),1.+.04*u,540,1300,sum(x[0] for x in q),sum(x[1] for x in q)))
    elif t<TB-e: u=t-TF; k=5+min(2,int(u*4+e)); f=tf(im('A%d'%k),1.95-.12*min(1,u/.10)+.10*u,520,920)
    elif t<TA-e:
        u=t-TB; k=[0,1,2,1][int(u*5+e)%4] if t<TG-e else 3 if t<TG+.09 else 4+int((t-TG)*7+e)%4; f=tf(im('B%d'%k),1.+.05*u/(TA-TB)+(.05 if t>=TG else 0),540,1000,*sec(t,TG+.08,26,.3))
    elif t<TV-e: f=appli(t)
    elif t<TR-e: n=int(round((t-TV)*24)); u=(t-TV)/(TR-TV); f=tf(CP[min(n,len(CP)-1)],1.10-.10*(1-(1-u)**3),540,960); f=blanc(f,.9*(1-(t-TV)/.16)) if t-TV<.16 else f
    elif t<TI-e:
        u=t-TR; k=min(27,int(u*12+e)); f=tf(im('C%d'%k),1.+(.03 if t>=mot('part') else 0),540,960,*sec(t,mot('part'),18,.25)); f=blanc(f,.7*(1-u/.10)) if u<.10 else f; a_=(t-TR)-28/12.
        if a_>=0: f=tf(im('C27'),1.+.06*min(1,a_/.34),540,960)
    elif t<T6-e: k=0 if t<TK0 else min(10,int((t-TK0)/(TK1-TK0)*10+e)); u=(t-TI)/(T6-TI); f=tf(im('I%d'%k),1.+.05*u,520,1000,*(sec(t,TK1,14,.25)))
    else: f=couverture(t)
    SIG.pose(f)
    if TA-e<=t<TV-e or t>=TI-e: MENTION.pose(f)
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
