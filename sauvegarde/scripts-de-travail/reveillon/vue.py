from PIL import Image,ImageDraw
W=Image.new('RGB',(5*620,1102)); 
for i in range(5):
    a=Image.open(f'/tmp/rv/carv/p{i+1}.png').convert('RGB'); d=ImageDraw.Draw(a,'RGBA')
    for y in (1010,1190,1370,1550,1720): d.ellipse((955,y-55,1065,y+55),outline=(255,255,255,150),width=5)      # boutons TikTok
    d.rectangle((30,1590,930,1900),outline=(255,255,255,150),width=5)                                        # titre et description
    W.paste(a.resize((620,1102),Image.LANCZOS),(620*i,0))
W.save('/tmp/rv/v.jpg',quality=92)
