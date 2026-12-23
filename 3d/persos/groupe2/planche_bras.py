"""planche des 6 vues d'un bras : python3 planche_bras.py cle NOM -> bras_cle.jpg (images de test_bras.py)"""
import sys,os; from PIL import Image,ImageDraw,ImageFont; I=os.path.dirname(os.path.abspath(__file__)); c,t=sys.argv[1:3]; F=lambda z:ImageFont.truetype(I+'/../../../polices/Anton-Regular.ttf',z)
V=[('tendu_face','TENDU, FACE'),('droit_face','90°, FACE'),('fond_face','PLIÉ À FOND, FACE'),('tendu_dos','TENDU, DOS'),('droit_profil','90°, PROFIL'),('fond_dos','PLIÉ À FOND, DOS')]; im=Image.new('RGB',(1120,90+3*560),'#0b0e14'); d=ImageDraw.Draw(im); d.text((560,45),t,font=F(48),fill='#fff',anchor='mm')
for i,(v,n) in enumerate([V[k] for k in(0,3,1,4,2,5)]): x,y=(i%2)*560,90+(i//2)*560; im.paste(Image.open('/tmp/tb/%s_%s.png'%(c,v)).resize((554,554),Image.LANCZOS),(x+3,y+3)); d.text((x+280,y+522),n,font=F(34),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
im.save(I+'/bras_%s.jpg'%c,quality=93,subsampling=0)
