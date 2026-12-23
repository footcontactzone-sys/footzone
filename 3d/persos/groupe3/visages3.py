"""planche des 5 visages du groupe 3 (face + profil) : python3 visages3.py [cles…]  (images /tmp/g3/<cle>_v.jpg faites par voir3.py)"""
import sys
from PIL import Image,ImageDraw,ImageFont; import os
I=os.path.dirname(os.path.abspath(__file__)); F=lambda z:ImageFont.truetype(I+'/../../polices/Anton-Regular.ttf',z); N=(('sofiane','SOFIANE'),('samira','SAMIRA'),('aminata','AMINATA'),('ibrahim','IBRAHIM'),('nassim','NASSIM')); w,h=720,700; N=[q for q in N if q[0] in sys.argv[1:]] or N; im=Image.new('RGB',(2*w+60,150+len(N)*(h+20)),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,75),'GROUPE 3 : LES %d VISAGES'%len(N) if len(N)==5 else 'GROUPE 3 : LES %d RETOUCHES'%len(N),font=F(80),fill='#fff',anchor='mm')
for j,(c,n) in enumerate(N):
    q=Image.open('/tmp/g3/%s_v.jpg'%c); y=150+j*(h+20); t=40 if c in('sofiane',) else 90
    for i in(0,1): im.paste(q.crop((i*w,t,(i+1)*w,t+h)),(20+i*(w+20),y))
    d.text((44,y+h-22),n,font=F(64),fill='#ffd84a',stroke_width=7,stroke_fill='#0b0e14',anchor='ls')
im.save(I+('/visages3.jpg' if len(N)==5 else '/retouches3.jpg'),quality=93,subsampling=0)
