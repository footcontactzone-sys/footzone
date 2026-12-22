"""montage : style, effets, mouvements de caméra 2D, footzone.app. python3 montage5.py DOSSIER [images] [--jpg] -> DOSSIER/s000.png ou .jpg (1080x1920)"""
import sys,os,time; from style5 import *; import style5
sys.stdout.reconfigure(line_buffering=True)
def signature():
    """footzone.app, petit, blanc, ombre douce (pas de contour noir)"""
    S=3; f=ImageFont.truetype(ANT,58*S); t='footzone.app'; w_=int(f.getlength(t)); L=Image.new('L',(W,H)); im=Image.new('L',(w_+60*S,120*S)); ImageDraw.Draw(im).text((30*S,60*S),t,font=f,fill=255,anchor='lm'); im=im.resize((im.width//S,im.height//S),Image.LANCZOS); L.paste(im,(64-30,196-60)); m=np.float32(L)/255; o=np.maximum(cv2.GaussianBlur(m,(0,0),7)*1.5,cv2.GaussianBlur(m,(0,0),2.5)*.9); return m[...,None],np.clip(o,0,1)[...,None]*.62
SM,SO=signature()
def bande(y0,y1,y2,y3):
    P=lambda q:np.int32(np.array(q)*8); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[P(q) for q in([(-5,y0),(W+5,y0),(W+5,y1),(-5,y2)],)],255,cv2.LINE_AA,3); return np.float32(m)[...,None]/255
def case():
    """plan 2 : gros plan cadré comme une case de BD. « footzone.app » est posé sur la bande du haut, jamais sur les boucles"""
    out=[]
    for a,b in((bande(-5,230,284,0),bande(-5,218,272,0)),): out.append((a,b))
    d=np.clip((np.hypot((XX%14)-7,(YY%14)-7)<(1.2+2.6*np.abs(YY-960)/960)).astype(np.float32),0,1); d=cv2.GaussianBlur(d,(0,0),.7)[...,None]; return out,d
CASE=None
def signe(s,plan=''):
    global CASE
    if plan=='2':
        CASE=CASE or case()
        for lis,ban in CASE[0]: s=s*(1-lis)+hexc('#19e68c')*lis; s=s*(1-ban)+(hexc('#0a0626')*(1-CASE[1]*.55)+hexc('#2a1a66')*CASE[1]*.55)*ban
    s=s*(1-SO)+hexc('#0a0626')*SO; return s*(1-SM)+SM
ZOOM={'2':(1.0,1.045,(540,980)),'3':(1.0,1.055,(560,1150)),'5':(1.0,1.05,(420,960))}
def image(k):
    R,c=pickle.load(open('%s/%03d.pkl'%(D,k),'rb')); s=compose('',k,(R,c)); n,i=c['plan'],c['i']
    if n in ZOOM: a,b,(cx,cy)=ZOOM[n]; N={'2':6,'3':12,'5':6}[n]; z=a+(b-a)*i/(N-1); s=cv2.warpAffine(s.astype(np.float32),np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return signe(cl(s),n)
def masque(k):
    """persos et ballon en blanc : sert à glisser un gros titre derrière eux, jamais sur un visage"""
    R,c=pickle.load(open('%s/%03d.pkl'%(D,k),'rb')); q=cv2.resize(np.round(R['plein']['Object Index']).astype(np.float32),(W,H),interpolation=0); m=(((q>=10)&(q<30))|(q==97)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.4)
    if 'avant' in R: a=cv2.resize(R['avant']['Combined'][...,3].astype(np.float32),(W,H)); m=np.maximum(m,cv2.GaussianBlur(np.clip(a,0,1),(0,0),R and c['fx'].get('flou_avant',1)))
    n,i=c['plan'],c['i']
    if n in ZOOM: a,b,(cx,cy)=ZOOM[n]; z=a+(b-a)*i/({'2':6,'3':12,'5':6}[n]-1); m=cv2.warpAffine(m,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return (np.clip(m,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    JPG='--jpg' in sys.argv; a=[q for q in sys.argv[1:] if q!='--jpg']; K=eval('list(%s)'%a[1]) if len(a)>1 else range(48)                   # --jpg : JPEG qualité 95 + masques (pour la branche rendus-3d)
    for k in K:
        o='%s/s%03d.%s'%(D,k,'jpg' if JPG else 'png')
        if os.path.exists(o) or not os.path.exists('%s/%03d.pkl'%(D,k)): continue
        t=time.time(); im=(image(k)[...,::-1]*255+.5).astype(np.uint8)
        if JPG: cv2.imwrite('%s/m%03d.png'%(D,k),masque(k)); cv2.imwrite(o[:-4]+'_.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); os.rename(o[:-4]+'_.jpg',o)
        else: cv2.imwrite(o,im)
        print('STYLE',k,round(time.time()-t,1))
