"""Les 7 persos avec les nouveaux yeux : python3 groupe7.py SORTIE.jpg [largeur]"""
import sys; from garcons import *; import ines,finition,poses,cv2
W_,H_=2000,1360; w=int(sys.argv[2]) if len(sys.argv)>2 else 1400; s=scene(18); s.S.cycles.samples=16; E=expressions.E
b=dict(handl=(-.58,-.12,-3.08),handr=(.58,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22))
Q=dict(theo=((-6.1,2.2,0),'stress',E['stress'],dict(yaw=.20,mainl='poing',handl=(-.70,-.25,-3.0),head=(.02,.05,-.05))),ancien=((-2.15,2.6,0),'joie',E['joie'],dict(yaw=.06,head=(-.05,-.05,.04))),rayan=((2.2,2.6,0),'concentration',E['concentration'],dict(yaw=-.06,head=(.03,.02,0))),karim=((6.2,2.2,0),'colere',ENERVE,dict(yaw=-.22,head=(.05,-.02,.05))),
    mehdi=((-3.95,-3.2,0),'malin',E['malin'],dict(yaw=.12,chest=(-.03,.03,-.04),head=(-.04,.04,-.05))),ines=((.0,-3.6,0),None,None,dict(yaw=.0,head=(-.03,.04,.02),handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4))),yanis=((3.95,-3.2,0),'surprise',SURPRIS,dict(yaw=-.14,head=(-.03,-.04,.05)))); L={}
for i,(cle,(loc,e,f,k)) in enumerate(Q.items()): p=Perso(ines.config('contente'),i+1) if cle=='ines' else perso(cle,i+1); p.pose({**b,**k,'loc':loc,'face':p.expr('contente') if cle=='ines' else (f or {})}); L[cle]=i+1
s.ball((0,-900,0)); s.camera((0,-33,14.5),(0,0,7.0),63); s.lights((0,-1,8),(0,1),1.25); s.key.data.size=8; T='/tmp/g7%d.exr'%os.getpid(); cc=s.render(T,w,w*H_//W_); cc.update(focus=33,petit=.55)
g=L['ines']; st=style(W_,H_,{**{L[c]:encre(c) for c in L if c!='ines'},g:1.},doux=(g,)); cv2.imwrite(sys.argv[1],np.uint8(finition.styler(st,T,cc,(g,),3.,True)*255)[190:,:,::-1],[1,95]); print('ok')
