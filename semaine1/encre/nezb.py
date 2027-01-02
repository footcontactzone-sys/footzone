from PIL import Image,ImageDraw,ImageFont
T='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; s=500; o=Image.open('/tmp/studio/semaine1/encre/nez-avant-apres.jpg').convert('RGB')
P=[('a_vu_016',(330,520,750,940),"L'ARBITRE : long, avec une petite bosse"),('z_enzo_034',(270,800,690,1220),'ENZO : petit, un peu relevé'),('m_score_036',(330,450,810,930),'MOUSSA : large, bout rond'),('k_score_016',(300,500,780,980),'KARIM : fort, droit')]
im=Image.new('RGB',(1080,110+4*(s+76)),(12,16,14)); d=ImageDraw.Draw(im); f=ImageFont.truetype(T,46); g=ImageFont.truetype(T,30)
d.text((277,56),'CE MATIN',font=f,fill=(255,255,255),anchor='mm'); d.text((803,56),'MAINTENANT',font=f,fill=(57,230,120),anchor='mm')
for k,(n,b,t) in enumerate(P):
    y=110+k*(s+76); im.paste(o.crop((553,110+k*526,1053,610+k*526)),(27,y)); im.paste(Image.open('/tmp/dr/h/%s.jpg'%n).convert('RGB').crop(b).resize((s,s),Image.LANCZOS),(553,y)); d.text((540,y+s+34),t,font=g,fill=(255,255,255),anchor='mm')
im.save('/home/claude/envoi/tribunal/nez-essai-2.jpg',quality=94)
