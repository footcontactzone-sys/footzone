"""les 12 persos, bras à 90° de face et plié à fond de dos (images de test_bras.py) -> bras_12.jpg"""
import os; from PIL import Image,ImageDraw,ImageFont; I=os.path.dirname(os.path.abspath(__file__)); F=lambda z:ImageFont.truetype(I+'/../../../polices/Anton-Regular.ttf',z)
N=dict(mehdi='MEHDI',karim='KARIM',kevin='KÉVIN',rayan='RAYAN',ancien="L'ANCIEN",yanis='YANIS',theo='THÉO',ines='INÈS',enzo='ENZO',lucas='LUCAS',moussa='MOUSSA',jordan='JORDAN'); im=Image.new('RGB',(4*480+20,100+6*340+20),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,50),'BRAS SIMPLES, LES 12 PERSOS',font=F(56),fill='#fff',anchor='mm')
im=Image.new('RGB',(6*330+20,100+4*336+10),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,50),'BRAS SIMPLES, LES 12 PERSOS',font=F(56),fill='#fff',anchor='mm')
for i,(c,n) in enumerate(N.items()):
    x=10+(i%6)*330
    for k,v in enumerate(('droit_face','fond_dos')): im.paste(Image.open('/tmp/tb/%s_%s.png'%(c,v)).resize((326,332),Image.LANCZOS),(x+2,100+(i//6)*672+k*336))
    d.text((x+165,100+(i//6)*672+306),n,font=F(32),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
im.save(I+'/bras_12.jpg',quality=93,subsampling=0)
