"""planches du groupe 3 : python3 planches3.py calcul cle [images…] ; python3 planches3.py planche cle -> <cle>.jpg ; python3 planches3.py essai cle SORTIE.jpg vue=expression …  (vue situ : pose en situation)"""
from voir3 import *; import importlib; D='/tmp/g3/'; os.makedirs(D,exist_ok=True); sys.path.append(ICI3+'/../../decors')
PERSO_EX=dict(sofiane=('concentration','IMBATTABLE'),samira=('determinee','CAPITAINE'),aminata=('joie','BUUUT'),ibrahim=('content','SALUT LES GARS'),nassim=('mdr','JE PEUX JOUER ?')); NOMS=dict(sofiane='SOFIANE, LE GARDIEN',samira='SAMIRA, LA CAPITAINE',aminata='AMINATA, LA BUTEUSE',ibrahim='IBRAHIM, QUI SORT DU BOULOT',nassim='NASSIM, LE PETIT DU CITY'); F_=('samira','aminata')
def liste(cle): e=PERSO_EX[cle][0]; return [('face','face','neutre'),('q','q','neutre'),('profil','profil','neutre'),('dos','dos','neutre'),('enerve','face','enerve'),('surprise','face','surprise'),('content','face','contente' if cle in F_ else 'content'),('perso','face',e),('pied','pied','neutre'),('pdos','pdos','neutre'),('situ','pied',{'nassim':'content'}.get(cle,e))]
def une(s,p,st,cle,nom,w,e,larg):
    P=dict(importlib.import_module(cle).SITU) if nom=='situ' else {}
    if cle=='nassim' and nom=='situ': import chemin; p.pose(P); chemin.ballon_sous_le_bras(p,s,P)
    im=vue(s,p,st,w,e,P,larg); s.ball((0,-900,0)); return im
if __name__=='__main__':
    m,cle=sys.argv[1:3]
    if m in('calcul','essai'):
        s=scene(16 if m=='calcul' else 8); p=perso(cle); st=style3(cle)
        if m=='essai':
            I=[]
            for a in sys.argv[4:]: v,e=(a+'=neutre').split('=')[:2]; q=une(s,p,st,cle,v,'pied' if v=='situ' else v,e,540); I.append(cv2.resize(q,(round(q.shape[1]*1100/q.shape[0]),1100),interpolation=3))
            cv2.imwrite(sys.argv[3],np.hstack(I)); sys.exit()
        for nom,w,e in liste(cle):
            if len(sys.argv)>3 and nom not in sys.argv[3:]: continue
            cv2.imwrite(D+cle+'_%s.png'%nom,une(s,p,st,cle,nom,w,e,810)); print(nom,flush=True)
    else:
        from PIL import Image,ImageDraw,ImageFont; F=lambda z:ImageFont.truetype(ICI3+'/../../polices/Anton-Regular.ttf',z); c=config(cle); W=1840; im=Image.new('RGB',(W,2560),'#0b0e14'); d=ImageDraw.Draw(im); g=cle in F_
        d.text((W/2,58),NOMS[cle],font=F(72),fill='#fff',anchor='mm'); d.text((W/2,126),('%.2f M · %d ANS'%(c['taille'],c['age'])).replace('.',','),font=F(38),fill='#22c55e',anchor='mm')
        def pose(nom,t,x,y,w,h):
            i=Image.open(D+cle+'_%s.png'%('face' if nom=='neutre' else nom)); r=max(w/i.width,h/i.height)*(1. if cle=='ibrahim' and nom in('pied','pdos','situ') or nom=='situ' and cle in('aminata','samira','sofiane') else 1.12 if nom in('pied','pdos','situ') else 1); i=i.resize((round(i.width*r),round(i.height*r)),Image.LANCZOS); a,b=(i.width-w)//2,int((i.height-h)*(.36 if nom in('pied','pdos','situ') else .30)); im.paste(i.crop((a,b,a+w,b+h)),(x,y)); d.text((x+w/2,y+h-30),t,font=F(34),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
        for i,(n_,t) in enumerate((('face','FACE'),('q','TROIS QUARTS'),('profil','PROFIL'),('dos','DOS'))): pose(n_,t,i*462,170,454,520)
        for i,(n_,t) in enumerate((('pied','EN PIED'),('pdos','EN PIED, DOS'),('situ','EN SITUATION'))): pose(n_,t,i*616,698,608,1330)
        for i,(n_,t) in enumerate((('neutre','NEUTRE'),('enerve','ÉNERVÉE' if g else 'ÉNERVÉ'),('surprise','SURPRISE' if g else 'SURPRIS'),('content','CONTENTE' if g else 'CONTENT'),('perso',PERSO_EX[cle][1]))): pose(n_,t,i*369,2036,364,520)
        im.save(ICI3+'/%s.jpg'%cle,quality=93,subsampling=0)
