"""planches du groupe 4, style normal (encrage moyen, trait -50 %) : python3 planches4.py calcul cle [images…] ; planche cle -> <cle>.jpg ; essai cle SORTIE.jpg images…"""
import sys,os; I4=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[I4,I4+'/../groupe3',I4+'/../groupe2',I4+'/../filles',I4+'/../..']
from voir3 import *; import importlib,encrage; D='/tmp/p4/'; os.makedirs(D,exist_ok=True)
RIRE=dict(bi=.02,bo=.01,ba=.25,lu=.16,ll=.24,mw=.262,mo=.120,ol=1.30,teeth=1,cl=.070,cr=.074,grin=.5,jaw=.22,nas=.3)
DET=dict(bi=.0,bo=.02,bl=-.02,br=.03,ba=.1,lu=.20,ll=.10,mw=.215,cl=.018,cr=.058,grin=.12)          # détendu, petit sourire en coin
PX=dict(bilal=('provocation','REGARDE ÇA','content','provocation'),ravi=('joie','BIEN JOUÉ',RIRE,RIRE),hugo=('provocation','TROP TARD','content',RIRE),mathis=('mdr','TROP DRÔLE','content',DET),wei=('concentration','EN PLEINE LUCARNE','content',DET)); NOMS=dict(bilal='BILAL, LE DRIBBLEUR',ravi='RAVI, LE MILIEU',hugo="HUGO, L'AILIER",mathis='MATHIS',wei='WEI, LE TIREUR')          # expression du perso, son nom, « content », expression en situation
def liste(c): e,_,co,si=PX[c]; return [('face','face','neutre'),('q','q','neutre'),('profil','profil','neutre'),('dos','dos','neutre'),('enerve','face','enerve'),('surprise','face','surprise'),('content','face',co),('perso','face',e),('pied','pied','neutre'),('pdos','pdos','neutre'),('situ','pied',si)]
def une(s,p,st,c,nom,w,ex,larg):
    k=p.k; pied=w in PIED; M=importlib.import_module(c); P=dict(M.SITU) if nom=='situ' else {}; f=dict(p.expr('neutre'),**ex) if isinstance(ex,dict) else p.expr(ex)
    p.pose(attrape(p,dict(dict(p.c.get('pose0',{}),loc=(0,0,0),yaw=Y[PIED.get(w,w)],face=f),**P)))
    if nom=='situ': y=P['yaw']; bx,by=np.array(M.BALLON)*k; s.ball((bx*np.cos(y)-by*np.sin(y),bx*np.sin(y)+by*np.cos(y),.64),(.4,.2,.6))
    if pied: s.camera((0,-31,5.1*k),(0,0,5.1*k),46); s.lights((0,0,6),(0,1),.8); b=(.08,.92,0,1); d=31
    else: s.camera((0,-7.6*k,9.40*k),(0,0,9.36*k),27); s.lights((0,0,9*k),(0,1),.62); b=(.16,.84,.27,.73); d=7.6*k
    T='/tmp/p4.exr'; cc=s.render(T,larg,larg*16//9,b); cc.update(focus=d,petit=.6 if pied else 0.,recul=d,encrage=dict(scene='nuit'),persos=[encrage.infos(p,f)]); im=np.uint8(np.clip(st.grade(st.load(T),cc,3),0,1)*255)[...,::-1]; s.ball((0,-900,0)); return im[:,120:960] if pied else im[540:1380,180:900]
if __name__=='__main__':
    m,cle=sys.argv[1:3]
    if m in('calcul','essai'):
        s=scene(12 if m=='calcul' else 5); s.ball((0,-900,0)); p=perso(cle); st=style3(cle); ch=sys.argv[4 if m=='essai' else 3:]; I=[]
        for nom,w,e in liste(cle):
            if ch and nom not in ch: continue
            q=une(s,p,st,cle,nom,w,e,810 if m=='calcul' else 540); print(nom,flush=True)
            if m=='essai': I.append(cv2.resize(q,(round(q.shape[1]*1200/q.shape[0]),1200),interpolation=cv2.INTER_AREA))
            else: cv2.imwrite(D+cle+'_%s.png'%nom,q)
        if I: cv2.imwrite(sys.argv[3],np.hstack(I))
    else:
        from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(I4+'/../../polices/Anton-Regular.ttf',z); c=config(cle); W=1840; im=Image.new('RGB',(W,2560),'#0b0e14'); d=ImageDraw.Draw(im)
        d.text((W/2,58),NOMS[cle],font=F(72),fill='#fff',anchor='mm'); d.text((W/2,126),('%.2f M · %d ANS'%(c['taille'],c['age'])).replace('.',','),font=F(38),fill='#22c55e',anchor='mm')
        def pose(nom,t,x,y,w,h):
            i=Image.open(D+cle+'_%s.png'%('face' if nom=='neutre' else nom)); g=nom in('pied','pdos','situ'); r=max(w/i.width,h/i.height)*(1.10 if g else 1); i=i.resize((round(i.width*r),round(i.height*r)),Image.LANCZOS); a,b=(i.width-w)//2,int((i.height-h)*(.36 if g else .30)); im.paste(i.crop((a,b,a+w,b+h)),(x,y)); d.text((x+w/2,y+h-30),t,font=F(34),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
        for i,(n_,t) in enumerate((('face','FACE'),('q','TROIS QUARTS'),('profil','PROFIL'),('dos','DOS'))): pose(n_,t,i*462,170,454,520)
        for i,(n_,t) in enumerate((('pied','EN PIED'),('pdos','EN PIED, DOS'),('situ','EN SITUATION'))): pose(n_,t,i*616,698,608,1330)
        for i,(n_,t) in enumerate((('neutre','NEUTRE'),('enerve','ÉNERVÉ'),('surprise','SURPRIS'),('content','CONTENT'),('perso',PX[cle][1]))): pose(n_,t,i*369,2036,364,520)
        im.save(I4+'/%s.jpg'%cle,quality=93,subsampling=0)
