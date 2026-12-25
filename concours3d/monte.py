"""Montage de l'annonce du concours en 3D : python3 monte.py SORTIE.mp4 IMAGES_STUDIO IMAGES_CITY [--fixes 0,1.2]"""
import sys,os,json,math,subprocess; ICI2=os.path.dirname(os.path.abspath(__file__)); ARGV=sys.argv[1:]; FX=None
if '--fixes' in ARGV: q=ARGV.index('--fixes'); FX=[float(x) for x in ARGV[q+1].split(',')]; del ARGV[q:q+2]
EXT=None
if '--extrait' in ARGV: q=ARGV.index('--extrait'); EXT=[[float(y) for y in x.split('-')] for x in ARGV[q+1].split(',')]; del ARGV[q:q+2]                    # brouillon : --extrait 0-4 ou 3.54-5,7.33-9.4 (petit format, avec le son)
OUT_,HD,HD2=ARGV[:3]; sys.argv=['x',OUT_,'-','-']; sys.path.insert(0,ICI2+'/../humilie'); from montage import *; import montage as MT; ICI=ICI2+'/'
sys.path.insert(0,ICI2); from cadence import *
e=1e-6; from collections import OrderedDict; IM=OrderedDict(); STRICT=EXT is None and FX is None
def im(n):
    """image calculée ; en version finale : jamais d'image manquante ni agrandie, sinon on arrête"""
    if n in IM: IM.move_to_end(n); return IM[n]
    D_=HD2 if n[0] in 'RABK' else HD; i=cv2.imread('%s/%s.jpg'%(D_,n))
    if STRICT and (i is None or i.shape[:2]!=(H,W)): sys.exit('image %s : %s'%(n,'manquante' if i is None else 'trop petite %s'%(i.shape,)))
    if i is None: k=int(n[1:]); p=[q for q in range(130) if os.path.exists('%s/%s%d.jpg'%(D_,n[0],q))]; i=im('%s%d'%(n[0],min(p,key=lambda q:abs(q-k)))) if p else np.zeros((H,W,3),np.uint8)+70
    IM[n]=i if i.shape[:2]==(H,W) else cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC)
    while len(IM)>6: IM.popitem(last=False)
    return IM[n]
def tf(f,z=1.,cx=540,cy=960,dx=0.,dy=0.,rot=0.):
    if abs(z-1)<5e-4 and abs(dx)+abs(dy)<.3 and abs(rot)<1e-3: return f.copy()
    M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[:,2]+=(dx,dy); return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT_101)
