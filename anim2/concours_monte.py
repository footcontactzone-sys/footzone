"""Écran de l'appli dans l'annonce du concours : python3 concours_monte.py RAW.mp4 DOSSIER_CAPTURES SORTIE.mp4
Un seul défilement, la carte citée par Mehdi est entourée. La zone verte n'est remplacée que dans le téléphone."""
import sys,json,subprocess,cv2,numpy as np; from PIL import Image,ImageDraw,ImageFont
RAW,D,OUT=sys.argv[1:4]; X0,Y0,W_,H_=270,430,540,1150; T0,T1=7.06,13.66; I=json.load(open(D+'/info.json')); E=H_/856
g=lambda n:cv2.resize(cv2.imread(D+'/%s.png'%n),(W_,H_),interpolation=cv2.INTER_AREA)
a,b0=g('a'),g('b0'); S=[g('s1_%02d'%i) for i in range(1,13)]; ez=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u))); ys=int(round((I['rec'][2]-62)*E))          # haut de la feuille
def carte(im,c,k):
    if k<=0: return im
    y=I[c][2]+I[c][0]-I['S1']; r=[int(16*E*.62),int((y-5)*E),int(W_-16*E*.62),int((y+I[c][1]+5)*E)]; o=Image.fromarray(im[...,::-1]).convert('RGBA'); l=Image.new('RGBA',(W_*3,H_*3),(0,0,0,0)); ImageDraw.Draw(l).rounded_rectangle([v*3 for v in r],42,outline=(61,240,127,int(255*k)),width=12); return np.array(Image.alpha_composite(o,l.resize((W_,H_),Image.LANCZOS)).convert('RGB'))[...,::-1].copy()
def ecran(u):
    if u<.75:
        im=a.copy()
        if u>.42: k=ez((u-.42)/.25); o=im.copy(); c=(int(I['box'][0]*E),int(I['box'][1]*E)); cv2.circle(o,c,int(16+26*k),(255,255,255),-1,cv2.LINE_AA); im=cv2.addWeighted(o,.45*(1-k*.6),im,1-.45*(1-k*.6),0)
        return im
    if u<1.05: k=ez((u-.75)/.3); im=cv2.convertScaleAbs(a,alpha=1-.62*k); dy=int((H_-ys)*(1-k)); im[ys+dy:]=b0[ys:H_-dy]; return im
    if u<1.55: return b0
    if u<1.95: return S[min(11,int((u-1.55)/.4*12))]
    return carte(S[11],'rec',ez((u-1.95)/.2)) if u<3.24 else carte(S[11],'act',ez((u-3.27)/.2))
c=cv2.VideoCapture(RAW); f=c.get(5); n=int(c.get(7)); e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(f),'-i','-','-i',RAW,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
F=ImageFont.truetype('/tmp/studio/3d/polices/Anton-Regular.ttf',34)
for i in range(n):
    ok,im=c.read(); t=i/f
    if not ok: break
    if T0<=t<T1:
        r=im[Y0:Y0+H_,X0:X0+W_].astype(np.float32); m=np.clip((r[...,1]-np.maximum(r[...,0],r[...,2])-60)/90,0,1); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),.8)[...,None]; dv=r.copy(); dv[...,1]=np.minimum(dv[...,1],np.maximum(dv[...,0],dv[...,2])); im[Y0:Y0+H_,X0:X0+W_]=np.uint8(dv*(1-m)+ecran(t-T0)*m)
        p=Image.fromarray(im[180:300,20:300,::-1]); ImageDraw.Draw(p).text((146,78),'Exemple',font=F,fill='#ffffff',anchor='mm'); im[180:300,20:300]=np.array(p)[...,::-1]
    e.stdin.write(im.tobytes())
e.stdin.close(); print(e.wait(),i+1,'images')
