"""« Il t'a humilié » : plans 3D 2 (Rayan dégoûté), 4 (Rayan demande la revanche) et Mehdi pour l'affiche de fin. 12 dessins par seconde, caméra fixe, un seul décor calculé par plan.
python3 humilie5.py DOSSIER LARGEUR [dessins] [--minutes 8]   ex. dessins : d0,d12,r5,m0   (rien = tout). Reprend là où il s'est arrêté.
python3 humilie5.py DOSSIER style [--jpg]                      style en 1080x1920
python3 humilie5.py DOSSIER clips SORTIE                       assemble SORTIE/plan2.mp4, plan4.mp4, mehdi.mp4 + planche de contrôle"""
import sys,os,time as _t; T0=_t.time(); MAXI=1e9; ARG=sys.argv[1:]
if '--minutes' in ARG: q=ARG.index('--minutes'); MAXI=60*float(ARG[q+1]); del ARG[q:q+2]
JPG='--jpg' in ARG; ARG=[a for a in ARG if a!='--jpg']; DOS=ARG[0]; MODE=ARG[1]; os.makedirs(DOS,exist_ok=True)
NB=dict(d=42,r=26,m=12); TOUT=[(p,k) for p in 'drm' for k in range(NB[p])]; FIC=lambda p,k,e:'%s/%s%03d.%s'%(DOS,p,k,e)
fait=lambda p,k:any(os.path.exists(FIC(p,k,e)) for e in('png','jpg'))
if MODE=='clips':
    import subprocess,cv2,numpy as np
    S=ARG[2]; os.makedirs(S,exist_ok=True); M=[FIC(p,k,'') for p,k in TOUT if not fait(p,k)]
    if M: sys.exit('il manque %s'%M)
    E='jpg' if os.path.exists(FIC('d',0,'jpg')) else 'png'; V='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
    for p,n in(('d','plan2'),('r','plan4'),('m','mehdi')): subprocess.run(['ffmpeg','-y','-v','error','-framerate','12','-i','%s/%s%%03d.%s'%(DOS,p,E),'-vf',V,'-c:v','libx264','-crf','12','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart','%s/%s.mp4'%(S,n)],check=True)
    T=[cv2.resize(cv2.imread(FIC(p,k,E)),(216,384),interpolation=cv2.INTER_AREA) for p,k in TOUT if k%2==0]; T+=[np.zeros_like(T[0])]*(-len(T)%10); cv2.imwrite(DOS+'/controle.jpg',np.vstack([np.hstack(T[i:i+10]) for i in range(0,len(T),10)])); print('ok',S,DOS+'/controle.jpg'); sys.exit()
if MODE=='style':
    sys.argv=['x',DOS]; from style5 import *
    for p,k in TOUT:
        if fait(p,k) or not os.path.exists(FIC(p,k,'pkl')): continue
        t=_t.time(); R,c=pickle.load(open(FIC(p,k,'pkl'),'rb')); im=(cl(compose('',k+dict(d=60,r=120,m=160)[p],(R,c)))[...,::-1]*255+.5).astype(np.uint8); o=FIC(p,k,'jpg' if JPG else 'png'); tmp=o[:-4]+'_'+o[-4:]
        cv2.imwrite(tmp,im,[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444] if JPG else []); os.rename(tmp,o); print('STYLE',p,k,round(_t.time()-t,1),flush=True)
    sys.exit()
sys.argv=['x',DOS,MODE]; from film5 import *
sys.stdout.reconfigure(line_buffering=True)
# ---------------------------------------------------------------- expressions validées par Kilyan le 22/12 (14 h 26)
DEGOUTE=dict(bi=.085,bo=-.045,ba=-.25,lu=.40,ls=-.16,ll=.20,net=1,mw=.180,cl=-.034,cr=-.026,moue=.22,fur=.35,fro=.8,nas=.35,gx=.0,gz=-.25)
CRIE=dict(bi=-.135,bo=.05,ba=-.4,lu=.10,ls=.30,ll=.16,fur=1,nas=.9,mw=.215,mo=.27,ol=1.2,teeth=1,jaw=1)
SERRE=dict(EXPR['concentration'],fur=1,nas=.6)
L0=np.array(r.P(26.5)['loc'])+A(0,14,0); V_=lambda a,b,k:tuple(np.array(a,float)*(1-k)+np.array(b,float)*k)
def cle(k,P):                                                                                   # valeur animée : clés (dessin, valeur), passages doux
    x=[q[0] for q in P]; y=[q[1] for q in P]
    if k<=x[0]: return y[0]
    if k>=x[-1]: return y[-1]
    i=max(j for j in range(len(x)) if x[j]<=k); u=(k-x[i])/(x[i+1]-x[i]); u=u*u*(3-2*u); return y[i]*(1-u)+y[i+1]*u
