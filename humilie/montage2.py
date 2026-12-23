"""« Il t'a humilié » v2 (23/12, « faut choquer ») : la chute dès la 1re image, les gars du city, rembobinage, flashback, plan filmé, nouveaux designs. Même voix que la v1.
python3 montage2.py SORTIE.mp4 DOSSIER_HD FILM.mp4 voix.mp3 [--fixes 0,1.2]     DOSSIER_HD : chute/ foule/ drib/ hum/ (dessins stylés en jpg)"""
import sys,os,glob,math; A_=sys.argv[1:]; FX_=None
if '--fixes' in A_: q=A_.index('--fixes'); FX_=[float(x) for x in A_[q+1].split(',')]; del A_[q:q+2]
OUT_,HD,FILM,VOIX_=A_[:4]; sys.argv=['x',OUT_,'-','-']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from decoupe import *; from montage import *; from temps import MOTS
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
    HUM=Calque([([("IL T'A HUMILIÉ.",BL)],206)],430); DEV=Calque([([('DEVANT',BL)],150),([('TOUT LE MONDE.',JA)],172)],1290,ecart=1.08); MEH=Calque([([('MEHDI',JA)],330)],1470); VRAI=Calque([([('UNE VRAIE APPLI, ',BL),('GRATUITE',JA)],92)],1490); GRAT=Calque([([('FOOTZONE.APP',JA)],80)],1574)
    haut=lambda a,b='',t=112,y=345:Calque([([(a,BL),(b,JA)],t)],y); SAIS=haut('TU SAIS ','MÊME PAS'); COMM=haut('COMMENT IL ',"S'APPELLE",112,330); TRAU=haut('TON ','TRAUMATISME',128,372); FOOTZ=haut('AVEC ','FOOTZONE',138,372); ANON=haut("C'EST FINI ","L'ANONYMAT",112,362); VOTE=Calque([([('VOTÉS PAR ',BL)],116),([('LES GARS DU COIN',JA)],128)],1340,ecart=1.08)
    import montage as MT; PIN2=image(G3+'logo_pin.png',540,1378,56); LOGO2=image(G3+'logo_word.png',540,1446,390); E1=Calque([([('ENVOIE ÇA À CELUI',BL)],122)],1186); E2=Calque([([("QUI T'A MIS ",BL),('DANS LE VENT',JA)],122)],1306)
    MENTION=Calque([([('appli gratuite',JA)],50)],216,cx=520,ombre=.75)
    def fin(t):
        MT.ENV1,MT.ENV2,MT.PIN,MT.LOGO=E1,E2,PIN2,LOGO2; k=int((t-T5)*12+1e-6); f=affiche(t,pr(HM,k),pr(HR,14+(k%22 if k%22<12 else 22-k%22))); return f
    # image de fin = couverture de la vidéo (Kilyan, 23/12 17 h 39) : tout tient dans le carré visible de la grille du profil (y 240 à 1680)
    COUV=cv2.imread(HD+'/couv.jpg'); OMB=np.float32(1-.80*np.clip((YY-1330)/330,0,1)**1.2-.55*np.clip((520-YY)/420,0,1)); COUV=np.uint8(COUV*OMB.reshape(H,-1,1)+np.float32(rgb(NUIT))*(1-OMB.reshape(H,-1,1)))
    HUM2=Calque([([("IL T'A ",BL),('HUMILIÉ.',JA)],230)],424,maxi=1000); LOGO3=image(G3+'logo_word.png',540,1530,400); APP3=Calque([([('FOOTZONE.APP',JA)],104)],1674)
    def couverture(t):
        u=t-T6; v=t-T7; z=1.03+.27*(1-min(1,u/.13))**2-.03*min(1,u/1.5) if v<0 else 1.+.03*v/1.95; dx,dy=[a+b for a,b in zip(sec(t,T6,22,.25),sec(t,T7,38,.35))]; f=tf(COUV,z,540,1000,dx,dy)
        if u<.10: f=blanc(f,.8*(1-u/.10))
        if 0<=v<.12: f=blanc(f,.55*(1-v/.12))
        pop(LOGO3,f,u-DAPP['footzone'],1.18); pop(APP3,f,u-DAPP['point'],1.22); pop(HUM2,f,v+.02,1.45); return f
    def image2(i):
        t=i/FPS; e=1e-6
        if t<RW-e: k=3 if t<.17-e else 4 if t<IMP-e else 5+int((t-IMP)*11+e); f=chute(k,t,IMP); f=tf(f,1.+.05*t/IMP,540,1000) if t<IMP-e else f
        elif t<P3-e: n=int(round((t-RW)*24)); f=rembob([pr(CA,7),pr(CA,4),pr(CA,2),pr(DR,37),pr(DR,28)][min(n,4)],n)
        elif t<P4_-e: f=tf(pr(DR,18+min(11,int((t-P3)/(P4_-P3)*12+e))),1.+.05*(t-P3)/(P4_-P3),560,1150)
        elif t<B0-e:
            k=30+min(3,int((t-P4_)/(FLASH-P4_)*4+e)) if t<FLASH-e else 34 if t<FLASH+.08 else 35+min(6,int((t-FLASH-.083)/(B0-FLASH-.083)*7+e)); dx,dy=sec(t,FLASH,20,.25); f=tf(pr(DR,k),1.+(.03 if t>=FLASH else 0),540,960,dx,dy)
        elif t<D0-e: u=t-B0; k=int(u*9+e)%10; dx,dy=sec(t,B0,26,.4); f=tf(pr(FB,k),1.02+.09*u/(D0-B0),560,1000,dx,dy); f=blanc(f,.6*(1-u/.085)) if u<.085 else f
        elif t<C0-e: u=(t-D0)/(C0-D0); f=tf(pr(CA,8+min(4,int(u*5+e))),1.16+.07*u,540,1330)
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
        elif t<T6-e: f=fin(t)
        else: f=couverture(t)
        SIG.pose(f)
        if R0-e<=t<T3-e or t>=T5-e: MENTION.pose(f)
        for a,b,c in S2:
            if a-e<=t<b-e: pop(c,f,t-a+(1. if a==0 else 0),1.12)
        u=t-mot('cousins')
        if 0<=u<.13: f=blanc(f,.8-.8*u/.13)
        return f
    # sous-titres : mot pour mot ce que dit Mehdi (Kilyan, 23/12 17 h 14 : « ça dit pas la même chose »). (n° du 1er mot, n° du dernier, blanc, jaune, place)
    W_=[(sh(m['start']),sh(m['end'])) for m in MOTS]; J_=[(0,0,'','WESH','h'),(1,5,'Y A TOUJOURS ','UN GARS','h'),(6,10,'AU CITY ','QUI TE MET','h'),(11,12,'','LA MISÈRE','h'),(13,17,'ET TU SAIS ','MÊME PAS','h'),(18,20,'COMMENT IL ',"S'APPELLE",'h'),(21,21,'','WALLAH','h'),(22,23,'AVEC ','FOOTZONE','h'),(24,25,"C'EST ",'FINI','h'),(26,27,"L'ANONYMAT ",'FRÈRE','h'),
        (28,31,'TU CHOISIS ','TON CITY','p'),(32,35,'TU REGARDES ','LE CLASSEMENT','p'),(36,41,"ET T'AS LES MEILLEURS ",'DU TERRAIN','p'),(42,47,'VOTÉS PAR ','LES GARS DU COIN','v'),(48,48,'','PREMIER','p'),(49,49,'','MEHDI','m'),(50,52,'VOILÀ, TON ','TRAUMATISME','h'),(53,56,'IL A ','UN PRÉNOM','p'),(57,58,'RAYAN, ','SEPTIÈME','p'),(59,60,'','TROIS VOTES','p'),(61,63,'QUE ','SES COUSINS','p'),(64,64,'','MISKINE','h'),(65,69,'IL DEMANDE','LA REVANCHE DIRECT','r')]
    ACC=Calque([([('WESH, Y A TOUJOURS',BL)],128),([('UN GARS AU CITY QUI TE MET',BL)],100),([('LA MISÈRE',JA)],236)],345,ecart=1.10,maxi=960); S2=[(0.,W_[6][0]-.03,ACC)]          # accroche : toute la phrase de Mehdi dès la 1re image
    for n,(a,b,x,y,pl) in enumerate(J_):
        t0=W_[a][0]-.03; suiv=W_[J_[n+1][0]][0]-.03 if n+1<len(J_) else T5; t1=min(suiv,W_[b][1]+.45)
        if b==12: t1=B0+.21                                                                     # il se tait : le city explose sans texte dessus
        if n<2 or pl=='m': continue                                                                    # « MEHDI » en grand : déjà posé sur le plan
        c=dict(h=lambda:haut(x,y,118,352),p=lambda:sous(x,y),v=lambda:VOTE,r=lambda:Calque([([(x,BL)],118),([(y,JA)],150)],1300,ecart=1.10))[pl](); S2.append((t0,t1,c)); print('%5.2f-%5.2f  %s%s'%(t0,t1,x,y))
    if FX_ is not None:
        for t in FX_: cv2.imwrite('%s_%05.2f.jpg'%(OUT_[:-4],t),image2(int(round(t*FPS))),[1,92])
        sys.exit()
    N=int(round(FIN*FPS)); AU=OUT_[:-4]+'.wav'; subprocess.run([sys.executable,ICI+'son2.py',AU,ICI+'../3d/pretes/dribble-4s-hd.mp4',VOIX_],check=True)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-i',AU,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(FIN),OUT_[:-4]+'_tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(image2(i).tobytes())
    p.stdin.close(); p.wait(); os.rename(OUT_[:-4]+'_tmp.mp4',OUT_) if p.returncode==0 else sys.exit('ffmpeg'); print('ok',OUT_)
