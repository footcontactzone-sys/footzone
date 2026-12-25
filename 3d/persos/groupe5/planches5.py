"""Planches des 6 seconds rôles : python3 planches5.py calcul cle [images…] ; planche cle -> <cle>.jpg ; essai cle SORTIE.jpg images… ; controle [cles…]
Même mise en page que le groupe 4. Contour en pied : même épaisseur que sur la photo des 22 (cc['trait'])."""
import sys,os; I4=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[I4,I4+'/../groupe4',I4+'/../groupe3',I4+'/../groupe2',I4+'/../filles',I4+'/../..']
from voir3 import *; import importlib,encrage,commun5,verif_perso,verif_croise as VC; D='/tmp/p5/'; os.makedirs(D,exist_ok=True)
CRIE=dict(bi=-.10,bo=.03,ba=-.35,lu=.05,ll=.12,fur=.8,nas=.45,mw=.23,mo=.170,ol=1.3,teeth=1,cl=-.010,cr=-.006,grin=.35,jaw=.30)
RIRE=dict(bi=.02,bo=.01,ba=.25,lu=.16,ll=.24,mw=.262,mo=.120,ol=1.30,teeth=1,cl=.070,cr=.074,grin=.5,jaw=.22,nas=.3)
PX=dict(daronne=('JUGE','ELLE JUGE',CRIE),daron=('AIE','AÏE, MON GENOU',CRIE),petit_frere=('DEFI','IL TE DÉFIE',RIRE),recruteur=('LOUCHE','FAIS-MOI CONFIANCE','LOUCHE'),arbitre=('SERIEUX','TROP SÉRIEUX',CRIE),gerant=('TRANQUILLE','TRANQUILLE','TRANQUILLE')); NOMS=dict(daronne='LA DARONNE',daron='LE DARON',petit_frere='LE PETIT FRÈRE',recruteur='LE FAUX RECRUTEUR',arbitre="L'ARBITRE",gerant='LE GÉRANT DU SNACK')
TRAIT=.30          # contour en pied, comme les planches des 22
def liste(c): e,_,si=PX[c]; return [('face','face','neutre'),('q','q','neutre'),('profil','profil','neutre'),('dos','dos','neutre'),('enerve','face','enerve'),('surprise','face','surprise'),('content','face','content'),('perso','face',e),('pied','pied',e),('pdos','pdos',e),('situ','pied',si)]
def poser(s,p,c,nom,w,ex):
    """pose le perso (et son ballon) et contrôle que rien ne se traverse"""
    k=p.k; bal=s.E.ball; bal.matrix_world=Matrix.Translation((0,-900,0)); M=importlib.import_module(c); f=p.expr(getattr(M,ex) if isinstance(ex,str) and hasattr(M,ex) else ex); pied=w in PIED; ang=Y[PIED.get(w,w)]; G={}; b=None
    if pied:
        Q=dict(M.SITU if nom=='situ' else M.CORPS); y=Q.get('yaw',0)+ang
        if Q.pop('mains',0): Q.update(commun5.deux_mains(p,M.BALLON)); b=M.BALLON
        if nom=='situ' and hasattr(M,'BALLON_SITU'): b=(*M.BALLON_SITU,.64/k,.64)
        if Q.pop('croises',0): from mouvements.attente_bras_croises import croises; Q.update(croises(p),**(M.CROISE if hasattr(M,'CROISE') else {}))
        p.pose(attrape(p,dict(Q,loc=(0,0,0),yaw=y,face=f)))
        if b: q=(Matrix.Rotation(y,4,'Z')@Matrix.Translation((b[0]*k,b[1]*k,b[2]*k))).translation; bal.matrix_world=Matrix.Translation(q)@Matrix.Rotation(.4,4,'X')@Matrix.Rotation(.5,4,'Z')@Matrix.Scale(b[3]/.64,4); G['ballon']=VC.boule(tuple(q),b[3],tenu=c)
        G[c]=VC.capture(p); VC.verifie(G)
    else: p.pose(dict(dict(p.c.get('pose0',{}),loc=(0,0,0),yaw=ang,face=f)))
    return f,pied
