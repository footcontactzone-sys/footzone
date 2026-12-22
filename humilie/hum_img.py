"""images fixes de la vidéo « Il t'a humilié » : une par plan, 1080x1920. python3 hum_img.py hud [noms]"""
import sys,pickle,os; H_='/home/claude/w/hum/'; sys.argv=['x',H_+'p']+sys.argv[2:]; NOMS=sys.argv[2].split(',') if len(sys.argv)>2 else None; sys.argv=sys.argv[:2]
from style5 import *; import montage5 as MO
O=H_+'img/'; os.makedirs(O,exist_ok=True)
F=lambda t:ImageFont.truetype(ANT,t); BL,JA='#ffffff','#facc15'
def texte(s,lignes,y,ecart=1.12,ombre=1.,cx=540,maxi=900):
    """lignes = [[(mot,couleur),...],taille] : Anton, ombre douce, pas de contour noir"""
    m=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(m)
    for i,(mots,t) in enumerate(lignes):
        f=F(t); tot=sum(f.getlength(a) for a,_ in mots)
        if tot>maxi: t=int(t*maxi/tot); f=F(t); tot=sum(f.getlength(a) for a,_ in mots)
        if i: y+=int(t*ecart)
        x=cx-tot/2
        for a,c in mots: d.text((x,y),a,font=f,fill=c,anchor='ls'); x+=f.getlength(a)
    q=np.float32(m)/255; a=q[...,3]; o=np.clip(np.maximum(cv2.GaussianBlur(a,(0,0),16)*1.25,np.roll(cv2.GaussianBlur(a,(0,0),5),6,0)*.95),0,1)[...,None]*ombre
    s=s*(1-o*.82)+hexc('#0a0626')*o*.82; return s*(1-a[...,None])+q[...,:3]*a[...,None]
sig=lambda s:MO.signe(cl(s))
def sauve(n,s): cv2.imwrite(O+n+'.jpg',(cl(s)[...,::-1]*255+.5).astype(np.uint8),[1,93]); print(n,flush=True)
def charge(n): return pickle.load(open(H_+'p/%s.pkl'%n,'rb'))
lis=lambda p:np.float32(cv2.imread(p))[...,::-1]/255
def perso(n):
    """image stylée + masque net du perso"""
    R,c=charge(n); s=compose(n,3,(R,c)); q=cv2.resize(np.round(R['plein']['Object Index']).astype(np.float32),(W,H),interpolation=0); m=((q>=10)&(q<30)).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5),np.uint8)); return s,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)
def fond_city(flou=7,k=.66):
    R,c=pickle.load(open('/home/claude/w/3d/v6/042.pkl','rb')); f={k:q.astype(np.float32) for k,q in np.load('/home/claude/w/3d/v6/decor5.npz').items()}; f['Ombre']=np.zeros(f['Depth'].shape,np.float32); s=grade(net(f),dict(c,petit=1.,lisse=0.),2); s=cv2.GaussianBlur(np.float32(s),(0,0),flou); return s*k+hexc('#0a0626')*(1-k)*.6
def telephone(s,capt,cx=540,y=425,h=1200,doigt=None):
    """vrai smartphone : l'écran est la capture, rien n'est posé dessus"""
    e=lis(H_+capt); hh,ww=e.shape[:2]; w_=int(h*ww/hh); S=2; b=17; r=74
    C=Image.new('L',(W*S,H*S)); d=ImageDraw.Draw(C); x=cx-w_//2; d.rounded_rectangle([(x-b)*S,(y-b)*S,(x+w_+b)*S,(y+h+b)*S],r*S,fill=255); C=np.float32(C.resize((W,H),Image.LANCZOS))/255
    G_=Image.new('L',(W*S,H*S)); ImageDraw.Draw(G_).rounded_rectangle([x*S,y*S,(x+w_)*S,(y+h)*S],(r-b)*S,fill=255); G_=np.float32(G_.resize((W,H),Image.LANCZOS))/255
    I_=Image.new('L',(W*S,H*S)); ImageDraw.Draw(I_).rounded_rectangle([(x-b+4)*S,(y-b+4)*S,(x+w_+b-4)*S,(y+h+b-4)*S],(r-4)*S,fill=255); I_=np.float32(I_.resize((W,H),Image.LANCZOS))/255
    o=np.roll(cv2.GaussianBlur(C,(0,0),38),26,0)[...,None]*.75; s=s*(1-o)+hexc('#05030f')*o; g=np.linspace(.62,.30,H)[:,None,None]*np.float32([1,1.02,1.08]); s=s*(1-C[...,None])+g*C[...,None]; s=s*(1-I_[...,None])+hexc('#07070c')*I_[...,None]
    L=np.zeros_like(s); L[y:y+h,x:x+w_]=cv2.resize(e,(w_,h),interpolation=cv2.INTER_AREA); s=s*(1-G_[...,None])+L*G_[...,None]
    for yy,hb in((y+190,70),(y+290,120),(y+430,120)): cv2.rectangle(s,(x-b-5,yy),(x-b-1,yy+hb),(.36,.36,.40),-1)
    cv2.rectangle(s,(x+w_+b+1,y+330),(x+w_+b+5,y+520),(.36,.36,.40),-1)
    if doigt: px_,py_=x+doigt[0]*w_,y+doigt[1]*h; yy,xx=np.mgrid[0:H,0:W]; q=np.hypot(xx-px_,yy-py_); a=(np.clip(1-np.abs(q-34)/3.,0,1)*.9+np.clip((34-q)/3,0,1)*.28)[...,None]; s=s*(1-a)+a
    return s
