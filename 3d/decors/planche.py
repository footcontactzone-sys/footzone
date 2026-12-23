"""planches du lot 1 à partir des images /tmp/l1_*.jpg : python3 planche.py"""
from PIL import Image,ImageDraw,ImageFont; import os; I=os.path.dirname(os.path.abspath(__file__)); F=lambda z:ImageFont.truetype(I+'/../polices/Anton-Regular.ttf',z)
def pl(t,L,out):
    im=Image.new('RGB',(4*560-20+40,110+980+20),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,55),t,font=F(56),fill='#fff',anchor='mm')
    for i,(f,n) in enumerate(L): x=20+i*560; im.paste(Image.open('/tmp/l1_%s.jpg'%f).resize((540,960),Image.LANCZOS),(x,110)); d.text((x+270,1036),n,font=F(38),fill='#ffd84a',stroke_width=5,stroke_fill='#0b0e14',anchor='mm')
    im.save(out,quality=93,subsampling=0)
pl('DÉCORS, LOT 1',[('blinde','CITY BLINDÉ'),('vide','CITY VIDE, PROJECTEURS'),('chemin','CHEMIN ET PORTAIL'),('arrivee','ARRIVÉE AU CITY')],I+'/lot1.jpg'); pl('OBJETS, LOT 1',[('main','TENU À UNE MAIN'),('seul','TÉLÉPHONE SEUL'),('ballon','BALLON AU SOL'),('bras','BALLON SOUS LE BRAS')],I+'/../objets/lot1.jpg')
