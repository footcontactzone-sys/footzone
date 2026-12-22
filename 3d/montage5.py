"""montage : style, effets, mouvements de caméra 2D, footzone.app. python3 montage5.py DOSSIER [images] -> DOSSIER/s000.png (1080x1920)"""
import sys,os,time; from style5 import *; import style5
sys.stdout.reconfigure(line_buffering=True)
def signature():
    """footzone.app, petit, blanc, ombre douce (pas de contour noir)"""
    S=3; f=ImageFont.truetype(ANT,58*S); t='footzone.app'; w_=int(f.getlength(t)); L=Image.new('L',(W,H)); im=Image.new('L',(w_+60*S,120*S)); ImageDraw.Draw(im).text((30*S,60*S),t,font=f,fill=255,anchor='lm'); im=im.resize((im.width//S,im.height//S),Image.LANCZOS); L.paste(im,(64-30,196-60)); m=np.float32(L)/255; o=np.maximum(cv2.GaussianBlur(m,(0,0),7)*1.5,cv2.GaussianBlur(m,(0,0),2.5)*.9); return m[...,None],np.clip(o,0,1)[...,None]*.62
SM,SO=signature()
def signe(s): s=s*(1-SO)+hexc('#0a0626')*SO; return s*(1-SM)+SM
ZOOM={'2':(1.0,1.045,(540,980)),'3':(1.0,1.055,(560,1150)),'5':(1.0,1.05,(420,960))}
def image(k):
    R,c=pickle.load(open('%s/%03d.pkl'%(D,k),'rb')); s=compose('',k,(R,c)); n,i=c['plan'],c['i']
    if n in ZOOM: a,b,(cx,cy)=ZOOM[n]; N={'2':6,'3':12,'5':6}[n]; z=a+(b-a)*i/(N-1); s=cv2.warpAffine(s.astype(np.float32),np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return signe(cl(s))
if __name__=='__main__':
    K=eval('list(%s)'%sys.argv[2]) if len(sys.argv)>2 else range(48)
    for k in K:
        o='%s/s%03d.png'%(D,k)
        if os.path.exists(o) or not os.path.exists('%s/%03d.pkl'%(D,k)): continue
        t=time.time(); cv2.imwrite(o,(image(k)[...,::-1]*255+.5).astype(np.uint8),[1,1]); print('STYLE',k,round(time.time()-t,1))
