"""planches avant / après : python3 avant_apres.py DOSSIER SORTIE clé…"""
import sys,os; from PIL import Image,ImageDraw,ImageFont
D,S=sys.argv[1:3]; F=lambda z:ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../../polices/Anton-Regular.ttf',z); N=dict(ancien="L'ANCIEN",yanis='YANIS',ines='INÈS',karim='KARIM',theo='THÉO',mehdi='MEHDI · NOUVEAUX YEUX',rayan='RAYAN · NOUVEAUX YEUX')
for c in sys.argv[3:]:
    im=Image.new('RGB',(1080,110+1920),'#0c0f14'); d=ImageDraw.Draw(im); d.text((540,55),N[c],font=F(62),fill='#ffffff',anchor='mm')
    for j,v in enumerate(('face','34','profil')):
        for i,a in enumerate(('avant','apres')): im.paste(Image.open('%s/%s_%s_%s.png'%(D,a,c,v)),(540*i,110+640*j))
        d.rectangle([0,107+640*j,1080,113+640*j],fill='#0a0626')
    d.rectangle([537,110,543,2030],fill='#0a0626')
    for i,(t,q) in enumerate((('AVANT','#ffffff'),('APRÈS','#ffd84d'))): d.text((28+540*i,152),t,font=F(50),fill=q,anchor='lm',stroke_width=6,stroke_fill='#0a0626')
    im.save('%s/visage_%s.jpg'%(S,c),quality=94,subsampling=0)
