"""Les 6 corps du groupe 5, de face, à la même échelle : python3 corps5.py calcul [cles…]   puis   python3 corps5.py planche"""
import sys,os; I5=os.path.dirname(os.path.abspath(__file__)); D='/tmp/g5c/'; os.makedirs(D,exist_ok=True); AR=sys.argv[1:]; ECH=int(os.environ.get('ECH','6')); LG=int(os.environ.get('LG','810'))
N=(('arbitre',"L'ARBITRE",'SERIEUX'),('gerant','LE GÉRANT','TRANQUILLE'),('recruteur','LE FAUX RECRUTEUR','LOUCHE'),('daron','LE DARON','AIE'),('daronne','LA DARONNE','JUGE'),('petit_frere','LE PETIT FRÈRE','DEFI'))
sys.path[:0]=[I5,I5+'/../groupe4',I5+'/../groupe3',I5+'/../groupe2',I5+'/../filles',I5+'/../..']
if AR[0] in('calcul','controle'):
    from voir3 import *; import encrage,importlib,commun5,verif_croise as VC; s=scene(ECH); s.ball((0,-900,0)); bal=s.E.ball
    for c,_,ex in N:
        if AR[1:] and c not in AR[1:]: continue
        M=importlib.import_module(c); PS=M.PERSO; plus=dict(tete=tuple(v*PS['tete_corps'] for v in PS['tete'])) if 'tete_corps' in PS else {}; p=perso(c,**plus); k=p.k; st=commun5.style_propre(style3(c)); f=p.expr(getattr(M,ex)); Q_=dict(M.CORPS); tient=Q_.pop('mains',0); Q_.update(commun5.deux_mains(p,M.BALLON)) if tient else None; P=attrape(p,dict(Q_,loc=(0,0,0),face=f)); p.pose(P); G={c:VC.capture(p)}
        if hasattr(M,'BALLON'): x,y,z,r=M.BALLON; bal.matrix_world=Matrix.Translation((x*k,y*k,z*k))@Matrix.Rotation(.4,4,'X')@Matrix.Rotation(.5,4,'Z')@Matrix.Scale(r/.64,4); G['ballon']=VC.boule((x*k,y*k,z*k),r,tenu=c)
        VC.verifie(G)
        if AR[0]=='calcul':
            s.camera((0,-31,5.1),(0,0,5.1),46); s.lights((0,0,6),(0,1),.8); T='/tmp/c5_%s.exr'%c; cc=s.render(T,LG,LG*16//9,(.08,.92,.08,.92)); cc.update(focus=31,petit=.5,recul=31,encrage=dict(scene='nuit',peau='simple'),persos=[encrage.infos(p,f)]); im=np.uint8(np.clip(st.grade(st.load(T),cc,3),0,1)*255)[...,::-1]; import verif_perso; verif_perso.rapport(p,im,cc); cv2.imwrite(D+c+'.png',im[150:1770,90:990])
        s.ball((0,-900,0)); bal.matrix_world=Matrix.Translation((0,-900,0)); [setattr(o,'hide_render',True) for o in p.tout()]; print(c,flush=True)
elif AR[0]=='brouillon':                                                           # le petit frère (face, trois quarts, en pied), puis les 5 autres en pied
    from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(I5+'/../../polices/Anton-Regular.ttf',z); W=2160; im=Image.new('RGB',(W,4125),'#0b0e14'); d=ImageDraw.Draw(im); d.text((W/2,75),'SECONDS RÔLES : CORRECTIONS (BROUILLON)',font=F(84),fill='#fff',anchor='mm')
    v=Image.open('/tmp/g5/petit_frere.png').convert('RGB'); w0=v.width//2; h=1180
    def met(q,x,y,w,h,t,k=.5,ky=.5): r=max(w/q.width,h/q.height); q=q.resize((round(q.width*r),round(q.height*r)),Image.LANCZOS); a,b=int((q.width-w)*k),int((q.height-h)*ky); im.paste(q.crop((a,b,a+w,b+h)),(x,y)); d.text((x+w/2,y+h-34),t,font=F(46),fill='#ffd84a',stroke_width=5,stroke_fill='#0b0e14',anchor='mm')
    met(v.crop((0,0,w0,v.height)),15,150,700,1180,'LE PETIT FRÈRE, FACE'); met(v.crop((w0,60,2*w0,v.height)).resize((w0*1,v.height-60)),730,150,700,1180,'TROIS QUARTS',.475); q=Image.open(D+'petit_frere.png').convert('RGB'); met(q.crop((110,400,790,1546)),1445,150,700,1180,'EN PIED')
    for i,(c,n) in enumerate((('daronne','LA DARONNE'),('daron','LE DARON'),('gerant','LE GÉRANT DU SNACK'),('recruteur','LE FAUX RECRUTEUR'),('arbitre',"L'ARBITRE"))): q=Image.open(D+c+'.png').convert('RGB'); met(q.crop((95,140,805,1500)),15+i*715 if i<3 else 372+(i-3)*715,1350 if i<3 else 2740,700,1370,n,.5,.6)
    im.save(I5+'/corrections5_brouillon.jpg',quality=94,subsampling=0)
else:
    from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(I5+'/../../polices/Anton-Regular.ttf',z); w,h=690,1440; W=6*w+5*10+40; im=Image.new('RGB',(W,h+330),'#0b0e14'); d=ImageDraw.Draw(im); d.text((W/2,80),'SECONDS RÔLES : LES 6 CORPS, À LA MÊME ÉCHELLE (BROUILLON)',font=F(100),fill='#fff',anchor='mm'); u=1920*46/24/31; T=dict(daronne='1,62 M · 48 ANS',daron='1,72 M · 52 ANS',petit_frere='1,38 M · 10 ANS',recruteur='1,76 M · 40 ANS',arbitre='1,83 M · 45 ANS',gerant='1,78 M · 38 ANS')
    for i,(c,n,_) in enumerate(N):
        x=20+i*(w+10); q=Image.open(D+c+'.png').convert('RGB'); im.paste(q.crop((450-w//2,130,450+w//2,130+h)),(x,160))
        for m in(1.0,1.4,1.8):                                                     # repères de taille, les mêmes pour tous
            y=160+960-150-130-(m*10.2/1.8-5.1)*u; d.line([(x,y),(x+w-1,y)],fill='#ffffff',width=2); d.text((x+8,y-6),('%.2f M'%m).replace('.',','),font=F(26),fill='#fff',anchor='ls',stroke_width=3,stroke_fill='#0b0e14')
        d.text((x+w/2,160+h+50),n,font=F(58),fill='#ffd84a',anchor='mm'); d.text((x+w/2,160+h+118),T[c],font=F(44),fill='#fff',anchor='mm')
    im.save(I5+'/corps5_brouillon.jpg',quality=93,subsampling=0)
