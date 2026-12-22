"""Les 5 tenues du groupe 1 sur une image, de face et de dos : python3 tenues_image.py SORTIE.jpg [largeur de calcul]"""
import sys,math; from moteur import *; import cv2,expressions; from PIL import Image,ImageDraw,ImageFont
W_,H_=1620,1060; w=int(sys.argv[2]) if len(sys.argv)>2 else 1100; h=w*H_//W_; s=scene(18); L={}
ORDRE=dict(theo=(-7.05,'stress'),yanis=(-3.35,'malin'),ines=(.05,'determinee'),ancien=(3.55,'sourire'),karim=(7.25,'colere'))
for i,cle in enumerate(ORDRE):
    c=fiche(cle); c['accessoires']=[(*a[:3],.024) if a[0]=='lunettes' else a for a in c['accessoires']]; L[cle]=(Perso(c,i+1),c)
st=style(W_,H_,{i+1:seuil(L[c][1]) for i,c in enumerate(ORDRE)}); O=[]
P=dict(theo=dict(mainl='poing',handl=(-.70,-.25,-3.02),handr=(.58,-.15,-3.06)),yanis=dict(hip=(.08,0,-.05),chest=(-.03,-.02,-.03),head=(-.05,.05,-.05),footl=(-.66,-.2,0,0,-.30)),ines=dict(handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4)),ancien=dict(chest=(-.03,0,.03),head=(-.03,-.04,.05),footl=(-.70,.06,0,0,-.25),footr=(.70,.06,0,0,.25)),karim=dict(head=(.05,0,-.04),chest=(.02,0,0)))
for dos in(0,1):
    for i,(cle,(x,ex)) in enumerate(ORDRE.items()):
        p=L[cle][0]; q=P[cle] if not dos else {k:v for k,v in P[cle].items() if k.startswith('main') or(cle=='theo' and k.startswith('hand'))}
        p.pose({**dict(loc=(-x if dos and 0 else x,0,0),yaw=(math.pi if dos else -.02*x),handl=(-.58,-.12,-3.08),handr=(.58,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22),face=expressions.E[ex]),**q})
    s.ball((-1.55,-1.3,.64) if not dos else (0,-900,0),(.5,0,.4)); s.camera((0,-34,6.2),(0,0,5.25),63); s.lights((0,0,6),(0,1),1.05); s.key.data.size=9; T='/tmp/ti%d.exr'%os.getpid(); cc=s.render(T,w,h); cc.update(focus=34,petit=1.); O.append(np.uint8(st.cl(st.grade(st.load(T),cc,3))*255))
im=Image.fromarray(np.vstack(O)); d=ImageDraw.Draw(im); F=ImageFont.truetype(D3+'/polices/Anton-Regular.ttf',54); d.rectangle([0,H_-4,W_,H_+4],fill='#0a0626')
for y,t in((48,'DE FACE'),(H_+48,'DE DOS')): d.text((30,y),t,font=F,fill='#ffd84d',anchor='lm',stroke_width=6,stroke_fill='#0a0626')
im.save(sys.argv[1],quality=95,subsampling=0); print('ok')
