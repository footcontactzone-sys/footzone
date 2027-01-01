"""Montage complet de « 1 degré, city blindé » (1/01, Footzone 2).   python3 montage7.py SORTIE.mp4 [--fixes 0,1.2] [--son VIDEO]
Images : DOSSIER/<plan>_net/%03d.png (film7.py), ou anim/<plan>.mp4 quand le dossier n'est plus là. Voix : voix/blinde-7-toutes.mp3. Musique : musique-glacons.mp3 (musique7.py)."""
import sys,os; AR=sys.argv[1:]; OUT7=AR[0]; FX7=[float(x) for x in AR[AR.index('--fixes')+1].split(',')] if '--fixes' in AR else None; SON7_=AR[AR.index('--son')+1] if '--son' in AR else None
ICI7=os.path.dirname(os.path.abspath(__file__)); D_='/tmp/b7/film'; sys.argv=['film7.py','/tmp/b7/fi',D_]; sys.path[:0]=[ICI7]; from film7 import *; import moteur as MO; MO.OUT_=OUT7; MO.FX=FX7; MO.SON=SON7_; FIN=29.625
PL=[('a_debut',0.),('a_gard0',3.75),('a_gardien',6.15),('a_claq',9.25),('a_yanis',11.0),('a_bonnet',12.62),('a_tram',14.85),('a_bonnet2',17.90),('tel',20.35),('a_yanis2',23.45),('a_fin',25.62)]; DEB_=dict(PL); FIX=dict(a_debut='b_debut',a_gard0='b_gardien',a_claq='b_claq',a_yanis='b_yanis',a_yanis2='b_yanis',a_bonnet='b_bonnet',a_bonnet2='b_bonnet')
N7={}; L7={}
def image(n,t):
    """l'image t (secondes du plan) ; la dernière est tenue si le plan est un peu plus long"""
    i=int(round((t-DEB_[n])*24+1e-4)); k=N7.setdefault(n,len(glob.glob('%s/%s_net/*.png'%(D_,n))))
    if L7.get('q')!=(n,i):
        f=cv2.imread('%s/%s_net/%03d.png'%(D_,n,min(max(i,0),k-1))) if k else None
        if f is None:
            c=cv2.VideoCapture(ICI7+'/anim/%s.mp4'%n); c.set(cv2.CAP_PROP_POS_FRAMES,min(i,int(c.get(7))-1)); o,f=c.read()
            if not o: print('!! image fixe pour',n); f=cv2.imread('/tmp/b7/froid/%s.png'%FIX[n])
        L7.update(q=(n,i),f=f)
    return L7['f'].copy()
