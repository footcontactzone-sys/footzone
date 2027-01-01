import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']; from voir2 import *
import persos_base as PB
R=[]
for cle in sys.argv[2].split(','):
    s=scene(6); p=perso(cle); st=style(seuils={1:encre(cle)}); L=[]
    for av in(1,0):
        f=PB.Char.coudes
        if av: PB.Char.coudes=lambda s,q,v,out,Mx,b:out
        for hd,el in(((.35,-.75,-.55),(1,.1,-1)),((1.0,-1.4,.1),(1,.3,-.8))):
            P=dict(handr=hd,elbr=el,mainr='poing'); im=vue(s,p,st,'pied',P=dict(P,yaw=.9),larg=810); L.append(cv2.resize(im[430:1010,250:830],(480,480),interpolation=3))
        PB.Char.coudes=f
    R.append(np.hstack(L))
cv2.imwrite(sys.argv[1],np.vstack(R)); print('ok')
