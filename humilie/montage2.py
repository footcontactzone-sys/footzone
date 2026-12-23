"""« Il t'a humilié » v2 (23/12, « faut choquer ») : la chute dès la 1re image, les gars du city, rembobinage, flashback, plan filmé, nouveaux designs. Même voix que la v1.
python3 montage2.py SORTIE.mp4 DOSSIER_HD FILM.mp4 voix.mp3 [--fixes 0,1.2]     DOSSIER_HD : chute/ foule/ drib/ hum/ (dessins stylés en jpg)"""
import sys,os,glob,math; A_=sys.argv[1:]; FX_=None
if '--fixes' in A_: q=A_.index('--fixes'); FX_=[float(x) for x in A_[q+1].split(',')]; del A_[q:q+2]
OUT_,HD,FILM,VOIX_=A_[:4]; sys.argv=['x',OUT_,'-','-']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from decoupe import *; from montage import *
from decoupe import *
if __name__=='__main__':
    def lis(p,k):
        for e in('jpg','png'):
            f='%s/%s.%s'%(HD,p%k,e)
            if os.path.exists(f): i=cv2.imread(f); return i if i.shape[:2]==(H,W) else cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC)
    L_=lambda p,n:{k:i for k,i in((k,lis(p,k)) for k in range(n)) if i is not None}
    CA,CC,CD=L_('chute/a%03d',13),L_('chute/c%03d',12),L_('chute/d%03d',2); FB,FV=L_('foule/b%03d',10),L_('foule/v%03d',6); DR=L_('drib/s%03d',48); HR,HM=L_('hum/r%03d',26),L_('hum/m%03d',12); print({n:len(x) for n,x in dict(CA=CA,CC=CC,CD=CD,FB=FB,FV=FV,DR=DR,HR=HR,HM=HM).items()})
    pr=lambda X,k:X[min(X,key=lambda q:(abs(q-k),q))] if X else np.zeros((H,W,3),np.uint8)+60          # dessin le plus proche
    # vrai plan filmé : un gars regarde son téléphone (Pexels 7701959), deux cadrages
    n1=int(round((T3-R0)*FPS))+1; cp=[]
    for (x,y,w_,h_),a,n in(((1690,0,1215,2160),4.6,int(round((R1-R0)*FPS))),((1952,1022,640,1138),8.0,n1-int(round((R1-R0)*FPS)))):
        r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',FILM,'-t',str(n/24+.2),'-vf','crop=%d:%d:%d:%d,fps=24,scale=1080:1920:flags=lanczos,eq=contrast=1.10:saturation=1.12:brightness=.02'%(w_,h_,x,y),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; r=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)[:n]; cp+=list(r)
    # fond du téléphone : la scène continue derrière, floue et sombre
    fl=lambda i:np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(i,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H),interpolation=cv2.INTER_LINEAR)*.50)
    src=[FB[k] for k in sorted(FB)] or [cv2.imread(ICI+'fond.jpg')]; AP=Appli(fl(src[0])); FF=[telephone(fl(i))[0] for i in src]
    def tf(im,z=1.,cx=540,cy=960,dx=0.,dy=0.,rot=0.):
        if abs(z-1)<5e-4 and abs(dx)+abs(dy)<.3 and abs(rot)<1e-3: return im.copy()
        M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[:,2]+=(dx,dy); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    def sec(t,t0,a=26.,d=.30):                                                                  # secousse amortie après un choc
        u=t-t0
        if u<0 or u>d: return 0.,0.
        k=a*(1-u/d)**2; n=int(round(u*24)); return k*(1 if n%2 else -1),k*.8*(1 if (n//2)%2 else -1)
    blanc=lambda f,a:cv2.addWeighted(f,1-a,np.full_like(f,255),a,0)
    VG=(1-.62*np.clip((np.hypot((XX-540)/760,(YY-1000)/1200)-.45)/.75,0,1)**1.3)[...,None]
    def rembob(f,n):
        """bande qui revient en arrière : tranches décalées, couleurs séparées, barres de bruit"""
        r=np.random.default_rng(n+9); g=f.copy(); y=0
        while y<H: h_=int(r.integers(20,150)); d=int(r.normal(0,46)); g[y:y+h_]=np.roll(g[y:y+h_],d,1); y+=h_
        g[...,2]=np.roll(g[...,2],16,1); g[...,0]=np.roll(g[...,0],-16,1); g=np.uint8(g*(.86+.14*((YY%6)<3))[...,None])
        for _ in range(3): y=int(r.integers(0,H-60)); h_=int(r.integers(12,46)); s_=g[y:y+h_]; g[y:y+h_]=np.uint8(np.clip(s_*.35+r.integers(90,255,(s_.shape[0],W,1))*.65,0,255))
        return g
    def chute(k,t,t0,z0=1.,z1=1.20):
        im=pr(CA,k); u=t-t0; z=z0 if u<0 else z1-(z1-z0)*.35*min(1,u/.45); dx,dy=sec(t,t0,34); f=tf(im,z,540,1330,dx,dy)
        return blanc(f,.72*(1-u/.085)) if 0<=u<.085 else f
    HUM=Calque([([("IL T'A HUMILIÉ.",BL)],206)],430); DEV=Calque([([('DEVANT',BL)],150),([('TOUT LE MONDE.',JA)],172)],1290,ecart=1.08); MEH=Calque([([('MEHDI',JA)],330)],1470); VRAI=Calque([([('UNE VRAIE APPLI, ',BL),('GRATUITE',JA)],92)],1490); GRAT=Calque([([('APPLI GRATUITE',JA)],66)],1549)
    haut=lambda a,b='',t=112,y=345:Calque([([(a,BL),(b,JA)],t)],y); SAIS=haut('TU SAIS ','MÊME PAS'); COMM=haut('COMMENT IL ',"S'APPELLE",112,330); TRAU=haut('TON ','TRAUMATISME',128,372); FOOTZ=haut('AVEC ','FOOTZONE',138,372); ANON=haut("C'EST FINI ","L'ANONYMAT",112,362); VOTE=Calque([([('VOTÉS PAR ',BL)],116),([('LES GARS DU COIN',JA)],128)],1340,ecart=1.08)
    import montage as MT; PIN2=image(G3+'logo_pin.png',540,1378,56); LOGO2=image(G3+'logo_word.png',540,1446,390); E1=Calque([([('ENVOIE ÇA À CELUI',BL)],122)],1186); E2=Calque([([("QUI T'A MIS ",BL),('DANS LE VENT',JA)],122)],1306)
    def fin(t):
        MT.ENV1,MT.ENV2,MT.PIN,MT.LOGO=E1,E2,PIN2,LOGO2; k=int((t-T5)*12+1e-6); f=affiche(t,pr(HM,k),pr(HR,14+(k%22 if k%22<12 else 22-k%22))); pop(GRAT,f,t-mot('app'),1.15); return f
    def image2(i):
        t=i/FPS; e=1e-6
        if t<B0-e: k=3 if t<.21-e else 4 if t<IMP-e else 5+int((t-IMP)*10+e); f=chute(k,t,IMP); f=tf(f,1.+.05*t/IMP,540,1000) if t<IMP-e else f; HUM.pose(f)
        elif t<RW-e: u=t-B0; k=int(u*9+e)%10; dx,dy=sec(t,B0,18,.4); f=tf(pr(FB,k),1.02+.09*u/(RW-B0),560,1000,dx,dy); pop(DEV,f,u-.04,1.18)
        elif t<P3-e: n=int(round((t-RW)*24)); f=rembob([pr(FB,3),pr(FB,1),pr(CA,8),pr(CA,6),pr(CA,4),pr(CA,2),pr(DR,40),pr(DR,37),pr(DR,32),pr(DR,26)][min(n,9)],n)
        elif t<P4_-e: f=pr(DR,18+min(11,int((t-P3)/(P4_-P3)*12+e)))
        elif t<CH-e:
            k=30+min(3,int((t-P4_)/(FLASH-P4_)*4+e)) if t<FLASH-e else 34 if t<FLASH+.08 else 35+min(6,int((t-FLASH-.083)/(CH-FLASH-.083)*7+e)); dx,dy=sec(t,FLASH,20,.25); f=tf(pr(DR,k),1.+(.03 if t>=FLASH else 0),540,960,dx,dy)
        elif t<D0-e: k=1+int((t-CH)*VC+e); f=chute(k,t,IMP2)
        elif t<C0-e: u=(t-D0)/(C0-D0); q=1-(1-min(1,u*1.25))**3; f=tf(pr(CD,0),2.3-1.22*q,430,420,60*(1-q),300-140*q,-14*(1-q))
        elif t<R0-e: u=(t-C0)/(R0-C0); f=tf(pr(CC,int(u*11.99)),1.+.07*u,520,850)
        elif t<T3-e: n=int(round((t-R0)*24)); f=cp[min(n,len(cp)-1)].copy(); u=(t-R0)/(R1-R0) if t<R1-e else (t-R1)/(T3-R1); f=tf(f,1.+.05*u,540,1000)
        elif V0-e<=t<V1-e: u=t-V0; f=tf(pr(FV,[0,2,3,4,5][min(4,int(u*9+e))]),1.+.05*u/(V1-V0),560,900)
        elif M0-e<=t<M1-e: u=t-M0; f=tf(pr(HM,6+int(u*12+e)),1.32-.10*min(1,u/.12),540,760,*sec(t,M0,16,.2)); f=blanc(f,.6*(1-u/.1)) if u<.1 else f; pop(MEH,f,mot('mehdi')-M0<=u and u-(mot('mehdi')-M0) or -1,1.25)
        elif F0-e<=t<F1-e:                                                                      # flashback : la chute au ralenti, la foule en fantôme
            u=t-F0; k=1+int(u*7+e); n=int(u*24+e); f=chute(k,t,F0+4/7.,1.12,1.34); g=tf(pr(FB,n//3),1.5,560,960); f=cv2.addWeighted(f,.84,g,.16,0); L=(f@np.float32([.11,.59,.30]))[...,None]; x=np.float32(f)*.18+L*.82; x=x*np.float32([.72,.74,1.18])*(VG**1.2); r=np.random.default_rng(n); x+=r.normal(0,9,(H//2,W//2,1)).repeat(2,0).repeat(2,1); f=np.uint8(np.clip(x,0,255)); f=tf(f,1.03,540,960,5*math.sin(n*1.9),5*math.cos(n*2.3)); f=blanc(f,.85*(1-u/.13)) if u<.13 else f
        elif K0-e<=t<T4-e: u=t-K0; f=tf(pr(CC,10),1.30-.10*min(1,u/.1),520,800)
        elif t<T4-e:
            AP.f=FF[int(t*8)%len(FF)]; f=AP.frame(t); a=[sec(t,mot('prénom')+.02,16,.3),sec(t,mot('cousins'),14,.22)]; dx,dy=[sum(q[j] for q in a) for j in(0,1)]; f=tf(f,1.012 if dx or dy else 1.,540,960,dx,dy)
        elif t<T5-e: k=int((t-T4)*12+e); f=tf(pr(HR,k),1.+.05*(t-T4)/(T5-T4),550,900,*sec(t,T4+5/12.,14,.35))
        else: f=fin(t)
        SIG.pose(f)
        for a,b,c in S2:
            if a-e<=t<b-e: pop(c,f,t-a,1.12)
        u=t-mot('cousins')
        if 0<=u<.13: f=blanc(f,.8-.8*u/.13)
        return f
    S2=[(RW,P3+.42,Calque([([('REGARDE BIEN.',BL)],132)],372)),(sh(3.08),D0,SAIS),(C0,R0,COMM),(mot('footzone')-.02,R1,FOOTZ),(R1,T3,ANON),(R1+.12,T3,VRAI),(V0+.04,V1,VOTE),(F0+.40,F1,TRAU)]
    ph=lambda a,b:not(a>=V0-.02 and b<=V1+.02)
    S2+=[(T3+.05,sh(8.74),sous('TU CHOISIS ','TON CITY')),(sh(8.74),sh(9.78),sous('TU REGARDES ','LE CLASSEMENT')),(sh(9.78),V0,sous('LES MEILLEURS ','DU TERRAIN')),(V1,M0,sous('PREMIER : ','MEHDI')),(F1,mot('rayan')-.04,sous('IL A ','UN PRÉNOM')),(mot('rayan')-.04,mot('trois'),sous('SEPTIÈME : ','RAYAN')),(mot('trois'),K0,sous('3 VOTES, ','QUE SES COUSINS')),(mot('il',2),T5,Calque([([('IL DEMANDE',BL)],118),([('LA REVANCHE',JA)],168)],1300,ecart=1.10))]
    if FX_ is not None:
        for t in FX_: cv2.imwrite('%s_%05.2f.jpg'%(OUT_[:-4],t),image2(int(round(t*FPS))),[1,92])
        sys.exit()
    N=int(round(FIN*FPS)); AU=OUT_[:-4]+'.wav'; subprocess.run([sys.executable,ICI+'son2.py',AU,ICI+'../3d/pretes/dribble-4s-hd.mp4',VOIX_],check=True)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-i',AU,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(FIN),OUT_[:-4]+'_tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(image2(i).tobytes())
    p.stdin.close(); p.wait(); os.rename(OUT_[:-4]+'_tmp.mp4',OUT_) if p.returncode==0 else sys.exit('ffmpeg'); print('ok',OUT_)
