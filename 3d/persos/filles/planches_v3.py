"""python3 planches_v3.py DOSSIER_INES DOSSIER_GARCONS GROUPE.jpg"""
import sys,os; from PIL import Image,ImageDraw,ImageFont
D,G,T=sys.argv[1:4]; ici=os.path.dirname(os.path.abspath(__file__)); F=lambda z:ImageFont.truetype(ici+'/../../polices/Anton-Regular.ttf',z); ink='#0a0626'
def planche(S,titre,lignes,n):
    im=Image.new('RGB',(540*n,110+640*len(lignes)),'#0c0f14'); d=ImageDraw.Draw(im); d.text((270*n,56),titre,font=F(60),fill='#fff',anchor='mm')
    for j,(nom,L) in enumerate(lignes):
        for i,(f,t) in enumerate(L): im.paste(Image.open(f),(540*i,110+640*j))
        for i in range(1,n): d.rectangle([540*i-3,110+640*j,540*i+3,750+640*j],fill=ink)
        d.rectangle([0,107+640*j,540*n,113+640*j],fill=ink)
        for i,(f,t) in enumerate(L): d.text((270+540*i,110+640*j+602),t,font=F(42),fill='#ffd84d',anchor='mm',stroke_width=5,stroke_fill=ink)
        if nom: d.text((22,110+640*j+46),nom,font=F(52),fill='#fff',anchor='lm',stroke_width=6,stroke_fill=ink)
    im.save(ici+'/'+S,quality=94,subsampling=0)
v=lambda k:('%s/neutre_%s.png'%(D,k),dict(face='FACE',profil='PROFIL',dos='DOS').get(k,'TROIS QUARTS')); planche('v3_ines_cheveux.jpg','INÈS : NOUVELLE QUEUE-DE-CHEVAL',[('',[v('face'),v('34')]),('',[v('profil'),v('dos')])],2)
N=dict(mehdi='MEHDI',rayan='RAYAN',ancien="L'ANCIEN",yanis='YANIS',karim='KARIM',theo='THÉO'); g=lambda c:(N[c],[('%s/%s_%s.png'%(G,c,k),t) for k,t in(('face','FACE'),('profil','PROFIL'),('colere','ÉNERVÉ'),('surprise','SURPRIS'))])
planche('v3_yeux_1.jpg','NOUVEAUX YEUX (1/2)',[g(c) for c in('mehdi','rayan','ancien')],4); planche('v3_yeux_2.jpg','NOUVEAUX YEUX (2/2)',[g(c) for c in('yanis','karim','theo')],4); Image.open(T).save(ici+'/v3_groupe.jpg',quality=94)