def une(s,p,st,c,nom,w,ex,larg):
    k=p.k; f,pied=poser(s,p,c,nom,w,ex)
    if pied: s.camera((0,-31,5.1),(0,0,5.1),46); s.lights((0,0,6),(0,1),.8); b=(.08,.92,0,1); d=31
    else: z=p.c.get('cadre',1.); d=7.6*k*z; zz=(9.36+.10*(z-1)-(.10 if c=='recruteur' else 0.))*k; s.camera((0,-d,zz+.04*k),(0,0,zz),27); s.lights((0,0,9*k),(0,1),.62); b=(.16,.84,.27,.73)
    T='/tmp/p5.exr'; larg=larg*4//3 if pied else larg; cc=s.render(T,larg,larg*16//9,b); cc.update(focus=d,petit=.5 if pied else 0.,recul=d,encrage=dict(scene='nuit',peau='simple'),persos=[encrage.infos(p,f)])
    if pied: cc.update(trait=TRAIT,finesse=.5)
    im=np.uint8(np.clip(st.grade(st.load(T),cc,3),0,1)*255)[...,::-1]
    if nom=='pied': verif_perso.rapport(p,im,cc)
    h_,w_=im.shape[:2]; return im[:,round(w_*.110):round(w_*.890)] if pied else im[round(h_*.28125):round(h_*.71875),round(w_*.1667):round(w_*.8333)]
if __name__=='__main__':
    m,cle=sys.argv[1:3]
    if m in('calcul','essai'):
        s=scene(12 if m=='calcul' else 5); s.ball((0,-900,0)); p=perso(cle); st=commun5.style_propre(style3(cle)); ch=sys.argv[4 if m=='essai' else 3:]; I=[]
        for nom,w,e in liste(cle):
            if ch and nom not in ch: continue
            q=une(s,p,st,cle,nom,w,e,810 if m=='calcul' else 540); print(nom,flush=True)
            if m=='essai': I.append(cv2.resize(q,(round(q.shape[1]*1200/q.shape[0]),1200),interpolation=cv2.INTER_AREA))
            else: cv2.imwrite(D+cle+'_%s.png'%nom,q)
        if I: cv2.imwrite(sys.argv[3],np.hstack(I))
    else:
        from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(I4+'/../../polices/Anton-Regular.ttf',z); c=config(cle); W=1840; im=Image.new('RGB',(W,2560),'#0b0e14'); d=ImageDraw.Draw(im)
        d.text((W/2,58),NOMS[cle],font=F(72),fill='#fff',anchor='mm'); d.text((W/2,126),('%.2f M · %d ANS'%(c['taille'],c['age'])).replace('.',','),font=F(38),fill='#22c55e',anchor='mm')
        E_='E' if cle=='daronne' else ''
        def pose(nom,t,x,y,w,h):
            i=Image.open(D+cle+'_%s.png'%('face' if nom=='neutre' else nom)); g=nom in('pied','pdos','situ'); r=max(w/i.width,h/i.height)*(1.10 if g else 1); i=i.resize((round(i.width*r),round(i.height*r)),Image.LANCZOS); a,b=(i.width-w)//2+{('recruteur','situ'):29,('arbitre','situ'):-29}.get((cle,nom),0),int((i.height-h)*(.36 if g else .30)); im.paste(i.crop((a,b,a+w,b+h)),(x,y)); d.text((x+w/2,y+h-30),t,font=F(34),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
        for i,(n_,t) in enumerate((('face','FACE'),('q','TROIS QUARTS'),('profil','PROFIL'),('dos','DOS'))): pose(n_,t,i*462,170,454,520)
        for i,(n_,t) in enumerate((('pied','EN PIED'),('pdos','EN PIED, DOS'),('situ','EN SITUATION'))): pose(n_,t,i*616,698,608,1330)
        for i,(n_,t) in enumerate((('neutre','NEUTRE'),('enerve','ÉNERVÉ'+E_),('surprise','SURPRIS'+E_),('content','CONTENT'+('E' if E_ else '')),('perso',PX[cle][1]))): pose(n_,t,i*369,2036,364,520)
        im.save(I4+'/%s.jpg'%cle,quality=93,subsampling=0)
