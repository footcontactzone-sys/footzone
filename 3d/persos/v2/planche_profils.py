"""planche avant / après sur 5 vues : python3 planche_profils.py DOSSIER cle TITRE SORTIE"""
import sys,os; from PIL import Image,ImageDraw,ImageFont
D,c,T,S=sys.argv[1:5]; F=lambda z:ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../../polices/Anton-Regular.ttf',z); V=(('face','FACE'),('34','TROIS QUARTS'),('gauche','PROFIL GAUCHE'),('droit','PROFIL DROIT'),('enerve','PROFIL ÉNERVÉ')); im=Image.new('RGB',(1080,110+640*5),'#0c0f14'); d=ImageDraw.Draw(im); [im.paste(Image.open('%s/%s_%s_%s.png'%(D,a,c,v)),(540*i,110+640*j)) for j,(v,n) in enumerate(V) for i,a in enumerate(('avant','apres'))]; d.rectangle([537,110,543,3310],fill='#0a0626'); d.text((540,55),T,font=F(62),fill='#fff',anchor='mm')
for j,(v,n) in enumerate(V):
    d.rectangle([0,107+640*j,1080,113+640*j],fill='#0a0626'); d.text((540,110+640*j+604),n,font=F(38),fill='#fff',anchor='mm',stroke_width=5,stroke_fill='#0a0626')
    for i,(t,q) in enumerate((('AVANT','#ffffff'),('APRÈS','#ffd84d'))): d.text((28+540*i,152+640*j),t,font=F(44),fill=q,anchor='lm',stroke_width=6,stroke_fill='#0a0626')
im.save(S,quality=94,subsampling=0)
