"""Inès entre Mehdi et Rayan (versions validées, inchangées) : python3 trio.py SORTIE.jpg [largeur]"""
import sys; from visage import *; import ines,finition,expressions,cv2,persos as P0
W_,H_=1620,1350; w=int(sys.argv[2]) if len(sys.argv)>2 else 1080; s=scene(18); m=B.Char(dict(P0.MEHDI)); r=B.Char(dict(P0.RAYAN)); i=Perso(ines.config('determinee'),3)
b=dict(handl=(-.55,-.12,-3.08),handr=(.55,-.12,-3.08))
m.pose({**b,**dict(loc=(-2.15,.30,0),yaw=.20,chest=(-.02,.02,.02),head=(-.03,.03,-.06),face=expressions.E['malin'])}); r.pose({**b,**dict(loc=(2.2,.30,0),yaw=-.18,head=(.02,-.02,.05),chest=(0,-.02,0),face=expressions.E['concentration'])}); i.pose({**b,**dict(loc=(.02,-.70,0),yaw=.0,head=(.02,.03,.04),handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4))})
s.camera((0,-20,8.75),(0,0,8.45),92); s.lights((0,0,8.6),(0,1),.80); s.key.data.size=8; T='/tmp/tr%d.exr'%os.getpid(); cc=s.render(T,w,w*H_//W_); cc.update(focus=20,petit=.15); st=style(W_,H_,{1:.085,2:.026,3:1.},doux=(3,)); cv2.imwrite(sys.argv[1],np.uint8(finition.styler(st,T,cc,(3,),3.6,True)*255)[...,::-1],[1,95]); print('ok')