def sec(t,t0,a=26.,d=.30):
    u=t-t0
    if u<0 or u>d: return 0.,0.
    k=a*(1-u/d)**2; n=int(round(u*24)); return k*(1 if n%2 else -1),k*.8*(1 if (n//2)%2 else -1)
blanc=lambda f,a:cv2.addWeighted(f,1-a,np.full_like(f,255),a,0); ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
def voile(h0,h1,k,coul,bas=None):                                                                  # voile coloré du haut (et du bas) pour lire les textes
    a=k*np.clip((h1-YY)/(h1-h0),0,1)**1.1
    if bas: a=np.maximum(a,bas[2]*np.clip((YY-bas[0])/(bas[1]-bas[0]),0,1)**1.1)
    A=np.uint8(np.round(a*255))[...,None].repeat(3,2); C=np.uint8(np.float32(rgb(coul))*a[...,None]+.5); return cv2.bitwise_not(A),C
pv=lambda f,V:cv2.add(cv2.multiply(f,V[0],scale=1/255.),V[1])
ROUGE=(120,6,34); VS=voile(250,760,.86,ROUGE); VN=voile(120,620,.72,NUIT); VL=voile(240,500,.84,ROUGE); VJ=voile(250,760,.86,ROUGE,(1130,1420,.55)); VZ=voile(260,740,.90,ROUGE,(1150,1345,.90))
# confettis dessinés ici (pas de gros contours) : départ en gerbe, puis chute
RG=np.random.default_rng(3); CF=[(RG.uniform(-60,1140),RG.uniform(-260,900),RG.uniform(-150,150),RG.uniform(260,520),RG.uniform(0,6.28),RG.uniform(4,9),RG.uniform(10,19),RG.uniform(16,30),[(255,255,255),(250,204,21),(61,240,127),(70,170,255),(255,120,190)][i%5]) for i in range(90)]
def confetti(f,u,n=90,k=1.,vide=None):
    if u<0: return f
    for x,y,vx,vy,a,w_,l,h_,c in CF[:n]:
        b=1-math.exp(-u*5); X=540+(x-540)*b+vx*u*.35; Y=560+(y-560)*b+vy*u*.55; q=a+w_*u*.8; s=abs(math.cos(q*.9))*.85+.15
        if vide and math.hypot(X-vide[0],Y-vide[1])<vide[2]: continue
        ca,sa=math.cos(q*.35),math.sin(q*.35); P=np.array([(X+ca*i*l/2*k-sa*j*h_/2*s*k,Y+sa*i*l/2*k+ca*j*h_/2*s*k) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]); cv2.fillConvexPoly(f,np.int32(P*16),tuple(int(v*(.72+.28*s)) for v in c[::-1]),cv2.LINE_AA,4)
    return f
# appli : la vraie page du concours. Même téléphone que d'habitude, posé pour que les deux cartes soient entières au milieu
IF=json.load(open(ICI2+'/cap/info.json')); CY=IF['rec'][2]+IF['rec'][0]-IF['S1']; MT.Y0=YT=int(600-CY*ECH); HT=int(874*ECH)
GR={}
def cap_(n): i=GR[n]=cv2.imread(ICI2+'/cap/%s.png'%n); return cv2.resize(i,(LE,int(round(i.shape[0]*LE/i.shape[1]))),interpolation=cv2.INTER_AREA)[:HT]          # capture en 4x : le texte de l'appli reste net, même agrandi
def carte(c,S): y=IF[c][2]+IF[c][0]-S; return [int(12*ECH),int(y*ECH),int((402-12)*ECH),int((y+IF[c][1])*ECH)]
CAPS=dict(rec=(cap_('recruteur'),carte('rec',IF['S1'])),act=(cap_('actif'),carte('act',IF['S2']))); FD={}
def fond_tel(n):
    if n not in FD: fl=np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(im(n),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))*.55); FD[n]=telephone(fl)
    return FD[n]
def arrondi(h_,w_,r,S=3): i=Image.new('L',(w_*S,h_*S)); ImageDraw.Draw(i).rounded_rectangle([0,0,w_*S-1,h_*S-1],r*S,fill=255); return np.float32(i.resize((w_,h_),Image.LANCZOS))/255
def tel_seul(c):
    """le téléphone entier sur fond transparent, pour qu'il monte du bas avec son vrai haut arrondi"""
    if ('T',c) not in FD:
        h_=HT+80; h0,y0=MT.H,MT.Y0; MT.H,MT.Y0=h_,40; f,g=telephone(np.zeros((h_,W,3),np.uint8)); MT.H,MT.Y0=h0,y0; I=CAPS[c][0]; R=f[40:40+HT,X0:X0+LE]; g=g[40:40+HT,X0:X0+LE]; I=I if len(I)==HT else np.vstack([I,np.repeat(I[-1:],HT-len(I),0)]); R[:]=np.uint8(I*g+R*(1-g)); a=np.zeros((h_,W),np.float32); a[23:23+HT+34,X0-17:X0+LE+17]=arrondi(HT+34,LE+34,92); FD['T',c]=(f,a[...,None])
    return FD['T',c]
