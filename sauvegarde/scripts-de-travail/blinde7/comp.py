import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
A='/tmp/studio/3d/polices/Anton-Regular.ttf'; F=lambda n:ImageFont.truetype(A,n)
av=cv2.imread('/tmp/b7/avant.jpg'); ap=cv2.imread('/tmp/b7/cv2/apres.jpg'); E=cv2.imread('/tmp/studio/3d/encrage_essai.jpg')
x0,x1=70+2*(560+14),70+2*(560+14)+560; Y=[130,130+3*614-200+30,130+2*(3*614-200+30)]; g=[E[y:y+600,x0:x1] for y in Y]; W,H=1080,1920; col=np.vstack([cv2.resize(i,(597,640),interpolation=cv2.INTER_AREA) for i in g])
gap,top=36,130; im=np.full((top+H+30,30+W+gap+W+gap+597+30,3),(20,14,11),np.uint8); xs=[30,30+W+gap,30+2*(W+gap)]
for x,i in zip(xs,(av,ap,col)): im[top:top+H,x:x+i.shape[1]]=i
I=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(I)
for x,w,t,c in zip(xs,(W,W,597),('AVANT','APRÈS','RÉFÉRENCE : MOYEN'),('#9aa3b2','#19e68c','#ffffff')): d.text((x+w/2,68),t,font=F(72 if w>600 else 62),fill=c,anchor='mm')
I.save('/tmp/b7/comp.jpg',quality=92)
z=lambda i,b:cv2.resize(i[b[1]:b[3],b[0]:b[2]],(900,1000),interpolation=cv2.INTER_CUBIC); cv2.imwrite('/tmp/b7/zoom.jpg',np.hstack([z(ap,(306,860,816,1427)),cv2.resize(ap[1380:1920,0:1080],(2000,1000),interpolation=2)]))
