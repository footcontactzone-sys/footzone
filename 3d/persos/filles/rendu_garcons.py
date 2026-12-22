"""python3 rendu_garcons.py DOSSIER clé,clé [vue,vue]   vues : face profil colere surprise"""
import sys; from garcons import *; import cv2
D=sys.argv[1]; os.makedirs(D,exist_ok=True); V=sys.argv[3].split(',') if len(sys.argv)>3 else ['face','profil','colere','surprise']; s=scene(16)
for cle in sys.argv[2].split(','):
    st=style(seuils={1:encre(cle)}); z=.94 if cle=='theo' else 1.
    for e in('neutre','profil','colere','surprise'):
        vs=[v for v in V if (v if v in('profil','colere','surprise') else 'neutre')==e]
        if not vs: continue
        p=perso(cle,e if e!='profil' else 'neutre',profil=e=='profil'); k=getattr(p,'k',1.); f=dict(colere=ENERVE,surprise=SURPRIS).get(e,{})
        for v in vs: p.pose(dict(loc=(0,0,0),yaw=dict(face=0,profil=-np.pi/2).get(v,-.22),face=f)); s.camera((0,-7.6*k,9.40*k),(0,0,9.46*k),27*z); s.lights((0,0,9*k),(0,1),.62); T='/tmp/rg%d.exr'%os.getpid(); cc=s.render(T,720,1280,(.23,.77,.31,.69)); cc.update(focus=7.6*k,petit=0.); cv2.imwrite('%s/%s_%s.png'%(D,cle,v),np.uint8(st.cl(st.grade(st.load(T),cc,3))*255)[640:1280,270:810,::-1])
        p.visible(0)
    print('ok',cle,flush=True)
