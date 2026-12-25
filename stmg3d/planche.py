"""planche du brouillon : python3 planche.py DOSSIER_IMAGES SORTIE.jpg"""
import sys,textwrap; from PIL import Image,ImageDraw,ImageFont; import os; I=os.path.dirname(os.path.abspath(__file__)); F=lambda s:ImageFont.truetype(I+'/../3d/polices/Anton-Regular.ttf',s)
P=[('1. LE GROUPE EST MORT, PUIS RÉVEILLÉ',(0,3.2,4.4)),('2. LE GARS EN GÉNÉRAL',(6.2,7.2,8.8,9.8)),('3. LE STMG',(11.0,12.2,13.5)),("4. LA VRAIE APPLI",(14.4,15.7,17.2)),('5. LA FIN ET LA COUVERTURE',(18.4,20.6))]
W=1440; g=18; w=(W-g*5)//4; h=w*16//9; H=sum(96+h+g for _ in P)+30; im=Image.new('RGB',(W,H),'#0b0e14'); d=ImageDraw.Draw(im); y=20
for t,L in P:
    d.text((g+4,y+44),t,font=F(54),fill='#facc15',anchor='lm'); y+=96
    for i,q in enumerate(L): im.paste(Image.open('%s/s_%05.2f.jpg'%(sys.argv[1],q)).resize((w,h),Image.LANCZOS),(g+i*(w+g),y))
    y+=h+g
im.save(sys.argv[2],quality=92,subsampling=0); print(im.size)
