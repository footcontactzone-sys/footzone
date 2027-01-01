from PIL import Image
D='/tmp/rv/st/'
def c(n,b,s=900): 
    i=Image.open(D+n+'.jpg').convert('RGB'); k=i.width/1080; return i.crop([int(q*k) for q in b]).resize((s,s),Image.LANCZOS)
W=Image.new('RGB',(2700,900))
for i,(n,b) in enumerate([('B',(0,840,1080,1920)),('B',(680,960,1080,1360)),('F',(640,740,1080,1180))]): W.paste(c(n,b),(900*(i%3),900*(i//3)))
W.save('/tmp/rv/z.jpg',quality=90)
