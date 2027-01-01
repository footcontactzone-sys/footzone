import sys; from PIL import Image,ImageDraw
out,h=sys.argv[1],int(sys.argv[2]); L=sys.argv[3:]; w=h*9//16; n=len(L); c=min(n,5); r=-(-n//c); W=Image.new('RGB',(c*(w+6),r*(h+6)))
for i,f in enumerate(L): W.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),((i%c)*(w+6),(i//c)*(h+6)))
W.save(out,quality=88)