# --- le téléphone : la vraie carte de Lyon (capture de l'appli), le city flou derrière
VI=[(166,793),(209,668),(225,757),(255,698),(281,604),(324,837),(369,740),(409,685),(459,771)]; TE={}
def appli7(t):
    if not TE:
        fl=cv2.imread(ICI7+'/images/fond-telephone.jpg'); fl=np.uint8(cv2.resize(cv2.GaussianBlur(cv2.resize(fl,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))*.66); MT.Y0=404; f,g_=telephone(fl); c=cv2.imread(ICI7+'/../reveillon3d/cap/carte-lyon.png'); h=int(round(c.shape[0]*LE/c.shape[1])); q=cv2.resize(c,(LE,h),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); q=np.uint8(np.clip(q*1.55-cv2.GaussianBlur(q,(0,0),1.5)*.55,0,255)); n=min(H-404,h); m=g_[404:404+n,X0:X0+LE]; R=f[404:404+n,X0:X0+LE]; R[:]=np.uint8(q[:n]*m+R*(1-m)); TE['f']=f
    f=TE['f'].copy(); k=LE/480/1.6
    for j,(x,y) in enumerate(VI):          # « tu vois les city autour de toi » : les ronds verts s'allument l'un après l'autre
        u=(t-22.10-.085*j)/.55
        if 0<=u<=1: q=f.copy(); cv2.circle(q,(int(X0+x*k),int(404+y*k)),int((30+26*u)*k),(127,240,61),max(2,int(9*(1-u))),cv2.LINE_AA); a=(1-u)**.7; f=cv2.addWeighted(q,a,f,1-a,0)
    return monte_ecran(f,t-20.35)
V1=voile(250,560,.72); V3=voile(300,640,.72); VT=voile(260,400,.60); VF=voile(330,620,.62)
ST=[(0.,3.75,TITRE),(3.75,6.33,B2(('LE GARDIEN,','',140),('IL JOUE ','EN DOUDOUNE.',140),y=380)),(6.33,7.60,g(('JE PLONGE PAS, MOI.',165),y=392)),(7.72,9.25,g(('SI JE TOMBE, JE CASSE.',150),y=392)),(9.25,11.,B2(('LUI, IL EST VENU EN','',120),('','CLAQUETTES-CHAUSSETTES.',112),y=372)),(11.,12.62,dit('yanis',("C'EST DES CRAMPONS",140),("D'HIVER.",170),y=372,e=1.12,m=945)),(12.62,14.85,B2(('ET EUX, ILS FONT DES PASSES','',104),('','AVEC UN BONNET.',158),y=366))]+[q for q in F7['a_tram'][1]][:1]+[(16.40,17.90,F7['a_tram'][1][1][2]),(18.42,19.44,B2(('MÊME LE BONNET,','',140),('IL A PLUS ','JOUÉ QUE TOI,',124),y=404)),(19.44,20.35,B2(('','MISKINE.',190),y=420)),(20.35,21.86,B2(('SUR FOOTZONE, ',"C'EST GRATUIT.",112),y=338)),(21.86,23.45,B2(('TU VOIS LES ','CITY AUTOUR DE TOI.',112),y=338)),(23.45,25.62,B2(('ENVOIE ÇA AU POTE QUI JOUE','',104),('','MÊME QUAND IL GÈLE.',140),y=362,e=1.30)),(27.05,30.,F7['a_fin'][1][0][2])]
JEU=[m for m in json.load(open(ICI7+'/voix/mots.json')) if m[1]<FIN]
def plan(t): return [n for n,a in PL if a<=t+1e-4][-1]
def image2(t):
    n=plan(t); u=t-DEB_[n]
    if n=='tel': f=pv(appli7(t),VT)
    else:
        f=image(n,t)
        if n=='a_fin': f=FI.Bache(coins(),VUE_FIN,marge=.085).pose(f); f=eclat(f,t); f=pv(f,VF)
        elif n=='a_debut': f=pv(f,VN)
        elif n in('a_gard0','a_gardien'): f=pv(f,V1)
        elif n=='a_bonnet2': z=1.+.07*ez((t-18.46)/1.1); f=pv(tf(f,z,640,1180,*sec(t,18.46,13,.26)),V3)          # léger rapprochement sur le bonnet, secousse sur le boom
        elif n=='a_claq': f=pv(tf(f,1.02,540,1100,*sec(t,10.23,6,.14)),V3)
        else: f=pv(f,V3)
    if n!='a_fin': SIG.pose(f); MENTION.pose(f)
    for a,b,c in ST:
        if a-1e-6<=t<b-1e-6: pop(c,f,t-a+(1. if a==0 else .02))
    return f
# --- le son
class Vx:
    M=JEU; E=[]; mp3=ICI7+'/voix/blinde-7-toutes.mp3'; sh=staticmethod(lambda t:t)
def vent(d,f0=420,k=1.): t=TT(d); x=rgs.normal(0,1,len(t)); m=.5+.5*np.sin(2*pi*.33*t-1.); return un(bp(x,f0*.6,f0*1.5)*(1-m)+.8*bp(x,f0,f0*2.4)*m)*np.sin(pi*t/d)**.6
def dents(d=.55): t=TT(d); x=np.zeros(len(t)); [x.__setitem__(slice(i,i+int(.02*SR)),bp(rgs.normal(0,1,int(.02*SR)),1700,5200)*np.exp(-TT(.02)*260)) for i in range(0,len(x)-int(.02*SR),int(SR/13))]; return un(x)*np.sin(pi*t/d)**.4
def claque(): t=TT(.16); return un(bp(rgs.normal(0,1,len(t)),700,5200)*np.exp(-t*60)+.55*np.sin(2*pi*210*t)*np.exp(-t*45))
def pof(): t=TT(.22); return un(bp(rgs.normal(0,1,len(t)),120,1300)*np.exp(-t*26)+.7*np.sin(2*pi*np.cumsum(70+60*np.exp(-t*30))/SR)*np.exp(-t*22))
def rails(d): t=TT(d); x=bp(rgs.normal(0,1,len(t)),50,420); return un(x*(1+.5*np.sin(2*pi*1.1*t)))*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.1)
def cling(): t=TT(.7); return un(sum(np.sin(2*pi*f*t)*np.exp(-t*q) for f,q in((1180,6),(2370,9),(3540,14))))
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom
    p(vent(3.9),0.,-27); p(toc(.8),.30,-19); p(toc(.7),.75,-20); p(toc(.9),1.15,-19); p(B.court(B.rires,1.1,.5),2.6,-27)
    p(wh(),3.67,-20); p(dents(.5),5.05,-22); p(B.court(bo,1.2),5.02,-12.5); p(vent(1.4,520),5.0,-25); p(dents(.45),7.22,-22); p(dents(.3),9.02,-24)
    p(wh(),9.17,-20); p(claque(),10.23,-12); p(claque(),10.59,-12); p(wh(.18),10.94,-22); p(tinte(2500,.5),12.02,-20)
    p(wh(),12.54,-20); p(pof(),13.12,-13); p(wh(.45,300,2600),13.2,-22); p(pof(),14.12,-14)
    p(rails(2.9),14.85,-25); p(cling(),14.86,-19); p(cling(),15.06,-21); p(toc(1.),17.0,-16)
    p(bo,18.46,-10.5); p(pof(),18.87,-15); p(B.court(B.rires,.9,.4),19.55,-21)
    p(wh(.26,400,4600),20.33,-19); p(B.succes,21.28,-19); [p(B.poc,22.10+.085*j,-22+.3*j) for j in range(9)]
    p(wh(),23.37,-20); p(tinte(2350,.45),24.3,-22); p(wh(),25.54,-19); p(B.court(bo,1.),25.66,-15); p(vent(2.7,380),26.95,-20); p(dents(.5),29.0,-21); p(B.court(bo,.8),28.84,-12)
    import shutil; MO.SFX='/tmp/b7/sfx7/'; os.makedirs(MO.SFX,exist_ok=True); shutil.copy(ICI7+'/musique-glacons.mp3',MO.SFX)
    mixe(sortie,Vx,B,(('degré',2.),('blindé',2.),('doudoune',2.5),('casse',2.),('claquettes-chaussettes',2.5),('bonnet',2.),('zéro',2.5),('même',1.5),('miskine',2.),('gratuit',2.),('gèle',1.5),('app',2.)),[('musique-glacons',0.,0.,17.80,0.),('musique-glacons',13.92,18.44,FIN,0.)],FIN,coupes=((5.0,6.2,.45),(25.66,26.95,.85),(26.95,FIN+1,.45)),silence=(17.80,18.44))
if __name__=='__main__': MO.sort(image2,FIN,son)
