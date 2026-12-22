"""Planche d'un perso : python3 planche.py cle [SORTIE.jpg] [largeur de calcul]. Face, trois quarts, profil, dos, en pied (face, dos), une expression."""
import sys,math; from moteur import *; import cv2,expressions,poses
from PIL import Image,ImageDraw,ImageFont
cle=sys.argv[1]; c=fiche(cle); sortie=sys.argv[2] if len(sys.argv)>2 else os.path.join(ICI,cle,'planche.jpg'); w=int(sys.argv[3]) if len(sys.argv)>3 else 720; h=w*16//9; s=scene(16); p=Perso(c,1); k=p.k; st=style(seuils={1:seuil(c)}); T='/tmp/pl%d.exr'%os.getpid(); rep={q:c[q+'_repos'] for q in('mainl','mainr') if q+'_repos' in c}
def vue(P,cam,to,lens,b,f,petit,lum): p.pose({**dict(loc=(0,0,0),face={}),**rep,**P}); s.camera(cam,to,lens); s.lights(*lum); cc=s.render(T,w,h,b); cc.update(focus=f,petit=petit); return np.uint8(st.cl(st.grade(st.load(T),cc,3))*255)
V=[('FACE',0),('TROIS QUARTS',-.78),('PROFIL',-math.pi/2),('DOS',math.pi)]; HT=110; O=np.zeros((HT+1280+1010,1080,3),np.uint8); O[:]=(12,15,20)
for i,(n,y) in enumerate(V): im=vue(dict(yaw=y),(0,-7.6*k,9.40*k),(0,0,9.46*k),27*c.get('cadre',1.),(.23,.77,.31,.69),7.6*k,0.,((0,0,9*k),(0,1),.62)); O[HT+640*(i//2):HT+640*(i//2)+640,540*(i%2):540*(i%2)+540]=im[640:1280,270:810]
y0=HT+1280
for i,y in enumerate((-.25,math.pi)):
    im=vue(dict(yaw=y,handl=(-.60,-.12,-3.08),handr=(.60,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22)),(0,-31,5.1),(0,0,5.1),39,(.27,.73,.02,.90),31,1.,((0,0,6),(0,1),.8)); q=im[280:1720,303:777]; O[y0:y0+1010,332*i:332*i+332]=cv2.resize(q,(332,1010),interpolation=cv2.INTER_AREA)
im=vue(dict(poses.EXPR_[cle],face=expressions.E[c['expression']]),(0,-9.6*k,9.0*k),(0,0,8.65*k),30,(.10,.90,.12,.88),9.6*k,.3,((0,0,9*k),(0,1),.62)); q=im[1920//2-592:1920//2+592,540-244:540+244] if 0 else im[380:1512,540-233:540+233]; O[y0:y0+1010,664:1080]=cv2.resize(q,(416,1010),interpolation=cv2.INTER_AREA)
ink=(10,6,38)
for y in(HT,HT+640,y0): O[y-3:y+3]=ink
O[HT:y0,537:543]=ink; O[y0:,329:335]=ink; O[y0:,661:667]=ink
im=Image.fromarray(O); d=ImageDraw.Draw(im); F=lambda z:ImageFont.truetype(D3+'/polices/Anton-Regular.ttf',z); d.text((28,55),c['nom'].upper(),font=F(56),fill='#ffffff',anchor='lm'); d.text((1052,55),('%d ANS · %.2f M'%(c['age'],c['taille'])).replace('.',','),font=F(40),fill='#22c55e',anchor='rm')
L=lambda t,x,y,z=38:d.text((x,y),t,font=F(z),fill='#ffd84d',anchor='mm',stroke_width=5,stroke_fill=ink)
for i,(n,_) in enumerate(V): L(n,270+540*(i%2),HT+606+640*(i//2))
L('EN PIED',166,y0+980,30); L('DE DOS',498,y0+980,30); L('EXPRESSION',872,y0+980,30); im.save(sortie,quality=94,subsampling=0); print('ok',cle)
