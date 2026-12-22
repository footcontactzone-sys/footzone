"""Photo du groupe 1 avec Mehdi et Rayan (versions validées, inchangées) : python3 groupe.py SORTIE.jpg [largeur de calcul]"""
import sys,math; from moteur import *; import cv2,expressions,poses; import persos as P0
w=int(sys.argv[2]) if len(sys.argv)>2 else 1080; h=w*5//4; s=scene(18); L={}
s.S.cycles.samples=16
for c,i in((P0.MEHDI,1),(P0.RAYAN,2)): L[c['name']]=(P0.Char(dict(c)),1.,c)
for i,cle in enumerate(GROUPES[0]): c=fiche(cle); c['accessoires']=[(a[0],*a[1:3],.036) if a[0]=='lunettes' else a for a in c['accessoires']]; L[cle]=(Perso(c,i+3),c['taille']/1.8,c)
for cle,(p,k,c) in L.items(): p.pose(dict(poses.GROUPE[cle],face=expressions.E[poses.FACES[cle]]))
# le ballon : coincé sous le bras de Karim, contre sa hanche
K=L['karim'][0]; W=K.world; S=np.array(K.HD); b=np.array(P0.Vector(poses.GROUPE['karim']['loc'])); a_=poses.GROUPE['karim']['yaw']; k=L['karim'][1]
off=np.array([1.56,-.20,5.92])*k; R=np.array([[math.cos(a_),-math.sin(a_),0],[math.sin(a_),math.cos(a_),0],[0,0,1]]); s.ball(b+R@off,(.5,0,.4))
cam=np.array([0,-37,12.5]); to=np.array([0,0,5.3]); s.camera(cam,to,36.5); s.lights((0,-1,6),(0,1),1.25); s.key.data.size=8
out='/tmp/groupe%d.exr'%os.getpid(); cc=s.render(out,w,h); cc.update(focus=36,petit=1.)
st=style(1620,2025,{1:.085,2:.026,**{i+3:seuil(L[c][2]) for i,c in enumerate(GROUPES[0])}}); im=st.cl(st.grade(st.load(out),cc,3)); cv2.imwrite(sys.argv[1],np.uint8(im*255)[230:1660,:,::-1],[1,95]); print('ok')
