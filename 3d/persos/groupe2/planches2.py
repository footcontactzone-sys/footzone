"""planches du groupe 2 : python3 planches2.py calcul cle [images…] ; python3 planches2.py planche cle -> <cle>.jpg"""
from voir2 import *; import importlib; D='/tmp/g2/'; os.makedirs(D,exist_ok=True)
PERSO_EX=dict(enzo=('douleur','SIMULE LA DOULEUR'),kevin=('blase','DONNE SON AVIS'),lucas=('timide','INTIMIDÉ'),moussa=('mur','NE PASSERA PAS'),jordan=('mdr','MORT DE RIRE')); NOMS=dict(enzo='ENZO, LE BLESSÉ IMAGINAIRE',kevin='KÉVIN, LE COACH DE CANAPÉ',lucas='LUCAS, LE NOUVEAU',moussa='MOUSSA, DÉFENSEUR',jordan='JORDAN, LE VANNEUR')
def liste(cle): e=PERSO_EX[cle][0]; return [('face','face','neutre'),('q','q','neutre'),('profil','profil','neutre'),('dos','dos','neutre'),('neutre','face','neutre'),('enerve','face','enerve'),('surprise','face','surprise'),('content','face','content'),('perso','face',e),('pied','pied','neutre'),('pdos','pdos','neutre'),('situ','pied',e)]
if __name__=='__main__':
    cle=sys.argv[2]
    if sys.argv[1]=='calcul':
        s=scene(16); p=perso(cle); st=style(seuils={1:encre(cle)}); M=importlib.import_module(cle)
        for nom,w,e in liste(cle):
            if nom=='neutre' or (len(sys.argv)>3 and nom not in sys.argv[3:]): continue
            im=vue(s,p,st,w,e,dict(M.SITU) if nom=='situ' else {},810); cv2.imwrite(D+cle+'_%s.png'%nom,im); print(nom,flush=True)
    else:
        from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(ICI2+'/../../../polices/Anton-Regular.ttf',z); c=config(cle); W=1840; im=Image.new('RGB',(W,2560),'#0b0e14'); d=ImageDraw.Draw(im)
        d.text((W/2,58),NOMS[cle],font=F(72),fill='#fff',anchor='mm'); d.text((W/2,126),('%.2f M · %d ANS'%(c['taille'],c['age'])).replace('.',','),font=F(38),fill='#22c55e',anchor='mm')
        def pose(nom,t,x,y,w,h):
            i=Image.open(D+cle+'_%s.png'%('face' if nom=='neutre' else nom)); r=max(w/i.width,h/i.height)*(1. if nom=='situ' and cle in('jordan','kevin') else 1.18 if nom in('pied','pdos','situ') else 1); i=i.resize((round(i.width*r),round(i.height*r)),Image.LANCZOS); a,b=(i.width-w)//2,int((i.height-h)*(.36 if nom in('pied','pdos','situ') else .30)); im.paste(i.crop((a,b,a+w,b+h)),(x,y)); d.text((x+w/2,y+h-30),t,font=F(34),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
        for i,(n_,t) in enumerate((('face','FACE'),('q','TROIS QUARTS'),('profil','PROFIL'),('dos','DOS'))): pose(n_,t,i*462,170,454,520)
        for i,(n_,t) in enumerate((('pied','EN PIED'),('pdos','EN PIED, DOS'),('situ','EN SITUATION'))): pose(n_,t,i*616,698,608,1330)
        for i,(n_,t) in enumerate((('neutre','NEUTRE'),('enerve','ÉNERVÉ'),('surprise','SURPRIS'),('content','CONTENT'),('perso',PERSO_EX[cle][1]))): pose(n_,t,i*369,2036,364,520)
        im.save(ICI2+'/%s.jpg'%cle,quality=93,subsampling=0)
