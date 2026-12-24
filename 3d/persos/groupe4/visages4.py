"""Les 5 visages du groupe 4 (face + profil), style normal : encrage moyen, trait -50 %.   python3 visages4.py calcul [cles…]   puis   python3 visages4.py planche [cles…]"""
import sys,os; I4=os.path.dirname(os.path.abspath(__file__)); D='/tmp/g4/'; os.makedirs(D,exist_ok=True); N=(('wei','WEI','neutre'),('mathis','MATHIS','neutre'),('hugo','HUGO','neutre'),('bilal','BILAL','neutre'),('ravi','RAVI',dict(bi=.02,bo=.01,ba=.25,lu=.16,ll=.24,mw=.262,mo=.120,ol=1.30,teeth=1,cl=.070,cr=.074,grin=.5,jaw=.22,nas=.3))); AR=sys.argv[1:]; ECH=int(os.environ.get('ECH','9')); LG=int(os.environ.get('LG','1080'))
if AR[0]=='calcul':
    sys.path[:0]=[I4+'/../groupe3',I4+'/../groupe2',I4+'/../..',I4+'/../filles']
    from voir3 import *; import encrage; s=scene(ECH); s.ball((0,-900,0))
    for c,_,ex in N:
        if AR[1:] and c not in AR[1:]: continue
        p=perso(c); st=style3(c); k=p.k; O=[]; f=dict(p.expr('neutre'),**ex) if isinstance(ex,dict) else p.expr(ex)
        for w in('face','profil'):
            p.pose(dict(loc=(0,0,0),yaw=Y[w],face=f)); s.camera((0,-7.6*k,9.40*k),(0,0,9.40*k),27); s.lights((0,0,9*k),(0,1),.62); T='/tmp/v4.exr'; cc=s.render(T,LG,LG*16//9,(.13,.87,.25,.72)); cc.update(focus=7.6*k,petit=0.,recul=7.6*k,encrage=dict(scene='nuit'),persos=[encrage.infos(p,f)]); im=np.uint8(np.clip(st.grade(st.load(T),cc,3),0,1)*255)[...,::-1]; z=im.shape[1]/1080; O.append(im[int(545*z):int(1335*z),int(150*z):int(930*z)])
        cv2.imwrite(D+c+'.png',np.hstack(O)); [setattr(o,'hide_render',True) for o in p.tout()]; print(c,flush=True)
else:
    from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(I4+'/../../polices/Anton-Regular.ttf',z); w,h=720,729; N=[q for q in N if not AR[1:] or q[0] in AR[1:]]; im=Image.new('RGB',(2*w+60,150+len(N)*(h+20)),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,75),'GROUPE 4 : LES %d VISAGES'%len(N) if len(N)==5 else 'GROUPE 4 : LES %d COIFFURES'%len(N),font=F(80),fill='#fff',anchor='mm')
    for j,(c,n,_) in enumerate(N):
        q=Image.open(D+c+'.png').convert('RGB').resize((2*w,h),Image.LANCZOS); y=150+j*(h+20); [im.paste(q.crop((i*w,0,(i+1)*w,h)),(20+i*(w+20),y)) for i in(0,1)]; d.text((44,y+h-22),n,font=F(64),fill='#ffd84a',stroke_width=7,stroke_fill='#0b0e14',anchor='ls')
    im.save(I4+('/visages4.jpg' if len(N)==5 else '/coiffures4.jpg'),quality=93,subsampling=0)
