"""Étape 3 du « Dernier du classement » : deux couvertures et l'image de fin.   python3 couv_d.py DOSSIER_STYLE SORTIE [v|b|f]
Le rang au-dessus de la tête : seulement dans la vidéo (l'appli ne fait pas ça), d'où la mention « exemple »."""
import sys,os; D,S=sys.argv[1:3]; QUI=sys.argv[3] if len(sys.argv)>3 else 'vbf'; ICD=os.path.dirname(os.path.abspath(__file__)); B7=ICD+'/../blinde7'; sys.path[:0]=[B7,ICD+'/../semaine1']; sys.argv=['x','/tmp/d3/_.mp4']
import froid2d as FR; from froid2d import *; from moteur import *; import fins as FI
ROUGE=(255,72,60)
GENS=dict(c_visage=pres([('f_moussa',-2.55,16.3,.0),('f_hugo',2.45,16.6,.2)]),c_banc=pres([('f_hugo',-4.75,31.6,.5),('f_mehdi',4.55,31.8,.2)]),c_fin=pres([('f_hugo',6.6,31.,.2)]))
FL=dict(c_visage=4.2,c_banc=2.4,c_fin=3.2); SO=dict(c_visage=.70,c_banc=.74,c_fin=.86)
def image(n):
    """la scène : les gens derrière, le fond un peu flou et plus sombre, une lueur autour du sujet"""
    s=Image_(D,n,GENS[n],{}); f=s.foule(s.f).astype(np.float32); HE=s.heros.copy()
    if n=='c_fin': HE=cv2.dilate(((s.I>=10)&(s.I<20)).astype(np.uint8),cv2.getStructuringElement(2,(9,9)))          # seul Karim est net
    m=cv2.GaussianBlur(HE.astype(np.float32),(0,0),.8)[...,None]; s.net=m[...,0]; fl=FL[n]; bl=lambda q:cv2.GaussianBlur(q,(0,0),fl); fond=bl(f*(1-m))/np.maximum(bl(1-m[...,0])[...,None],.02)
    if n=='c_banc': ba=((s.I>=128)&(s.I<130)&(s.Z<32)).astype(np.float32); ba=cv2.GaussianBlur(cv2.morphologyEx(ba,cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),.9)[...,None]; fond=fond*(1-ba)+f*ba*1.25          # le banc compte : il reste net
    yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); v=1-.34*ss(.45,1.05,np.hypot((xx-s.W/2)/s.W*1.1,(yy-s.H*.56)/s.H)); fond=fond*SO[n]*v[...,None]; ld=cv2.GaussianBlur(s.net,(0,0),38)[...,None]*np.float32((90,58,40))*.45
    return np.uint8(cl(f*m+(fond+ld)*(1-m),0,255)),s
def rang(f,txt,x,y,h,c,lueur=.55):
    """le rang : chiffres nets, petite lueur de la même couleur, ombre douce ; pas de cadre"""
    k=2; fo=ImageFont.truetype(ANT7,int(h*k*1.18)); b=fo.getbbox(txt); im=Image.new('L',(W,H),0); w=(b[2]-b[0])//k; g=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8),0); ImageDraw.Draw(g).text((4-b[0],4-b[1]),txt,font=fo,fill=255); g=g.resize((g.width//k,g.height//k),3); im.paste(g,(int(x-g.width/2),int(y-g.height/2))); a=np.array(im).astype(np.float32)/255; f=f.astype(np.float32)
    om=cv2.GaussianBlur(np.roll(a,6,0),(0,0),7)[...,None]; f=f*(1-.55*om); lu=cv2.GaussianBlur(a,(0,0),26)[...,None]; C=np.float32(c[::-1]); f=f+C*lu*lueur*(1-f/300); a=a[...,None]; gr=(1.08-.16*(np.arange(H)[:,None,None]-y+h/2)/h).clip(.9,1.1); return np.uint8(cl(f*(1-a)+cl(C*gr,0,255)*a,0,255))
ANT7=ICD+'/../3d/polices/Anton-Regular.ttf'
def exemple(f,x,y,t='exemple',h=30): 
    fo=ImageFont.truetype(ANT7,h); im=Image.fromarray(f[...,::-1].copy()); d=ImageDraw.Draw(im); w=d.textlength(t,font=fo); d.text((x-w/2+2,y+2),t,font=fo,fill=(0,0,0)); d.text((x-w/2,y),t,font=fo,fill=(235,238,245)); return np.array(im)[...,::-1].copy()
def tete(s,o=(0.,-.2,1.25),c='karim'): w=s.c['HD'][c]@A(*o,1.); return F.proj(w[:3],s.cam,s.to,s.lens,s.W,s.H)[:2]
def sort(n,f): cv2.imwrite('%s/%s.jpg'%(S,n),f,[1,95]); print(n,flush=True)
if __name__=='__main__':
    os.makedirs(S,exist_ok=True)
    if 'v' in QUI: f,s=image('c_visage'); x,y=tete(s); print(x,y); f=pv(f,voile(330,760,.60)); SIG.pose(f); haut(('LE DERNIER','',176),('','DE LA VILLE',176),y=424,e=1.12).pose(f); f=rang(f,'412',x,y-150,200,ROUGE); f=exemple(f,x+215,y-98); sort('couverture-1-visage',f)
    if 'b' in QUI: f,s=image('c_banc'); x,y=tete(s); print(x,y); f=pv(f,voile(330,760,.60)); SIG.pose(f); haut(('LE BANC','',176),('','EST DEVANT LUI',170),y=424,e=1.14).pose(f); f=rang(f,'412',x+20,y-100,150,ROUGE); f=rang(f,'411',735,1120,190,(250,204,21)); f=exemple(f,735,972); sort('couverture-2-banc',f)
    if 'f' in QUI:
        f,s=image('c_fin'); x,y=tete(s); print(x,y); co=[(-31.6,71.4,14.4),(-21.3,71.4,14.4),(-21.3,71.4,10.6),(-31.6,71.4,10.6)]; f=FI.Bache(co,(s.cam,s.to,s.lens),marge=.09).pose(f,devant=s.net); f=pv(f,voile(330,620,.60)); haut(('QUI EST ','LE N° 1 ?',190),y=430).pose(f); f=rang(f,'390',x,y-92,140,(255,255,255),.30); f=exemple(f,x+172,y-172); sort('image-de-fin',f)
