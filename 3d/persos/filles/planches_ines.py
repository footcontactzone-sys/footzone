"""python3 planches_ines.py DOSSIER_INES DOSSIER_YEUX TRIO.jpg : les trois planches à montrer"""
import sys,os; from PIL import Image,ImageDraw,ImageFont
D,Y,T=sys.argv[1:4]; ici=os.path.dirname(os.path.abspath(__file__)); F=lambda z:ImageFont.truetype(ici+'/../../polices/Anton-Regular.ttf',z); ink='#0a0626'; O=lambda p:Image.open(p)
def base(w,h,t): im=Image.new('RGB',(w,h),'#0c0f14'); d=ImageDraw.Draw(im); d.text((w/2,56),t,font=F(60),fill='#fff',anchor='mm'); return im,d
def lab(d,t,x,y,z=42,c='#ffd84d'): d.text((x,y),t,font=F(z),fill=c,anchor='mm',stroke_width=5,stroke_fill=ink)
im,d=base(1620,110+1280,'INÈS LA SNIPER')
for j,r in enumerate(((('neutre_face','FACE'),('neutre_34','TROIS QUARTS'),('neutre_profil','PROFIL')),(('determinee_ex','DÉTERMINÉE'),('contente_ex','CONTENTE'),('enervee_ex','ÉNERVÉE')))):
    for i,(f,n) in enumerate(r): im.paste(O('%s/%s.png'%(D,f)),(540*i,110+640*j))
    for i in(1,2): d.rectangle([540*i-3,110+640*j,540*i+3,750+640*j],fill=ink)
    d.rectangle([0,107+640*j,1620,113+640*j],fill=ink)
    for i,(f,n) in enumerate(r): lab(d,n,270+540*i,110+640*j+602)
im.save(ici+'/ines_corrigee.jpg',quality=95,subsampling=0)
im,d=base(1620,110+2560,'TEST : LES YEUX D’INÈS SUR MEHDI ET RAYAN')
for j,(c,n,t) in enumerate((('mehdi','actuel','MEHDI · YEUX ACTUELS'),('mehdi','test','MEHDI · TEST'),('rayan','actuel','RAYAN · YEUX ACTUELS'),('rayan','test','RAYAN · TEST'))):
    for i,v in enumerate(('face','34','profil')): im.paste(O('%s/%s_%s_%s.png'%(Y,c,n,v)),(540*i,110+640*j))
    for i in(1,2): d.rectangle([540*i-3,110+640*j,540*i+3,750+640*j],fill=ink)
    d.rectangle([0,107+640*j,1620,113+640*j],fill=ink); d.text((24,110+640*j+44),t,font=F(46),fill='#ffd84d' if n=='test' else '#fff',anchor='lm',stroke_width=6,stroke_fill=ink)
im.save(ici+'/test_yeux_garcons.jpg',quality=94,subsampling=0); O(T).save(ici+'/ines_mehdi_rayan.jpg',quality=95)
