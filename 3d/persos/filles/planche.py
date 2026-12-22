"""python3 planche.py DOSSIER SORTIE : A, B, C en lignes ; face, trois quarts, profil en colonnes"""
import sys,os; from PIL import Image,ImageDraw,ImageFont
D,S=sys.argv[1:3]; F=lambda z:ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../../polices/Anton-Regular.ttf',z); im=Image.new('RGB',(1620,120+1920),'#0c0f14'); d=ImageDraw.Draw(im); ink='#0a0626'
for i,n in enumerate(('FACE','TROIS QUARTS','PROFIL')): d.text((270+540*i,60),n,font=F(54),fill='#fff',anchor='mm')
for j,l in enumerate('ABC'):
    for i,v in enumerate(('face','34','profil')): im.paste(Image.open('%s/%s_%s.png'%(D,l,v)),(540*i,120+640*j))
for j in range(3): d.rectangle([0,117+640*j,1620,123+640*j],fill=ink)
for i in(1,2): d.rectangle([540*i-3,120,540*i+3,2040],fill=ink)
for j,l in enumerate('ABC'): d.text((30,120+640*j+75),l,font=F(110),fill='#ffd84d',anchor='lm',stroke_width=8,stroke_fill=ink)
im.save(S,quality=95,subsampling=0)
