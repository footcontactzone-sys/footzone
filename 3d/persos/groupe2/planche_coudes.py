"""Les 12 persos, bras plié à fond : python3 planche_coudes.py calcul cle[,cle…] ; python3 planche_coudes.py planche -> coudes.jpg"""
import sys; from voir2 import *; D='/tmp/cd/'; os.makedirs(D,exist_ok=True); N=dict(mehdi='MEHDI',rayan='RAYAN',ancien="L'ANCIEN",yanis='YANIS',karim='KARIM',theo='THÉO',ines='INÈS',enzo='ENZO',kevin='KÉVIN',lucas='LUCAS',moussa='MOUSSA',jordan='JORDAN')
if sys.argv[1]=='calcul':
    import finition
    for c in sys.argv[2].split(','):
        s=scene(10); p=perso(c); st=style(seuils={1:encre(c)},doux=(1,) if c=='ines' else ()); k=getattr(p,'k',1.); p.pose(dict(p.c.get('pose0',{}),loc=(0,0,0),yaw=.55,face=p.expr('neutre'),handr=(1.0,-1.35,.05),elbr=(1,.3,-.8),mainr='poing')); s.camera((.95*k,-14*k,7.9*k),(.95*k,0,7.75*k),44); s.lights((0,0,8*k),(0,1),.7); T='/tmp/cd_.exr'; cc=s.render(T,540,960,(0,1,.2,.8)); cc.update(focus=14*k,petit=.4); im=finition.styler(st,T,cc) if c=='ines' else st.cl(st.grade(st.load(T),cc,3)); cv2.imwrite(D+c+'.png',np.uint8(im*255)[480:1440,60:1020,::-1]); print(c,flush=True)
else:
    from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(ICI2+'/../../../polices/Anton-Regular.ttf',z); W=4*500+18; im=Image.new('RGB',(W,110+3*506),'#0b0e14'); d=ImageDraw.Draw(im); d.text((W/2,54),'COUDES, BRAS PLIÉ : LES 12 PERSOS',font=F(60),fill='#fff',anchor='mm')
    for i,(c,t) in enumerate(N.items()): x,y=(i%4)*506,110+(i//4)*506; im.paste(Image.open(D+c+'.png').convert('RGB').resize((500,500),Image.LANCZOS),(x,y)); d.text((x+250,y+468),t,font=F(38),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
    im.save(ICI2+'/coudes.jpg',quality=93,subsampling=0)