def appli(t,c,t0,ta,fond,bouton=None):
    """la page entière, puis la carte citée sort un peu du téléphone et s'éclaire"""
    TELF,TELM=fond_tel(fond); I,(x0,y0,x1,y1)=CAPS[c]; f=TELF.copy(); y_=max(0,YT); R=f[y_:YT+HT,X0:X0+LE]; g=TELM[y_:YT+HT,X0:X0+LE]; k=ez((t-ta)/.16); s=np.uint8(I[y_-YT:y_-YT+R.shape[0]]*(1-.52*k)); s=s if len(s)==len(R) else np.vstack([s,np.repeat(s[-1:],len(R)-len(s),0)]); R[:]=np.uint8(s*g+R*(1-g))
    if k>0:
        z=1.+(.15+.05*max(0,1-(t-ta)/.22))*k; G_=GR['recruteur' if c=='rec' else 'actif']; e_=G_.shape[1]/LE; C=G_[int(y0*e_):int(y1*e_),int(x0*e_):int(x1*e_)]; w_,h_=int((x1-x0)*z),int((y1-y0)*z); C=cv2.resize(C,(w_,h_),interpolation=cv2.INTER_AREA); cx,cy=X0+(x0+x1)/2,YT+(y0+y1)/2; a,b=int(cx-w_/2),int(cy-h_/2); m=arrondi(h_,w_,int(16*ECH*z)); mm=arrondi(h_+14,w_+14,int(16*ECH*z)+7)
        O=np.zeros((H,W),np.float32); O[b-7:b+h_+7,a-7:a+w_+7]=mm; o=cv2.warpAffine(cv2.resize(cv2.GaussianBlur(cv2.resize(O,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),8),(W,H)),np.float32([[1,0,0],[0,1,16]]),(W,H))*.8*k; f=np.uint8(f*(1-o[...,None])); Q=f[b-7:b+h_+7,a-7:a+w_+7]; Q[:]=np.uint8(np.float32((127,240,61))*(mm*k)[...,None]+Q*(1-(mm*k)[...,None])); Q=f[b:b+h_,a:a+w_]; Q[:]=np.uint8(C*m[...,None]*1.+Q*(1-m[...,None]))
        if bouton: u=(t-bouton[2])/.34; MT.X0,MT.Y0,ex=X0,YT,None; doigt(f,cx+(bouton[0]-.5)*w_,b+bouton[1]*h_,u)
    u=(t-t0)/.20
    if u<1:
        n=int((1-ez(u))*1900)+YT-40; T,a=tel_seul(c); v=ez(u); q=np.uint8(im(fond)*(1-v)*(1-.3*v)+cv2.resize(cv2.GaussianBlur(cv2.resize(im(fond),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))*.55*v); s0,d0=max(0,-n),max(0,n); L=min(len(T)-s0,H-d0)
        if L>0: q[d0:d0+L]=np.uint8(T[s0:s0+L]*a[s0:s0+L]+q[d0:d0+L]*(1-a[s0:s0+L]))
        f=q
    BANDE2.pose(f); return f
def doigt(f,x,y,u):
    if not 0<=u<=1: return
    r=int(50-14*np.sin(np.pi*min(u*1.6,1))); a=.34*np.sin(np.pi*u)**.5; y0,x0=int(y)-70,int(x)-70; R=f[y0:y0+140,x0:x0+140]; q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),-1,cv2.LINE_AA); R[:]=cv2.addWeighted(q,a,R,1-a,0); q=R.copy(); cv2.circle(q,(70,70),r,(255,255,255),5,cv2.LINE_AA); R[:]=cv2.addWeighted(q,min(1,a*2.4),R,1-min(1,a*2.4),0)
