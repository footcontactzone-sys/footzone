import sys; sys.path[:0]=['/home/claude/footzone/3d']
import cv2,numpy as np; A=lambda *v:np.array(v,float); from post import load
src=open('/home/claude/footzone/3d/scenes/recruteur1.py').read(); exec(src[src.index('def poils_nets'):src.index('def infos(n,p,f)')])
q,x,y,w=sys.argv[1],*map(int,sys.argv[2:5]); a=np.load('/tmp/r1/avant_%s.npz'%q); im=a['im'].astype(np.float32)/255; H,L=im.shape[:2]
im=poils_nets(im,load('/tmp/r1/%s.exr'%q),L,H,dict(cam=a['cam'],lens=float(a['lens'])),a['HD']); im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA); c=im[y:y+w,x:x+w]; b=cv2.imread('/home/claude/footzone/3d/persos/groupe5/recruteur.jpg')[250:640,480:870]
cv2.imwrite('/tmp/a.png',np.hstack([cv2.resize(np.uint8(np.clip(c,0,1)*255)[...,::-1],(800,800),interpolation=3),cv2.resize(b,(800,800))]))
