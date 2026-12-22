import cv2,numpy as np,sys; from post import text,H,W,cl,hexc
from PIL import Image,ImageDraw,ImageFont
import shutil; O='/home/claude/out/'; N=[('1','1. Course','1 s'),('2','2. Face-à-face','0,5 s'),('3','3. Passement','1 s, ralenti'),('4','4. Crochet','1 s'),('5','5. Fin','0,5 s')]
f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',s); P=Image.new('RGB',(5*540+6*30,960+250),(10,6,38)); d=ImageDraw.Draw(P)
for k,(n,t,u) in enumerate(N):
    i=cv2.resize(cv2.imread('s5/i%s.png'%n),(540,960),interpolation=cv2.INTER_AREA)[...,::-1].copy(); m=np.ones((960,540),bool); m[75:775,30:540]=False; m[420:775,470:]=True; g=i.astype(np.float32); g[m]=g[m]*.42+np.float32([70,60,90])*.45; x=30+k*570; P.paste(Image.fromarray(g.astype(np.uint8)),(x,140)); d=ImageDraw.Draw(P); d.text((x,30),t,font=f(54),fill='#ffffff'); d.text((x+540,46),u,font=f(34),fill='#19e68c',anchor='ra')
d.text((30,1125),'ZONES GRISÉES : CE QUE TIKTOK CACHE (ONGLETS, ICÔNES, LÉGENDE)',font=f(40),fill='#c9c4e6'); P.save(O+'footzone-3d-mise-en-scene-planche.jpg',quality=93)
for n,q in(('1','plan1-course'),('2','plan2-regard'),('3','plan3-passement'),('4','plan4-crochet'),('4flash','plan4-flash-bd'),('5','plan5-rayan')): cv2.imwrite(O+'footzone-3d-%s.jpg'%q,cv2.imread('s5/i%s.png'%n),[1,94])
