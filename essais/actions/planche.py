"""python3 planche.py : les 7 actions côte à côte (début, fin) -> planche-1.jpg et planche-2.jpg"""
import cv2,numpy as np,glob,os; from PIL import Image,ImageDraw,ImageFont
I_=os.path.dirname(os.path.abspath(__file__))+'/'; T=glob.glob(I_+'../../**/*[Ss]aira*.ttf',recursive=True)+glob.glob(I_+'../../**/*nton*.ttf',recursive=True)+['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']; F=ImageFont.truetype(T[0],46)
N=[('dribble','1. Dribble'),('frappe','2. Frappe'),('but','3. But'),('controle','4. Contrôle'),('defense','5. Défense'),('arret','6. Arrêt'),('passe','7. Passe')]; w,h=420,747; g=16; t=74
def ligne(L):
    im=Image.new('RGB',(2*(2*w+6)+3*g,((len(L)+1)//2)*(h+t+g)+g),'#101418'); d=ImageDraw.Draw(im)
    for k,(p,n) in enumerate(L):
        x=g+(k%2)*(2*w+6+g); y=g+(k//2)*(h+t+g); d.text((x+4,y+6),n,font=F,fill='#ffffff')
        for j,q in enumerate(('1-debut','2-fin')): im.paste(Image.open(I_+'images/%s-%s.jpg'%(p,q)).resize((w,h),Image.LANCZOS),(x+j*(w+6),y+t))
    return im
ligne(N[:4]).save(I_+'planche-1.jpg',quality=92); ligne(N[4:]).save(I_+'planche-2.jpg',quality=92)
