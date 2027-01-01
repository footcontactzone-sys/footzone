import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F=lambda z:ImageFont.truetype('/home/claude/footzone/3d/polices/Anton-Regular.ttf',z); O='/home/claude/footzone/3d/decors/images/'
a,b=cv2.imread(O+'city_blinde_brouillon.jpg')[...,::-1],cv2.imread('/tmp/essai.png')[...,::-1]
def pl(L,out,w):
    ims=[Image.fromarray(np.ascontiguousarray(i)) for _,i in L]; h=sum(i.height+90 for i in ims); P=Image.new('RGB',(w,h),'#0b0e14'); d=ImageDraw.Draw(P); y=0
    for (t,_),i in zip(L,ims): d.text((w/2,y+45),t,font=F(48),fill='#fff',anchor='mm'); P.paste(i,((w-i.width)//2,y+90)); y+=i.height+90
    P.save(out,quality=95)
Z=np.s_[665:1185,0:1080]; pl([('AVANT, TAILLE NORMALE',a[Z]),('APRÈS, TAILLE NORMALE',b[Z])],O+'essai_net_normal.jpg',1080)
g=lambda im,x,y,w,h,k:cv2.resize(im[y:y+h,x:x+w],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
R=[(430,680,270,300),(68,690,270,300),(740,840,270,340)]; L=[]
for t,(x,y,w,h) in zip(('JORDAN ET MOUSSA','INÈS ET LE 22','ENZO'),R): L.append((t+' : AVANT / APRÈS',np.hstack([g(a,x,y,w,h,4),np.zeros((h*4,20,3),np.uint8),g(b,x,y,w,h,4)])))
pl(L,O+'essai_net_zoom.jpg',2180)
