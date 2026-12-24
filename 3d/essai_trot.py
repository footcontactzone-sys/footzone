"""Ancien et nouveau trot côte à côte : python3 essai_trot.py calcul [ancien nouveau] [vue:images]   puis   python3 essai_trot.py film SORTIE.mp4"""
import sys,os,pickle; D3=os.path.dirname(os.path.abspath(__file__)); D='/tmp/trot/'; os.makedirs(D,exist_ok=True); AR=sys.argv[1:]; SOR=os.path.abspath(AR[1]) if AR[0]=='film' else ''; N=18; VU=dict(profil=(24.,-1.5,1.0),quart=(15.,-18.,1.4)); NOM=dict(ancien='ANCIEN TROT',nouveau='NOUVEAU TROT')
if AR[0]=='calcul':
    sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
    from voir2 import *; import encrage; from mouvement import *; from mouvements import enchainer,trot; import yeux as YX_; c='jordan'; s=scene(6); s.ball((0,-900,0)); p=perso(c); k=p.k; st=style(1080,1920,seuils={1:encre(c)})
    IM=[int(v) for q in AR[1:] if q[0].isdigit() for v in q.split(',')] or range(N)
    for v in [q for q in AR[1:] if q in NOM] or NOM:
        a=Acteur(p,(0.,24.),enchainer([trot.ancien(12) if v=='ancien' else trot.naturel(12)])); a.P0=a.P; O=np.array([0.,24.,0.])
        def P(t,a=a):
            q=a.P0(t); q['loc']=tuple(O+(np.array(q['loc'])-O)*k); f=p.expr('neutre'); f.update(gx=0.,gz=-.05,clin=YX_.clin(t-8,9,4)); q['face']=f; return q
        a.P=P; T=[8.+i for i in range(N)]; lag=a.simule(2.,8.+N,T)
        for vu,dv in VU.items():
            for i in IM:
                q=P(T[i]); p.pose(dict(q,lag=lag[T[i]])); y=24-a.T('pf',T[i])*k; to=np.array([0,y,5.2*k]); cam=to+np.array(dv)*k; s.camera(tuple(cam),tuple(to),44); u=(to-cam)[:2]; u=u/np.linalg.norm(u); s.lights((0,y,6),tuple(u),.85); F='/tmp/trot.exr'; cc=s.render(F,360,640); di=float(np.linalg.norm(cam-to)); cc.update(focus=di,petit=.6,recul=di,encrage=dict(scene='nuit'),persos=[encrage.infos(p,q['face'])]); im=np.uint8(np.clip(st.grade(st.load(F),cc,3),0,1)*255)[...,::-1]; cv2.imwrite(D+'%s_%s_%02d.png'%(v,vu,i),cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA)); print(v,vu,i,flush=True)
else:
    import cv2,numpy as np,subprocess; from PIL import Image,ImageDraw,ImageFont; F=ImageFont.truetype(D3+'/polices/Anton-Regular.ttf',30); n=0
    for vu in VU:
        for i in range(N):
            im=Image.new('RGB',(724,640),'#0b0e14')
            for j,v in enumerate(NOM): q=Image.open(D+'%s_%s_%02d.png'%(v,vu,i)).convert('RGB'); ImageDraw.Draw(q).text((180,34),NOM[v],font=F,fill='#fff',anchor='mm'); im.paste(q,(j*364,0))
            im.save(D+'f_%03d.png'%n); n+=1
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',D+'f_%03d.png','-r','24','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',SOR],check=True)
