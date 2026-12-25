"""Les 6 visages du groupe 5, seconds rôles (face + trois quarts, une expression chacun), style normal : encrage moyen, trait -50 %.   python3 visages5.py calcul [cles…]   puis   python3 visages5.py planche [cles…]"""
import sys,os; I4=os.path.dirname(os.path.abspath(__file__)); D='/tmp/g5/'; os.makedirs(D,exist_ok=True); N=(('daronne','LA DARONNE','JUGE'),('daron','LE DARON','AIE'),('petit_frere','LE PETIT FRÈRE','DEFI'),('recruteur','LE FAUX RECRUTEUR','LOUCHE'),('arbitre',"L'ARBITRE",'SERIEUX'),('gerant','LE GÉRANT DU SNACK','TRANQUILLE')); AR=sys.argv[1:]; ECH=int(os.environ.get('ECH','9')); LG=int(os.environ.get('LG','1080'))
if AR[0]=='calcul':
    sys.path[:0]=[I4+'/../groupe3',I4+'/../groupe2',I4+'/../..',I4+'/../filles',I4+'/../groupe4']
    from voir3 import *; import encrage; s=scene(ECH); s.ball((0,-900,0))
    for c,_,ex in N:
        if AR[1:] and c not in AR[1:]: continue
        p=perso(c); import commun5; st=commun5.style_propre(style3(c)); k=p.k; O=[]; import importlib; f=p.expr(getattr(importlib.import_module(c),ex))
        for w in('face','q'):
            p.pose(dict(loc=(0,0,0),yaw=Y[w],face=f)); s.camera((0,-7.6*k,9.40*k),(0,0,9.40*k),27); s.lights((0,0,9*k),(0,1),.62); T='/tmp/v5.exr'; cc=s.render(T,LG,LG*16//9,(.13,.87,.25,.72)); cc.update(focus=7.6*k,petit=0.,recul=7.6*k,encrage=dict(scene='nuit',peau='simple'),persos=[encrage.infos(p,f)]); im=np.uint8(np.clip(st.grade(st.load(T),cc,3),0,1)*255)[...,::-1]; z=im.shape[1]/1080; O.append(im[int(545*z):int(1335*z),int(150*z):int(930*z)])
        cv2.imwrite(D+c+'.png',np.hstack(O)); [setattr(o,'hide_render',True) for o in p.tout()]; print(c,flush=True)
else:
    from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(I4+'/../../polices/Anton-Regular.ttf',z); w,h=540,547; im=Image.new('RGB',(2*w+50,130+len(N)*(h+16)),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,65),'SECONDS RÔLES : VISAGES RETOUCHÉS (BROUILLON)',font=F(50),fill='#fff',anchor='mm')
    N=sorted(N,key=lambda q:q[0] in('daron','arbitre'))                            # les 4 retouches d'abord
    for j,(c,n,_) in enumerate(N):
        q=Image.open(D+c+'.png').convert('RGB').resize((2*w,h),Image.LANCZOS); y=130+j*(h+16); [im.paste(q.crop((i*w,0,(i+1)*w,h)),(17+i*(w+16),y)) for i in(0,1)]; n=n+(' (PEAU NETTOYÉE)' if c in('daron','arbitre') else ''); d.text((36,y+h-16),n,font=F(44),fill='#ffd84a',stroke_width=5,stroke_fill='#0b0e14',anchor='ls')
    im.save(I4+'/visages5_brouillon.jpg',quality=93,subsampling=0)
