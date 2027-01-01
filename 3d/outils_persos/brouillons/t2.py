import sys; sys.path.insert(0,'/home/claude/footzone/3d/persos/filles'); from garcons import *; import finition,cv2
cle,out=sys.argv[1:3]; s=scene(10); p=perso(cle); st=style(seuils={1:encre(cle)},doux=(1,) if cle=='ines' else ()); O=[]; k=getattr(p,'k',1.); X=p.expr
def im(E,y=0):
    p.pose(dict(loc=(0,0,0),yaw=y,face=E)); s.camera((0,-7.6*k,9.4*k),(0,0,9.46*k),27); s.lights((0,0,9*k),(0,1),.60); T='/tmp/t2%s.exr'%cle; c=s.render(T,540,960,(.23,.77,.31,.69)); c.update(focus=7.6*k,petit=0.); O.append(np.uint8((finition.styler(st,T,c) if cle=='ines' else st.cl(st.grade(st.load(T),c,3)))*255)[640:1280,270:810,::-1])
L=[X('neutre'),dict(X('neutre'),clin=.5),dict(X('neutre'),clin=1),dict(X('neutre'),gx=-1),dict(X('neutre'),gx=1),X('enerve'),X('surprise'),X('content'),X('decu')]
for E in L: im(E)
for E in(L[0],L[2],L[5]): im(E,-.66)
cv2.imwrite(out,np.vstack([np.hstack(O[i:i+4]) for i in range(0,12,4)])); print('fait')
