import cv2,numpy as np,json
from PIL import Image,ImageDraw,ImageFont
F=lambda n:ImageFont.truetype('/tmp/studio/3d/polices/Anton-Regular.ttf',n)
def av(p,t):
    T=json.load(open('/tmp/dr/avant/anim/%s.json'%p))['t']; i=int(np.argmin(np.abs(np.array(T)-t))); c=cv2.VideoCapture('/tmp/dr/avant/anim/%s.mp4'%p)
    for _ in range(i+1): ok,f=c.read()
    return f
def planche(p,i,ap,boite,sortie):
    a=av(p,i/24); b=cv2.imread(ap); x0,y0,x1,y1=boite; k=900/(x1-x0); q=[cv2.resize(v[y0:y1,x0:x1],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC) for v in(a,b)]; h=q[0].shape[0]; im=np.full((h+130,1830,3),(20,14,11),np.uint8); im[130:,0:900]=q[0][:,:900]; im[130:,930:1830]=q[1][:,:900]; I=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(I)
    d.text((450,64),'AVANT',font=F(76),fill='#9aa3b2',anchor='mm'); d.text((1380,64),'APRÈS',font=F(76),fill='#19e68c',anchor='mm'); I.save(sortie,quality=92)
if __name__=='__main__':
    import os; os.makedirs('/home/claude/envoi/daron',exist_ok=True)
    planche('d_vante',20,'/tmp/dr/v/a_ess_020.jpg',(150,640,1000,1640),'/home/claude/envoi/daron/daron-avant-apres.jpg'); planche('p_jambes',20,'/tmp/dr/v/p_jambes_020.jpg',(60,760,1000,1760),'/home/claude/envoi/daron/petit-frere-avant-apres.jpg')
