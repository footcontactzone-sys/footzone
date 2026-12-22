"""aperçu de réglage : python3 voir.py SORTIE cle[:vue,vue…] …   vues : face q profil dos qd | pied pq pprofil pdos"""
import sys,time,math; from moteur import *; import pickle,cv2
T0=time.time(); s=scene(10); O=[]; Y=dict(face=0,q=-.78,profil=-math.pi/2,dos=math.pi,qd=-2.35); ims=[]
for a in sys.argv[2:]:
    cle,v=(a.split(':')+['face,q,profil,dos'])[:2]; c=fiche(cle); t=time.time(); p=Perso(c,1); print(cle,'construit',round(time.time()-t,1)); st=style(seuils={1:seuil(c)}); k=p.k
    for w in v.split(','):
        ex=None
        if '=' in w: w,ex=w.split('=')
        pied=w[0]=='p' and w!='profil'; y=Y[{'pied':'face','pq':'q','pprofil':'profil','pdos':'dos'}[w]] if pied else Y[w]
        import expressions; p.pose(dict(loc=(0,0,0),yaw=y,face=expressions.E[ex] if ex else {},**({'mainl':c['mainl_repos']} if 'mainl_repos' in c else {})))
        if pied: s.camera((0,-31,5.1*k),(0,0,5.1*k),46); s.lights((0,0,6),(0,1),.8); b=(.25,.75,0,1); f=31
        else: s.camera((0,-7.6*k,9.40*k),(0,0,9.46*k),27); s.lights((0,0,9*k),(0,1),.62); b=(.23,.77,.31,.69); f=7.6*k
        n='/tmp/voir%d.exr'%os.getpid(); cc=s.render(n,540,960,b); cc.update(focus=f,petit=1. if pied else 0.); im=(st.cl(st.grade(st.load(n),cc,3))*255).astype('uint8')[...,::-1]; ims.append(im[:,270:810] if pied else im[640:1280,270:810])
    p.visible(0)
H=max(i.shape[0] for i in ims); cv2.imwrite(sys.argv[1],np.hstack([cv2.copyMakeBorder(i,0,H-i.shape[0],0,6,0) for i in ims])); print('total',round(time.time()-T0,1))