S_=lambda k,per,ph=0.: math.sin(2*math.pi*(k/per+ph))
def pose_d(k):
    """il regarde Mehdi partir, revient, fait non de la tête, soupire, puis lève les yeux vers nous quand on dit « FootZone » (dessin 18). Bouche fermée."""
    non=S_(k-5,8)*cle(k,[(4,0),(6,1),(13,.8),(17,0)])*.085; lacet=cle(k,[(0,.22),(4,0)]); soupir=cle(k,[(8,0),(13,1),(20,-.6),(28,0)]); leve=cle(k,[(16,0),(20,1)]); cligne=max(cle(k,[(1,0),(3,1),(5,0)]),cle(k,[(15,0),(17,1),(19,0)]),cle(k,[(31,0),(33,1),(35,0)]))
    f=dict(DEGOUTE); f['lu']=(.40-.10*leve)*(1-cligne)+.84*cligne; f['ll']=.20*(1-cligne)+.10*cligne; f['gz']=-.25+.45*leve; f['gx']=cle(k,[(0,1.1),(3,.7),(5,0)])-1.05*leve; f['bi']=.085+.020*leve; f['fro']=.8+.2*leve
    return dict(loc=tuple(L0+A(0,0,.045*soupir)),yaw=math.pi+.10,chest=(.10-.030*soupir,0,.15*non),head=(.10-.035*soupir-.060*leve,-.10+.03*S_(k,30),-.06+lacet+non),face=f,handl=(-.45,-.1,-3.1),handr=(.45,-.1,-3.1))
def pose_r(k):
    """dessins 0 à 6 : il serre les dents, arme, lève le poing et crie (bruitage « ahhh »). Ensuite la bouche ne bouge plus : la voix de Mehdi commence au dessin 9"""
    a=cle(k,[(0,0),(2,-.10),(5,1.04),(7,.98),(9,1.)]); cri=cle(k,[(2,0),(5,1)]); tr=cle(k,[(5,0),(7,1),(16,.55),(25,.8)]); sec=S_(k,3.)*tr
    f=dict(SERRE) if cri<=0 else dict(CRIE) if cri>=1 else melange(SERRE,CRIE,cri)
    return dict(loc=tuple(L0+A(0,0,-.05*(1-a)+.012*sec)),yaw=math.pi-.10,chest=(.20-.06*a+.012*sec,0,.02+.20*a),head=(.12-.14*a+.018*sec,.06*a,-.02-.08*a+.02*S_(k,9)*tr),face=f,mainr='poing',mainl='poing',
        handr=V_((.35,-.75,-2.60),(.21,-2.16+.05*sec,.53+.13*sec),a),elbr=V_((.8,.8,-.3),(.75,.1,-1),min(max(a,0),1)),handl=(-.75,-.55,-2.45+.03*sec),elbl=(-.8,.8,-.2),handdr=V_((0,-.5,-1),(-.1,-.35,1),min(max(a,0),1)))
def pose_m(k):
    """affiche de fin : il relève le menton et le sourcil, puis tient la pose"""
    a=cle(k,[(0,0),(6,1)]); f=melange(EXPR['neutre'],EXPR['provocation'],a); f['gx']=.6*a; c=cle(k,[(7,0),(8,1),(9,0)]); f['lu']=f['lu']*(1-c)+.84*c; f['lur']=f.get('lur',0)*(1-c)
    return dict(loc=tuple(L0+A(0,0,.02*S_(k,24))),yaw=math.pi+.16,chest=(.05-.02*a,0,-.10),head=(-.02-.08*a,.02+.05*a,-.10),face=f,handl=(-.45,-.1,-3.1),handr=(.45,-.1,-3.1))
