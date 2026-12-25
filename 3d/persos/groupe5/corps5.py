"""Les 6 corps du groupe 5, de face, à la même échelle : python3 corps5.py calcul [cles…]   puis   python3 corps5.py planche"""
import sys,os; I5=os.path.dirname(os.path.abspath(__file__)); D='/tmp/g5c/'; os.makedirs(D,exist_ok=True); AR=sys.argv[1:]; ECH=int(os.environ.get('ECH','6')); LG=int(os.environ.get('LG','810'))
N=(('arbitre',"L'ARBITRE",'SERIEUX'),('gerant','LE GÉRANT','TRANQUILLE'),('recruteur','LE FAUX RECRUTEUR','LOUCHE'),('daron','LE DARON','AIE'),('daronne','LA DARONNE','JUGE'),('petit_frere','LE PETIT FRÈRE','DEFI'))
sys.path[:0]=[I5,I5+'/../groupe4',I5+'/../groupe3',I5+'/../groupe2',I5+'/../filles',I5+'/../..']
if AR[0] in('calcul','controle'):
    from voir3 import *; import encrage,importlib,commun5,verif_croise as VC; s=scene(ECH); s.ball((0,-900,0)); bal=s.E.ball
    for c,_,ex in N:
        if AR[1:] and c not in AR[1:]: continue
        M=importlib.import_module(c); PS=M.PERSO; plus=dict(tete=tuple(v*PS['tete_corps'] for v in PS['tete'])) if 'tete_corps' in PS else {}; p=perso(c,**plus); k=p.k; st=commun5.style_propre(style3(c)); f=p.expr(getattr(M,ex)); P=attrape(p,dict(M.CORPS,loc=(0,0,0),face=f)); p.pose(P); G={c:VC.capture(p)}
        if hasattr(M,'BALLON'): x,y,z,r=M.BALLON; bal.matrix_world=Matrix.Translation((x*k,y*k,z*k))@Matrix.Rotation(.4,4,'X')@Matrix.Rotation(.5,4,'Z')@Matrix.Scale(r/.64,4); G['ballon']=VC.boule((x*k,y*k,z*k),r,tenu=c)
        VC.verifie(G)
        if AR[0]=='calcul':
            s.camera((0,-31,5.1),(0,0,5.1),46); s.lights((0,0,6),(0,1),.8); T='/tmp/c5_%s.exr'%c; cc=s.render(T,LG,LG*16//9,(.08,.92,.08,.92)); cc.update(focus=31,petit=.5,recul=31,encrage=dict(scene='nuit',peau='simple'),persos=[encrage.infos(p,f)]); im=np.uint8(np.clip(st.grade(st.load(T),cc,3),0,1)*255)[...,::-1]; cv2.imwrite(D+c+'.png',im[150:1770,90:990])
        s.ball((0,-900,0)); bal.matrix_world=Matrix.Translation((0,-900,0)); [setattr(o,'hide_render',True) for o in p.tout()]; print(c,flush=True)
else:
    from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(I5+'/../../polices/Anton-Regular.ttf',z); w,h=690,1440; W=6*w+5*10+40; im=Image.new('RGB',(W,h+330),'#0b0e14'); d=ImageDraw.Draw(im); d.text((W/2,80),'SECONDS RÔLES : LES 6 CORPS, À LA MÊME ÉCHELLE (BROUILLON)',font=F(100),fill='#fff',anchor='mm'); u=1920*46/24/31; T=dict(daronne='1,62 M · 48 ANS',daron='1,72 M · 52 ANS',petit_frere='1,38 M · 10 ANS',recruteur='1,76 M · 40 ANS',arbitre='1,83 M · 45 ANS',gerant='1,78 M · 38 ANS')
    for i,(c,n,_) in enumerate(N):
        x=20+i*(w+10); q=Image.open(D+c+'.png').convert('RGB'); im.paste(q.crop((450-w//2,130,450+w//2,130+h)),(x,160))
        for m in(1.0,1.4,1.8):                                                     # repères de taille, les mêmes pour tous
            y=160+960-150-130-(m*10.2/1.8-5.1)*u; d.line([(x,y),(x+w-1,y)],fill='#ffffff',width=2); d.text((x+8,y-6),('%.2f M'%m).replace('.',','),font=F(26),fill='#fff',anchor='ls',stroke_width=3,stroke_fill='#0b0e14')
        d.text((x+w/2,160+h+50),n,font=F(58),fill='#ffd84a',anchor='mm'); d.text((x+w/2,160+h+118),T[c],font=F(44),fill='#fff',anchor='mm')
    im.save(I5+'/corps5_brouillon.jpg',quality=93,subsampling=0)
