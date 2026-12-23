"""brouillon + city vide + plan : python3 planche_brouillon.py blinde.jpg vide.jpg plan.jpg SORTIE.jpg"""
import sys,os; from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../polices/Anton-Regular.ttf',z); a,b,c=[Image.open(f).convert('RGB') for f in sys.argv[1:4]]; c=c.resize((1080,1500)); im=Image.new('RGB',(1080*3+80,1920+210),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,60),'CITY : BROUILLON POUR VALIDER LES PLACES',font=F(66),fill='#fff',anchor='mm')
for i,(q,t,y) in enumerate(((a,'CITY BLINDÉ',190),(b,'CITY VIDE, MÊME CADRAGE',190),(c,'VU DE DESSUS',400))): x=20+i*1100; im.paste(q,(x,y)); d.text((x+540,148),t,font=F(48),fill='#ffd84a',anchor='mm')
im.save(sys.argv[4],quality=92)
