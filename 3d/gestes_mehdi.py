"""Les 5 gestes sur un perso : python3 gestes_mehdi.py calcul [cle] [geste[:images,…] …]   puis   python3 gestes_mehdi.py film SORTIE.mp4 [cle]
12 dessins par seconde, 540 x 960. Une image identique à la précédente n'est pas recalculée."""
import sys,os; D3=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
G=dict(marche=('marche_ballon','MARCHE, BALLON SOUS LE BRAS'),arret=('arret_net',"S'ARRÊTE NET"),regard=('regard_sourire','LE REGARD, PUIS LE SOURIRE'),telephone=('telephone_poche','SORT SON TÉLÉPHONE'),attente=('attente_bras_croises','ATTEND, CHANGE D’APPUI'))
D='/tmp/gestes/'; os.makedirs(D,exist_ok=True); import shutil,subprocess,importlib
if __name__=='__main__' and sys.argv[1]=='calcul':
    from voir2 import *; from mouvements.geste import Geste; cle=sys.argv[2] if len(sys.argv)>2 else 'mehdi'; L=sys.argv[3:] or list(G); s=scene(9); p=perso(cle); st=style(seuils={1:encre(cle)}); k=getattr(p,'k',1.)
    for a in L:
        nom,_,im=a.partition(':'); c=importlib.import_module('mouvements.'+G[nom][0]).clip(); s.ball((0,-900,0)); tel=c['prepare'](p,B) if 'prepare' in c else None; g=Geste(p,c,loc=(0,20 if 'acteur' in c else 0,0)).simule()
        for t in([int(q) for q in im.split(',')] if im else range(c['duree'])):
            f=D+'%s_%s_%02d.png'%(cle,nom,t)
            if not im and g.pose_fixe(t) and os.path.exists(D+'%s_%s_%02d.png'%(cle,nom,t-1)): shutil.copy(D+'%s_%s_%02d.png'%(cle,nom,t-1),f); print(nom,t,'=',flush=True); continue
            g.poser(t,s); y=g.P(t)['loc'][1]; to,cam,le={'marche':(A(0,y,5.0),A(9.5,y-25,6.4),44),'arret':(A(0,y,5.0),A(8.,y-25,6.4),44),'regard':(A(.1,0,8.3),A(1.6,-12.5,8.7),34),'telephone':(A(.15,0,6.7),A(-5.2,-17.5,7.6),36),'attente':(A(0,0,5.0),A(-6.,-25.5,6.4),44)}[nom]
            to[2]*=k; cam[2]*=k; s.camera(tuple(cam),tuple(to),le); u=(to-cam)[:2]; u=u/np.linalg.norm(u); s.lights((0,y,6),tuple(u),.85); T='/tmp/gestes.exr'; cc=s.render(T,540,960); cc.update(focus=float(np.linalg.norm(cam-to)),petit=.8 if nom!='regard' else .2); r=st.load(T); x=st.cl(st.grade(r,cc,3))
            if tel is not None and any(not o.hide_render for o in tel.O) : x=tel.coller(x,r['Object Index'],cc,1080,1920) if (np.round(r['Object Index'])==98).any() else x
            cv2.imwrite(f,cv2.resize(np.uint8(np.clip(x,0,1)*255)[...,::-1],(540,960),interpolation=cv2.INTER_AREA)); print(nom,t,flush=True)
        if tel is not None:
            for o in tel.O: o.hide_render=True
            del p.tel
elif __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont; import glob; [os.remove(f) for f in glob.glob(D+'f_*.png')]; F=ImageFont.truetype(D3+'/polices/Anton-Regular.ttf',34); cle=sys.argv[3] if len(sys.argv)>3 else 'mehdi'; n=0
    for i,(k,(_,t)) in enumerate(G.items()):
        for j in range(24): im=Image.open(D+'%s_%s_%02d.png'%(cle,k,j)).convert('RGB'); ImageDraw.Draw(im).text((270,60),'%d. %s'%(i+1,t),font=F,fill='#fff',stroke_width=3,stroke_fill='#0b0e14',anchor='mm'); im.save(D+'f_%03d.png'%n); n+=1
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',D+'f_%03d.png','-r','24','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]],check=True)
