"""Planche de zooms : python3 zooms.py IMAGE.jpg SORTIE.jpg "TITRE:x,y,cote" …   (3 colonnes)"""
import sys,cv2,numpy as np; from PIL import Image,ImageDraw,ImageFont; import os
im=Image.open(sys.argv[1]).convert('RGB'); A=[a.rsplit(':',1) for a in sys.argv[3:]]; S,g,b=620,14,64; n=len(A); c=2 if n==4 else 3; r=-(-n//c); W=Image.new('RGB',(c*S+(c+1)*g,r*(S+b)+(r+1)*g),(12,15,20)); d=ImageDraw.Draw(W); F=ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../polices/Anton-Regular.ttf',38)
for i,(t,q) in enumerate(A):
    x,y,w=map(int,q.split(',')); X,Y=g+(i%c)*(S+g),g+(i//c)*(S+b+g); d.text((X+4,Y+b/2),t,font=F,fill=(34,197,94),anchor='lm'); W.paste(im.crop((x,y,x+w,y+w)).resize((S,S),Image.LANCZOS),(X,Y+b))
W.save(sys.argv[2],quality=94)
