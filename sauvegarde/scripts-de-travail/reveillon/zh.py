from PIL import Image
D='/tmp/rv/st/'
def c(n,b,s=900): 
    i=Image.open(D+n+'.jpg').convert('RGB'); k=i.width/1080; return i.crop([int(q*k) for q in b]).resize((s,s),Image.LANCZOS)
W=Image.new('RGB',(2700,900))
for i,(n,b) in enumerate([('C1',(0,700,1080,1780)),('C1',(180,800,780,1400)),('F',(0,600,660,1260))]): W.paste(c(n,b),(900*(i%3),900*(i//3)))
W.save('/tmp/rv/z.jpg',quality=90)
