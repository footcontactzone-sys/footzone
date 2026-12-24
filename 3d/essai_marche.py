"""Contrôle du trait en mouvement : Mehdi marche, ballon sous le bras, devant le city de nuit, 1,5 s, qualité finale (720 -> 1080).
python3 essai_marche.py calcul   puis   python3 essai_marche.py style SORTIE.mp4"""
import sys,os,pickle; D3=os.path.dirname(os.path.abspath(__file__)); D='/tmp/marche/'; os.makedirs(D,exist_ok=True); SOR=os.path.abspath(sys.argv[2]) if len(sys.argv)>2 else ''; sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
from voir2 import *; import encrage; NB=18
if sys.argv[1]=='calcul':
    from mouvements.geste import Geste; from mouvements import marche_ballon; s=scene(12); p=perso('mehdi'); g=Geste(p,marche_ballon.clip(),loc=(0,14,0)).simule(range(NB)); y0=g.P(0)['loc'][1]
    for i in range(NB):
        t=float(i); g.poser(t,s); y=y0-7.4/12*i; to,cam=A(0,y,5.3),A(7.5,y-24,6.6); s.camera(tuple(cam),tuple(to),44); u=(to-cam)[:2]; u=u/np.linalg.norm(u); s.lights((0,y,6),tuple(u),.8); n=D+'%02d'%i; cc=s.render(n+'.exr',720,1280); di=float(np.linalg.norm(cam-to)); cc.update(focus=di,petit=.6,recul=di,encrage=dict(scene='nuit'),persos=[encrage.infos(p,g.P(t)['face'])]); pickle.dump(cc,open(n+'.pkl','wb')); print(i,flush=True)
else:
    import subprocess; st=style(1080,1920,seuils={1:encre('mehdi')})
    for i in range(NB):
        cc=pickle.load(open(D+'%02d.pkl'%i,'rb')); cc['mesure_trait']={}; im=np.uint8(np.clip(st.grade(st.load(D+'%02d.exr'%i),cc,i),0,1)*255)[...,::-1]; cv2.imwrite(D+'f_%03d.png'%i,im); np.save(D+'encre_%02d.npy'%i,np.float16(cc['ink'])); print(i,cc['mesure_trait'],flush=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',D+'f_%03d.png','-r','24','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',SOR],check=True)