REF=dict(d=dict(P=dict(pose_d(30),head=(.10,-.10,-.06),loc=tuple(L0),chest=(.10,0,0)),vue=visage_rayan(-24,8,-.1,62,.50,.545),qui='r',pose=pose_d,focus=8.,petit=0.,lisse=1.),
    r=dict(P=dict(loc=tuple(L0),yaw=math.pi-.10,chest=(.14,0,.22),head=(-.02,.06,-.10)),vue=visage_rayan(20,13.5,-1.4,46,.50,.36),qui='r',pose=pose_r,focus=13.,petit=.35),
    m=dict(P=dict(loc=tuple(L0),yaw=math.pi+.16,chest=(.03,0,-.10),head=(-.10,.07,-.10)),vue=visage_rayan(-14,13.5,-1.2,46,.50,.36),qui='m',pose=pose_m,focus=13.,petit=.35))
VUE={}
def vue_(p):                                                                                    # caméra calée une fois sur la pose de référence validée
    if p not in VUE: I=REF[p]; a=m if I['qui']=='m' else r; a.ch.pose(dict(I['P'],face=EXPR['neutre'])); VUE[p]=I['vue'](m,a)
    return VUE[p]
def rendre(bord,ech): s.S.cycles.samples=ech; c=s.render(DOS+'/_h.exr',w,h,bord); return lire(DOS+'/_h.exr'),c
def cam_decor(vis):
    for o in DEC: o.visible_camera=vis
def bord(v,ch):
    M_=np.array(s.cam.matrix_world); a,up,d=M_[:3,0],M_[:3,1],-M_[:3,2]; k=v['lens']/24*h; P=np.array([p for o in ch.tout() if not o.hide_render for p in (getv(o)[::30]@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3])])-v['cam']; z=P@d; ok=z>.4; x=w/2+P[ok]@a/z[ok]*k; y=h/2-P[ok]@up/z[ok]*k; m_=8
    return tuple(float(np.clip(q,0,1)) for q in((x.min()-m_)/w,(x.max()+m_)/w,1-(y.max()+m_)/h,1-(y.min()-m_)/h))
def sur(dec,P):
    a=np.clip(P['Combined'][...,3:4],0,1); pl=a[...,0]>.5; R={}
    for k in dec:
        if k=='Combined': R[k]=np.concatenate([P[k][...,:3]+dec[k][...,:3]*(1-a),np.maximum(a,dec[k][...,3:4])],-1)
        elif k in P: R[k]=np.where(pl if dec[k].ndim==2 else pl[...,None],P[k],dec[k])
    return R
L_=TOUT if len(ARG)<3 else [(q[0],int(q[1:])) for q in ARG[2].split(',')]; T=[]; s.E.ball.hide_render=True
for p,k in L_:
    if fait(p,k) or os.path.exists(FIC(p,k,'pkl')): continue
    fd='%s/decor_%s.npz'%(DOS,p); prev=1.35*(T[-1] if T else 60*(w/720)**2)+(0 if os.path.exists(fd) else 200*(w/720)**2)
    if _t.time()-T0+prev>MAXI: print('PAUSE : relancer la même commande, prochain dessin %s%d'%(p,k)); break
    I=REF[p]; v=vue_(p); a=m if I['qui']=='m' else r; s.camera(v['cam'],v['to'],v['lens'],0.); lumiere(v)
    if not os.path.exists(fd):
        t=_t.time(); s.M.visible(False); s.R.visible(False); s.E.ball.hide_render=True; cam_decor(True); P,_=rendre(None,24); np.savez(fd[:-4]+'_tmp.npz',**{q:u.astype(np.float32 if q in('Depth','Object Index') else np.float16) for q,u in P.items()}); os.rename(fd[:-4]+'_tmp.npz',fd); print('DECOR',p,round(_t.time()-t,1),'s')
    t=_t.time(); dec={q:u.astype(np.float32) for q,u in np.load(fd).items()}; s.M.visible(I['qui']=='m'); s.R.visible(I['qui']=='r'); a.ch.pose(I['pose'](k)); s.E.ball.hide_render=True; cam_decor(False); P,c=rendre(bord(v,a.ch),18); cam_decor(True); R=sur(dec,P); R['Ombre']=np.zeros((h,w),np.float32)
    c.update(focus=I['focus'],petit=I['petit'],lisse=I.get('lisse',0.),t=k/12,fx={},balle=(540,960,1.),v=v); f=FIC(p,k,'pkl'); pickle.dump(({'plein':{q:u.astype(np.float32 if q in('Depth','Object Index') else np.float16) for q,u in R.items()}},c),open(f+'_','wb'),4); os.rename(f+'_',f); T.append(_t.time()-t); print('DESSIN',p,k,round(T[-1],1),'s')
else: print('FINI : tous les dessins demandés sont là')
