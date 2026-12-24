"""Contrôle en mouvement, réglages normaux (encrage moyen, trait fin) : Mehdi marche 1,5 s, Jordan trotte 1 s, devant le city de nuit.
python3 essai_marche.py calcul [mehdi jordan]   puis   python3 essai_marche.py style SORTIE.mp4 [largeur 540 ou 1080]"""
import sys,os,pickle; D3=os.path.dirname(os.path.abspath(__file__)); D='/tmp/marche2/'; os.makedirs(D,exist_ok=True); AR=sys.argv[1:]; SOR=os.path.abspath(AR[1]) if AR[0]=='style' else ''; sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
from voir2 import *; import encrage; NB=dict(mehdi=18,jordan=12); SEUL=dict(mehdi=.085); TW,TH=[int(v) for v in os.environ.get('TAILLE','540,960').split(',')]
if AR[0]=='calcul':
    from mouvements.geste import Geste; from mouvements import marche_ballon; s=scene(12)
    for c in AR[1:] or list(NB):
        p=perso(c); k=getattr(p,'k',1.); f=p.expr('neutre')
        if c=='mehdi': g=Geste(p,marche_ballon.clip(),loc=(0,14,0)).simule(range(18)); y0=g.P(0)['loc'][1]
        else:
            import course2 as C2; r=C2.Coureur(p,c,'trot'); s.ball((0,-900,0))
        for i in range(NB[c]):
            if c=='mehdi': g.poser(float(i),s); y=y0-7.4/12*i; f=g.P(float(i))['face']; to,cam,le=A(0,y,5.3),A(7.5,y-24,6.6),44
            else: t=C2.T0+i; q=r.P(t); f=q['face']; p.pose(dict(q,lag=r.lag[r.cl[i]])); y=r.O[1]-r.a.T('pf',t)*r.kx; to=A(0,y,5.9*k); cam=to+A(15,-17,1.0)*k; le=46
            s.camera(tuple(cam),tuple(to),le); u=(to-cam)[:2]; u=u/np.linalg.norm(u); s.lights((0,y,6),tuple(u),.8); n=D+'%s_%02d'%(c,i); cc=s.render(n+'.exr',TW,TH); di=float(np.linalg.norm(cam-to)); cc.update(focus=di,petit=.6,recul=di,encrage=dict(scene='nuit'),persos=[encrage.infos(p,f)],seuil=encre(c)); pickle.dump(cc,open(n+'.pkl','wb')); print(c,i,flush=True)
        for o in p.tout(): o.hide_render=True
else:
    import subprocess; L=int(AR[2]) if len(AR)>2 else 540; n=0
    for c in NB:
        st=style(1080,1920,seuils={1:encre(c)})
        for i in range(NB[c]):
            f=D+'%s_%02d'%(c,i); cc=pickle.load(open(f+'.pkl','rb')); im=np.uint8(np.clip(st.grade(st.load(f+'.exr'),cc,i),0,1)*255)[...,::-1]; cv2.imwrite(D+'f_%03d.png'%n,im if L==1080 else cv2.resize(im,(L,L*16//9),interpolation=cv2.INTER_AREA)); n+=1
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',D+'f_%03d.png','-r','24','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',SOR],check=True)