MENTION=Calque([([('appli gratuite',JA)],50)],216,cx=520,ombre=.75); EX_=Calque([([('Exemple',BL)],44)],1690,cx=790,ombre=.7); G3_=ICI2+'/../3d/'
ACC=Calque([([('WESH, ET SI TON PROCHAIN MAILLOT',BL)],100),([('IL TE COÛTAIT',BL)],98),([('ZÉRO EURO',JA)],158)],332,ecart=1.17,maxi=980)
PAL=Calque([([('1 MAILLOT DÈS ',BL),('10 PARTICIPANTS',JA)],92),([('2 MAILLOTS DÈS ',BL),('20',JA)],92)],1360,ecart=1.22,maxi=940)
TIT=Calque([([("JUSQU'À",BL)],96),([('2 MAILLOTS',JA)],196),([('À GAGNER',BL)],96)],338,ecart=1.05,maxi=980)
DAT=Calque([([('DU 26 DÉCEMBRE ',BL),('AU 4 JANVIER',JA)],84),([('1 maillot dès 10 participants, 2 dès 20',BL)],46)],1316,ecart=1.35,maxi=960); LOGO3=image(G3_+'logo_word.png',540,1466,380); APP3=Calque([([('FOOTZONE.APP',JA)],100)],1602)
LEG=Calque([([("Concours gratuit, sans achat, règlement dans l'appli.",BL)],30),([('Ni organisé ni parrainé par Instagram, Facebook ou TikTok.',BL)],30)],1662,ecart=1.35)
def couverture(t):
    u=t-T6; v=t-T7; z=1.03+.22*(1-min(1,u/.13))**2-.03*min(1,u/1.2) if v<0 else 1.+.025*v/2.6; dx,dy=[a+b for a,b in zip(sec(t,T6,18,.25),sec(t,T7,34,.35))]; f=pv(tf(im('Z0'),z,540,900,dx,dy+52),VZ); confetti(f,u,90 if v>0 else 50,vide=(540,840,190))
    if u<.10: f=blanc(f,.7*(1-u/.10))
    if 0<=v<.12: f=blanc(f,.5*(1-v/.12))
    pop(LOGO3,f,u-DAPP['footzone'],1.18); pop(APP3,f,u-DAPP['point'],1.22); pop(TIT,f,v+.02,1.40); pop(DAT,f,v-.12,1.15); pop(LEG,f,v-.22,1.); return f
haut=lambda a,b='',t=118,y=352:Calque([([(a,BL),(b,JA)],t)],y); W_=[(sh(m['start']),sh(m['end'])) for m in MOTSR]; S2=[(0.,T0_,ACC)]
for n,(a,b,x,y,pl) in enumerate(SOUSTITRES):
    t0=W_[a][0]-.03; suiv=W_[SOUSTITRES[n+1][0]][0]-.03 if n+1<len(SOUSTITRES) else T6; t1=min(suiv,W_[b][1]+.40)
    if not x+y: continue
    if a==9: t0=T0_; S2.append((t0,t1,Calque([([('ZÉRO EURO,',JA)],196),([('FRÈRE ?',BL)],140)],440,ecart=1.02,maxi=960))); continue
    S2.append((t0,t1,Calque([([(x,BL),(y,JA)],100)],334) if pl=='p' else haut(x,y))); print('%5.2f-%5.2f  %s%s'%(t0,t1,x,y))
