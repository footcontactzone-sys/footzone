import sys; sys.path.insert(0,'/home/claude/footzone/3d/persos/v2')
from moteur import *; import femme,cv2
s=scene(8); O=[]
for i,(n,t) in enumerate(femme.TRAITS.items()):
    c=dict(femme.traits(**t),cle=n,nom=n,taille=1.7,hc='#17100c',hair='rase',fondu=dict(ligne=([-1.2,-.62,-.42,-.20,.10,.35,.7,1.2],[.62,.55,.44,.25,.29,.05,-.28,-.37]),lf=.6,w=.05),type='maillot',top='#475569',topd='#1e293b',pants='#1e293b',shoe='#e2e8f0',sole='#0f172a',sw='#0f172a',decals=[]); p=Perso(c,1); st=style(seuils={1:seuil(c)}); L=[]
    for y in(0,-math.pi/2) if 0 else (0,-np.pi/2):
        p.pose(dict(loc=(0,0,0),yaw=y,face={})); k=p.k; s.camera((0,-7.6*k,9.4*k),(0,0,9.46*k),27); s.lights((0,0,9*k),(0,1),.62); cc=s.render('/tmp/f.exr',450,800,(.23,.77,.31,.69)); cc.update(focus=7.6,petit=0.); L.append((st.cl(st.grade(st.load('/tmp/f.exr'),cc,3))*255).astype('uint8')[640:1280,270:810,::-1])
    p.visible(0); O.append(np.vstack(L))
cv2.imwrite('/tmp/fem.jpg',np.hstack(O))
