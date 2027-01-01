import sys; sys.path.insert(0,'/home/claude/footzone/3d'); import post,cv2,numpy as np,glob,os
F=sorted(glob.glob('/tmp/v2_*.exr'),key=os.path.getmtime)[-2]; p=post.load(F); print(F,p['Depth'].shape)
# point a (849,1628-1288) dans l'apercu (x1.11) -> planche -> vue
H,W=p['Depth'].shape; bx=(849*1.11-760); by=(1628-1288)*1.11+90; X=int((bx+180)/1080*W); Y=int((by+540)/1920*H); print(X,Y); s=np.s_[Y-16:Y+17:3,X-20:X+21:3]; print(np.round(p['Object Index'][s]).astype(int)); print(np.round(p['Depth'][s],2)); print(np.round(p['Diffuse Color'][s].sum(-1),2))
