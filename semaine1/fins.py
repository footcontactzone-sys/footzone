"""Les fins dans la scène (30/12) : pose le vrai logo et FOOTZONE.APP sur la bâche ou le panneau vide calculé en 3D, en perspective et à la lumière de la scène.
coins : les quatre coins (haut gauche, haut droite, bas droite, bas gauche) en unités de la scène ; vue : (cam, to, lens) du plan."""
import os,cv2,numpy as np; from PIL import Image,ImageDraw,ImageFont
ICFI=os.path.dirname(os.path.abspath(__file__)); G3F=ICFI+'/../3d/'; ANTF=G3F+'polices/Anton-Regular.ttf'
def proj(V,cam,to,lens,w,h):
    C=np.array(cam,float); F=np.array(to,float)-C; F/=np.linalg.norm(F); R=np.cross(F,[0,0,1.]); R/=np.linalg.norm(R); U=np.cross(R,F); v=np.array(V,float)-C; d=v@F; f=lens/24*h; return w/2+v@R/d*f,h/2-v@U/d*f
def panneau(l,h,app=(250,214,30),marge=.115,part=.40,k=2,haut=0.):
    """logo officiel et FOOTZONE.APP, sur fond transparent, dans un rectangle l x h (pixels) ; jamais redessiné"""
    im=Image.new('RGBA',(l*k,h*k),(0,0,0,0)); L=Image.open(G3F+'logo_word.png').convert('RGBA'); H_=h*k*(1-2*marge); lh=int(H_*part); lw=int(lh*L.width/L.height); mx=int(l*k*(1-1.3*marge)); 
    if lw>mx: lw=mx; lh=int(lw*L.height/L.width)
    ah=int(H_-lh-H_*.09); f=ImageFont.truetype(ANTF,100); b=f.getbbox('FOOTZONE.APP'); f=ImageFont.truetype(ANTF,int(100*min(ah/(b[3]-b[1]),lw*1.0/(b[2]-b[0])))); b=f.getbbox('FOOTZONE.APP'); tw,th=b[2]-b[0],b[3]-b[1]; g=int(H_*.09); y=(h*k-(lh+g+th))//2-int(haut*h*k); cx=l*k//2
    om=Image.new('L',im.size,0); d=ImageDraw.Draw(om); om.paste(L.resize((lw,lh),3).split()[3],(cx-lw//2+3*k,y+3*k)); d.text((cx-tw//2-b[0]+3*k,y+lh+g-b[1]+3*k),'FOOTZONE.APP',font=f,fill=255); im.paste((8,16,48,110),(0,0),om)          # petite ombre, comme une impression
    im.alpha_composite(L.resize((lw,lh),3),(cx-lw//2,y)); ImageDraw.Draw(im).text((cx-tw//2-b[0],y+lh+g-b[1]),'FOOTZONE.APP',font=f,fill=(*app,255)); return np.array(im)
class Bache:
    def __init__(s,coins,vue,W=1080,H=1920,**k):
        P=np.float32([proj(c,*vue,W,H) for c in coins]); s.P=P; l=int(np.linalg.norm(P[1]-P[0])); h=int(np.linalg.norm(P[3]-P[0])); q=panneau(l,h,**k).astype(np.float32); q[...,:3]*=q[...,3:]/255; hh,ww=q.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([(0,0),(ww,0),(ww,hh),(0,hh)]),P); s.q=cv2.warpPerspective(cv2.GaussianBlur(q,(0,0),.8),M,(W,H),flags=cv2.INTER_AREA)[...,[2,1,0,3]]; s.a=s.q[...,3:]/255; m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,np.int32(P),1); s.m=m
    def pose(s,f,devant=None):
        """f : image BGR ; devant : masque (0 à 1) de ce qui passe devant la bâche"""
        g=cv2.GaussianBlur(f,(0,0),9).astype(np.float32).mean(2); r=np.clip(g/np.median(g[s.m>0]),.82,1.12)[...,None]; a=s.a if devant is None else s.a*(1-devant[...,None]); c=np.clip(s.q[...,:3]*r,0,255); return np.uint8(np.clip(f*(1-a)+c*(a/np.maximum(s.a,1e-3)),0,255)+.5)