def p1():
    s=lis('/home/claude/w/3d/v6/s004.png'); return texte(s,[([('IL T\'A HUMILIÉ.',BL)],188),([('TU CONNAIS MÊME PAS',JA)],136),([('SON NOM.',JA)],150)],850,ecart=1.12)
def p2(): s,_=perso('degoute'); return sig(texte(s,[([('AVEC ',BL),('FOOTZONE',JA)],118),([('C\'EST FINI L\'ANONYMAT',BL)],92)],362,ecart=1.13))
def p3(): return sig(texte(telephone(fond_city(),'c3.png',doigt=(.30,.484)),[([('TU CHOISIS ',BL),('TON CITY',JA)],100)],372))
def p4(): return sig(texte(telephone(fond_city(),'c2.png'),[([('TON TRAUMATISME ',BL),('A UN PRÉNOM',JA)],92)],372))
def p5(): s,_=perso('revanche'); return sig(texte(s,[([('IL DEMANDE',BL)],118),([('LA REVANCHE',JA)],168)],1300,ecart=1.10))
def p6():
    """affiche de fin inédite : affiche de combat « MATCH RETOUR »"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); lim=540+(960-yy)*.17; k=np.clip((xx-lim)/2,0,1)[...,None]
    def cote(c0,c1,cx,cy):
        a=np.arctan2(yy-cy,xx-cx); ray=(np.sin(a*26)>0).astype(np.float32); ray=cv2.GaussianBlur(ray,(0,0),1.2); d=np.hypot(xx-cx,yy-cy)/1300; f=hexc(c0)*(1-ray[...,None]*.16); f=f*(1-np.clip(d,0,1)[...,None]*.55)+hexc(c1)*np.clip(d,0,1)[...,None]*.55
        gx,gy=(xx%22)-11,(yy%22)-11; pt=(np.hypot(gx,gy)<np.clip((d-.25)*11,0,9)).astype(np.float32); return f*(1-pt[...,None]*.22)+hexc(c1)*pt[...,None]*.22
    s=cote('#12b866','#063d2c',250,900)*(1-k)+cote('#ff7a1a','#5a1405',830,900)*k
    for n,cx,mi in(('mehdi',262,False),('revanche',806,False)):
        im,m=perso(n); q=np.where(m>.5); x0,x1,y0=q[1].min(),q[1].max(),q[0].min(); z=.98 if n=='mehdi' else .98; hx=float(np.median(np.where(m[y0:y0+260]>.5)[1])); M_=np.float32([[z,0,cx-hx*z],[0,z,470-y0*z]]); im=cv2.warpAffine(np.float32(im),M_,(W,H),borderMode=cv2.BORDER_REPLICATE); m=cv2.warpAffine(m,M_,(W,H)); cote_=(1-k[...,0]) if n=='mehdi' else k[...,0]; m=m*cote_
        o=np.roll(cv2.GaussianBlur(m,(0,0),22),14,1)[...,None]*.45*cote_[...,None]; s=s*(1-o)+hexc('#0a0626')*o; s=s*(1-m[...,None])+im*m[...,None]
    e=np.clip(1-np.abs(xx-lim)/7,0,1)[...,None]; s=s*(1-e)+e
    b=cl((yy-1130)/260)[...,None]; s=s*(1-b*.96)+hexc('#0a0626')*b*.96; h_=cl((420-yy)/300)[...,None]; s=s*(1-h_*.80)+hexc('#0a0626')*h_*.80
    s=texte(s,[([('MATCH ',BL),('RETOUR',JA)],176)],412); s=texte(s,[([('ENVOIE ÇA À CELUI',BL)],122),([('QUI T\'A MIS UN PONT',JA)],122)],1222,ecart=1.12)
    s=paste(s,PIN,540,1440,62); s=paste(s,WORD,540,1520,400); return sig(s)
if __name__=='__main__':
    for n,f in dict(p1=p1,p2=p2,p3=p3,p4=p4,p5=p5,p6=p6).items():
        if NOMS is None or n in NOMS: sauve(n,f())
