"""Film court des 5 gestes : 1 seconde par geste, 360 x 640, sans décor (sol uni et ombre).
python3 gestes_mehdi.py calcul [cle] [geste …]   puis   python3 gestes_mehdi.py film SORTIE.mp4 [cle]
Chaque geste dure 24 images dans mouvements/ ; ici on en garde 12, plus serrées, pour tenir en 1 seconde."""
import sys,os; D3=os.path.dirname(os.path.abspath(__file__)); G=dict(marche=('marche_ballon','MARCHE, BALLON SOUS LE BRAS',list(range(12))),arret=('arret_net',"S'ARRÊTE NET",[4,5,6,7,8,9.5,11,13,15,17,19.5,23]),regard=('regard_sourire','LE REGARD, PUIS LE SOURIRE',[1,3,4,5.5,7,9,11,13,15,16.5,18,20]),telephone=('telephone_poche','SORT SON TÉLÉPHONE',[1,3,5,8,9,10,11,12,13.5,15,17,20]),attente=('attente_bras_croises',"CHANGE DE JAMBE D'APPUI",[4,5,6,7,8,9,10,11,12,13,14,16]))
D='/tmp/gestes360/'; os.makedirs(D,exist_ok=True)
if __name__=='__main__' and sys.argv[1]=='calcul':
    import importlib; sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
    from voir2 import *; from mouvements.geste import Geste; cle=sys.argv[2] if len(sys.argv)>2 else 'mehdi'; s=scene(6); b0=s.E.ball
    for o in list(B.bpy.data.objects):
        if o.type in('MESH','CURVE') and o is not b0 and o.parent is not b0: o.hide_render=True
    b=B.bpy; me=b.data.meshes.new('sol'); me.from_pydata([(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[],[(0,1,2,3)]); me.materials.append(B.mat('solu','#5a6690',rough=1.,spec=0.)); sol=b.data.objects.new('sol',me); s.S.collection.objects.link(sol); sol.pass_index=95
    p=perso(cle); st=style(720,1280,seuils={1:encre(cle)}); st.sky=lambda *a,**k:np.zeros((1280,720,3),np.float32)+B.lin('#8fa3d8').astype(np.float32); k=getattr(p,'k',1.); vus=[o for o in b.data.objects if not o.hide_render]
    for nom in sys.argv[3:] or list(G):
        fic,_,T=G[nom]; c=importlib.import_module('mouvements.'+fic).clip(); s.ball((0,-900,0)); tel=c['prepare'](p,B) if 'prepare' in c else None; g=Geste(p,c).simule(T)
        for i,t in enumerate(T):
            g.poser(float(t),s); y=g.P(t)['loc'][1]; to,cam,le={'marche':(A(0,y,5.0),A(9.5,y-25,6.4),44),'arret':(A(0,y,5.0),A(8.,y-25,6.4),44),'regard':(A(.1,0,8.3),A(1.6,-12.5,8.7),34),'telephone':(A(.15,0,6.7),A(-5.2,-17.5,7.6),36),'attente':(A(0,0,5.0),A(-6.,-25.5,6.4),44)}[nom]
            to[2]*=k; cam[2]*=k; s.camera(tuple(cam),tuple(to),le); u=(to-cam)[:2]; u=u/np.linalg.norm(u); s.lights((0,y,6),tuple(u),.85); F='/tmp/g360.exr'; cc=s.render(F,360,640); cc.update(focus=float(np.linalg.norm(cam-to)),petit=.6 if nom!='regard' else .1); r=st.load(F); x=st.cl(st.grade(r,cc,3))
            if tel is not None and (np.round(r['Object Index'])==98).any(): x=tel.coller(x,r['Object Index'],cc,720,1280)
            cv2.imwrite(D+'%s_%s_%02d.png'%(cle,nom,i),cv2.resize(np.uint8(np.clip(x,0,1)*255)[...,::-1],(360,640),interpolation=cv2.INTER_AREA)); print(nom,i,flush=True)
        if tel is not None:
            for o in tel.O: o.hide_render=True
            del p.tel
elif __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont; import glob,subprocess; [os.remove(f) for f in glob.glob(D+'f_*.png')]; F=ImageFont.truetype(D3+'/polices/Anton-Regular.ttf',24); cle=sys.argv[3] if len(sys.argv)>3 else 'mehdi'; n=0
    for i,(k,(_,t,T)) in enumerate(G.items()):
        for j in range(len(T)): im=Image.open(D+'%s_%s_%02d.png'%(cle,k,j)).convert('RGB'); ImageDraw.Draw(im).text((180,40),'%d. %s'%(i+1,t),font=F,fill='#fff',anchor='mm'); im.save(D+'f_%03d.png'%n); n+=1
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',D+'f_%03d.png','-r','24','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]],check=True)
