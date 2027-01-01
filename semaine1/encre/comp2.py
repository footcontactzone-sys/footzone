import cv2,numpy as np,json
from PIL import Image,ImageDraw,ImageFont
F=lambda n:ImageFont.truetype('/tmp/studio/3d/polices/Anton-Regular.ttf',n)
def av(p,t):
    T=json.load(open('/tmp/dr/avant2/anim_f/%s.json'%p))['t']; i=int(np.argmin(np.abs(np.array(T)-t))); c=cv2.VideoCapture('/tmp/dr/avant2/anim_f/%s.mp4'%p)
    for _ in range(i+1): ok,f=c.read()
    return cv2.resize(f,(1080,1920),interpolation=cv2.INTER_CUBIC)
for p,i,y0,nom in(('a_vu',16,420,'arbitre'),('z_enzo',34,420,'enzo'),('m_score',36,360,'moussa')):
    a,b=av(p,i/24)[y0:y0+1300],cv2.imread('/tmp/dr/f_%s.png'%p)[y0:y0+1300]; im=np.full((1430,2190,3),(20,14,11),np.uint8); im[130:,:1080]=a; im[130:,1110:]=b; I=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(I); d.text((540,64),'AVANT',font=F(76),fill='#9aa3b2',anchor='mm'); d.text((1650,64),'APRÈS',font=F(76),fill='#19e68c',anchor='mm'); I.save('/home/claude/envoi/tribunal/%s-avant-apres.jpg'%nom,quality=92)