dess=lambda i,t0:i-int(round(t0*24))                                            # un vrai dessin par image (24 par seconde), jamais de boucle
def image2(i):
    t=i/24
    if t<TL-e:
        u=t-T0_; f=tf(im('P%d'%i),1.+.035*t/TL,560,1150,*[a+b for a,b in zip(sec(t,T0_,12,.22) if u>=-e else (0,0),(0,26))])
        f=pv(f,VS); f=confetti(f,t-T0_,vide=(275,880,165)); f=blanc(f,.35*(1-u/.10)) if -e<=u<.10 else f
    elif t<TJ-e: u=t-TL; f=confetti(pv(tf(im('L%d'%dess(i,TL)),1.+.02*u,540,1000),VS),u+.15,vide=(540,770,150))
    elif t<TR-e: u=t-TJ; f=pv(tf(im('J%d'%min(34,dess(i,TJ))),1.+.03*u/2.35,540,880,*sec(t,TJ,12,.2)),VJ); f=confetti(f,u+.4,36); pop(PAL,f,t-(TJ+1.15),1.18)
    elif t<TP1-e: f=pv(tf(im('R%d'%dess(i,TR)),1.+.03*(t-TR)/(TP1-TR),540,1050),VN)
    elif t<TA-e: f=appli(t,'rec',TP1,mot('avec')-.05,'R48',(.5,.655,mot('lien')-.14))
    elif t<TP2-e: k=dess(i,TA); f=pv(im('%s%d'%('AB'[k%2],k//2)).copy(),VN)                 # A : ses dessins d'avant ; B : les dessins entre deux
    elif t<TD-e: f=appli(t,'act',TP2,mot('points')-.03,'A18')
    elif t<TK-e: u=t-TD; f=pv(tf(im('D%d'%min(22,dess(i,TD))),1.,540,960,*[a+b for a,b in zip(sec(t,TD+.16,10,.18),sec(t,TD+.52,16,.22))]),VS)
    elif t<TT_-e: f=pv(tf(im('K%d'%dess(i,TK)),1.,540,760,*sec(t,TK2,9,.2)),VN)                             # un seul geste continu : plus de flash ni de coupe sur « prouver »
    elif t<T6-e: k=0 if t<TK0 else min(10,int((t-TK0)/(TK1-TK0)*10+e)); u=(t-TT_)/(T6-TT_); f=pv(tf(im('T%d'%k),1.+.04*u,540,1000,*sec(t,TK1,12,.25)),VS); EX_.pose(f)
    else: f=couverture(t)
    SIG.pose(f)
    if TT_-e<=t<T6-e: MENTION.pose(f)
    for a,b,c in S2:
        if a-e<=t<b-e: pop(c,f,t-a+(1. if a==0 else 0),1.12)
    return f
if FX is not None:
    for t in FX: cv2.imwrite('%s_%05.2f.jpg'%(OUT_[:-4],t),image2(int(round(t*24))),[1,92])
    sys.exit()
if EXT:
    AU=OUT_[:-4]+'.wav'; subprocess.run([sys.executable,ICI2+'/son.py',AU],check=True); I_=[i for a,b in EXT for i in range(int(round(a*24)),int(round(b*24)))]
    fa=''.join('[1:a]atrim=%f:%f,asetpts=PTS-STARTPTS[a%d];'%(round(a*24)/24,round(b*24)/24,n) for n,(a,b) in enumerate(EXT))+''.join('[a%d]'%n for n in range(len(EXT)))+'concat=n=%d:v=0:a=1[a]'%len(EXT)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','540x960','-r','24','-i','-','-i',AU,'-filter_complex',fa,'-map','0:v','-map','[a]','-vf','format=yuv420p','-c:v','libx264','-crf','19','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT_],stdin=subprocess.PIPE)
    for i in I_: p.stdin.write(cv2.resize(image2(i),(540,960),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait(); sys.exit(p.returncode)
N=int(round(FIN_*24)); AU=OUT_[:-4]+'.wav'; subprocess.run([sys.executable,ICI2+'/son.py',AU],check=True)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-i',AU,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','slow','-x264-params','aq-mode=3:aq-strength=0.9:deblock=-1,-1:psy-rd=1.0,0.15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(FIN_),OUT_[:-4]+'_tmp.mp4'],stdin=subprocess.PIPE)
GRAIN=np.random.default_rng(5); GR_=[GRAIN.integers(-1,2,(H,W,1),np.int16).repeat(3,2) for _ in range(5)]                       # grain invisible (1 sur 255) : pas de marches ni de carrés dans les fonds unis
for i in range(N): p.stdin.write(np.clip(image2(i).astype(np.int16)+GR_[i%5],0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); os.rename(OUT_[:-4]+'_tmp.mp4',OUT_) if p.returncode==0 else sys.exit('ffmpeg'); print('ok',OUT_)
