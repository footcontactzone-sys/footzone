# apercu rapide : perso recruteur seul, main/carnet, cadre serre
import sys; sys.argv=['x','carnet','/tmp/x.jpg','0']; sys.path[:0]=['/home/claude/footzone/3d/scenes']
exec(open('/home/claude/footzone/3d/scenes/recruteur1.py').read().split("if __name__=='__main__' and")[0].replace('__file__',"'/home/claude/footzone/3d/scenes/recruteur1.py'"))
import cv2
s=scene(6); O=[]; G={}
P=dict(yaw=1.0,hipr=(0,.03,0),chest=(.08,-.02,.06),head=(.12,.04,.10),footl=(-.55,.05,0,0,-.30),footr=(.60,-.25,0,0,.36))
met(s,O,G,'recruteur',1,P,dict(R_().LOUCHE,teeth=0,mo=0.,ol=1.),-1.30,-15.5,prep=ecrit); VC.verifie(G)
s.lights((1,-14,7),(0,1),.9); s.camera((1.6,-34.,10.2),(1.5,4.,4.75),28); L,H=1080,1920
r=s.S.render; r.resolution_x,r.resolution_y=L*2,H*2; r.use_border=r.use_crop_to_border=True; x0,y0,x1,y1=0,900,560,1300
r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/L,x1/L,1-y1/H,1-y0/H; r.filepath='/tmp/ap.exr'; bpy.ops.render.render(write_still=True)
import importlib; from post import load
p=load('/tmp/ap.exr'); im=np.clip(p['Combined'][...,:3],0,1)**.45; i=np.round(p['Object Index']); e=(cv2.morphologyEx(i.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0); im[e]=0; cv2.imwrite('/tmp/ap.png',np.uint8(im*255)[...,::-1])
