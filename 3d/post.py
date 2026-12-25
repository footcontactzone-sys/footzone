# Style « Encre & Pelouse » : rendu 3D -> aplats peints, trame HEXAGONALE (ballon), encre vivante, décalage d'impression selon la distance
import os
import OpenEXR,cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; ANT=os.path.dirname(os.path.abspath(__file__))+'/polices/Anton-Regular.ttf'
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); cl=lambda x,a=0.,b=1.:np.clip(x,a,b)
sst=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1)); lum=lambda c:c@np.float32([.2126,.7152,.0722])
hexc=lambda h:np.float32([int(h[i:i+2],16)/255 for i in(1,3,5)])
def noise(seed,s,amp=1):
    r=np.random.default_rng(seed).normal(0,1,(int(H/s)+3,int(W/s)+3)).astype(np.float32); return cv2.resize(r,(W,H),interpolation=cv2.INTER_CUBIC)*amp
BRUSH=cv2.resize(cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(960,540)).astype(np.float32),(0,0),9,None,1.6),(W,H)); BRUSH/=BRUSH.std()
def hexgrid(size,ang):
    a=math.radians(ang); x=(XX*math.cos(a)+YY*math.sin(a))/size; y=(-XX*math.sin(a)+YY*math.cos(a))/size; s3=math.sqrt(3)
    def c(ox,oy): u=(x-ox)-np.round(x-ox); v=((y-oy)/s3-np.round((y-oy)/s3))*s3; u=np.abs(u);v=np.abs(v); return np.maximum(u,u*.5+v*s3/2)
    return np.minimum(c(0,0),c(.5,s3/2))*2   # 0 centre -> 1 bord
HA=hexgrid(15,18); HB=hexgrid(26,18); HS=hexgrid(44,8); HP=hexgrid(10,18)
def plats(p):
    """yeux et traits fins en couleur pure : ni encre, ni trame, ni ombre dessus"""
    if 'Plat' in p or 'Emission' not in p: return p
    q=np.round(p['Object Index']); m=(q>=10)&(q<90)&(q%10<=1)&(p['Emission'][...,:3].sum(-1)>.0015); p['Plat']=m.astype(np.float32); p['Object Index']=(q+(m&(q%10==0))).astype(np.float32); return p
def load(path):
    p={}
    for q in OpenEXR.File(path).parts:
        ch=q.channels; k=list(ch)[0].split('.')[1]
        p[k]=np.stack([v.pixels for v in ch.values()],-1)[...,:].astype(np.float32) if len(ch)>1 else list(ch.values())[0].pixels.astype(np.float32)
    plats(p); p['Object Index']=cv2.medianBlur(np.round(p['Object Index']).astype(np.float32),3); return p
up=lambda a,i=cv2.INTER_CUBIC:cv2.resize(a,(W,H),interpolation=i)
def shift(a,dx,dy): return cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def sky(cam,lens,decal=(0,0)):
    f=lens/24*H; d=np.stack([(XX-W/2+decal[0])/f,-(YY-H/2+decal[1])/f,-np.ones_like(XX)],-1)@cam[:3,:3].T.astype(np.float32); d/=np.linalg.norm(d,axis=-1,keepdims=True); az=np.arctan2(d[...,0],d[...,1]); el=np.arcsin(cl(d[...,2],-1,1))
    k=sst(-.02,1.0,el)[...,None]; c=hexc('#ff4f8b')*(1-sst(-.05,.42,el))[...,None]*.75+hexc('#5b2bd6')*(np.exp(-((el-.38)/.25)**2))[...,None]*.75+hexc('#120a45')*k+.03
    # nuages en coups de pinceau (bandes)
    q=np.sin(az*5+2*np.sin(el*14))+.7*np.sin(az*11+el*31+1.3)+1.1*np.sin(el*46+2.2*np.sin(az*3)+.10*BRUSH); m=sst(.55,.75,q)*sst(.05,.2,el)*(1-sst(.7,1.1,el)); c=c*(1-m[...,None]*.55)+hexc('#ff8a5c')*m[...,None]*.55
    m2=sst(1.25,1.4,q)*sst(.05,.2,el)*(1-sst(.7,1.1,el)); c=c*(1-m2[...,None]*.6)+hexc('#ffd27a')*m2[...,None]*.6
    for (ma,me,r) in ((.50,.62,.17),(-2.75,.60,.17)):
        dd=np.arccos(cl(np.cos(el)*math.cos(me)*np.cos(az-ma)+np.sin(el)*math.sin(me),-1,1)); mm=sst(r+.004,r-.004,dd)[...,None]; mc=hexc('#fff1c9')*(1-.22*sst(.1,.9,BRUSH)[...,None]); c=c*(1-mm)+mc*mm; c+=hexc('#ff6fae')*(np.exp(-cl(dd-r,0)*9)*(dd>r))[...,None]*.30
    dots=sst(.0,.12,(.75*(1-sst(0,.55,el))+.12)-HB*.9)[...,None]; return c*(1-dots*.16)+hexc('#ff2e88')*dots*.16
def edges(p,s):
    """encre : silhouettes (objets), plis (normales), profondeur"""
    idx=np.round(p['Object Index']); z=p['Depth']; n=p['Normal']; iz=1/np.maximum(z,.5)
    e=np.zeros_like(z); en=np.zeros_like(z); tete=np.zeros_like(z)
    for dx,dy in((1,0),(0,1)):
        di=(idx!=np.roll(idx,1,1 if dx else 0)); c_=p.get('cou'); di=di|((np.abs(c_-np.roll(c_,1,1 if dx else 0))>(.12 if s<15 else .20))&(idx%10==1)&(np.roll(idx,1,1 if dx else 0)%10==1)) if c_ is not None else di; dz=np.abs(iz-np.roll(iz,1,1 if dx else 0))/np.maximum(iz,np.roll(iz,1,1 if dx else 0)); dn=1-(n*np.roll(n,1,1 if dx else 0)).sum(-1)
        SE=np.where(idx<20,.085,.026); lm_=cv2.dilate(np.where((idx%10==1),lum(p['Diffuse Color']),0).astype(np.float32),np.ones((15,15),np.uint8)); i1,i2=idx,np.roll(idx,1,1 if dx else 0); fondu=(idx>=10)&(idx<30)&(i1//10==i2//10)&(((i1%10==1)&(i2%10==2)&(lm_<SE))|((i1%10==2)&(i2%10==1)&(np.roll(lm_,1,1 if dx else 0)<SE))); di=di&~fondu; dz=np.where(fondu|((i1==90)&(i2==90)),0,dz)   # cheveux / peau rasée foncée : pas de trait
        e=np.maximum(e,di*sst(.012,.05,dz)*1.+di*np.where((np.maximum(idx,np.roll(idx,1,1 if dx else 0))>=10)&(np.minimum(idx,np.roll(idx,1,1 if dx else 0))<30),.95,.55)); e=np.maximum(e,sst(.05,.12,dz)); en=np.maximum(en,sst(.16,.5,dn)); ia,ib=idx,np.roll(idx,1,1 if dx else 0); hd=lambda q:(q>=10)&(q<30)&(q%10<=3); tete=np.maximum(tete,(hd(ia)&hd(ib)).astype(np.float32))
    ch=cv2.dilate((((idx>=10)&(idx<30))|(idx==97)).astype(np.uint8),np.ones((3,3),np.uint8))>0; fen=((cv2.dilate(((idx==94)|(idx==93)).astype(np.uint8),np.ones((9,9),np.uint8))>0)|((z>30)&(idx<100)))&~ch; e=np.where(fen,e*.0,e); en=np.where(fen,0,en); e[0]=e[:,0]=en[0]=en[:,0]=0; zm=cv2.erode(z,np.ones((3,3),np.uint8))*min(1,28/s); far=sst(75,25,zm); en=en*(1-cv2.dilate(p['Plat'],np.ones((7,7),np.uint8))) if 'Plat' in p else en
    if 'cou' in p:                                                               # cheveux fins (marqués .90) : contour gardé, très peu d'encre entre les mèches
        fi=(idx%10==2)&(idx>=10)&(idx<90)&(np.abs(p['cou']-.90)<.035)
        if fi.any():
            fi=cv2.morphologyEx(fi.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); meme=((idx%10==2)|(idx%10==1))&(idx>=10)&(idx<90); de=cv2.erode((meme|(fi>0)).astype(np.uint8),np.ones((3,3),np.uint8))>0; k_=np.where(fi>0,np.where(de,.16,.80),1.).astype(np.float32); e=e*k_; en=en*np.where(fi>0,.12,1.)
    return e*(.12+.88*far),en*sst(34,9,zm),tete
FONT={}
def font(s):
    if s not in FONT: FONT[s]=ImageFont.truetype(ANT,s)
    return FONT[s]
def text(img,s,cx,cy,size,fill,off=9,cols=('#ff2e88','#19e68c'),rot=0,ink='#0b0820',stroke=0,a=1.,shear=.0):
    pad=80; f=font(size); w,h=int(f.getlength(s))+2*pad,int(size*1.5)+2*pad
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((w/2,h/2),s,font=f,fill=255,anchor='mm'); ms=Image.new('L',(w,h),0); ImageDraw.Draw(ms).text((w/2,h/2),s,font=f,fill=255,anchor='mm',stroke_width=stroke or 1)
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,1); M[0,1]+=shear; M[0,2]+=cx-w/2-shear*h/2; M[1,2]+=cy-h/2
    g=lambda q:cv2.warpAffine(np.float32(q)/255,M,(W,H))[...,None]*a
    A,S=g(m),g(ms)
    for c,(ox,oy) in zip(cols,((-off,off*.6),(off,-off*.35))): q=shift(A[...,0],ox,oy)[...,None]; img=img*(1-q)+hexc(c)*q
    if stroke: q=S; img=img*(1-q)+hexc(ink)*q
    return img*(1-A)+hexc(fill)*A
def poly(img,P,col,a=1.):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(P)*16)],255,cv2.LINE_AA,4); m=np.float32(m)[...,None]/255*a; return img*(1-m)+hexc(col)*m
def lines(img,cx,cy,n,seed,r0,col,wd=.012,a=1.):
    r=np.random.default_rng(seed)
    m=np.zeros((H,W),np.uint8)
    for _ in range(n):
        th=r.uniform(0,2*math.pi); q=r0*r.uniform(.8,1.7); w=wd*r.uniform(.3,1.2); p=[(cx+q*math.cos(th),cy+q*math.sin(th)),(cx+2600*math.cos(th-w),cy+2600*math.sin(th-w)),(cx+2600*math.cos(th+w),cy+2600*math.sin(th+w))]; cv2.fillPoly(m,[np.int32(np.array(p)*16)],255,cv2.LINE_AA,4)
    m=np.float32(m)[...,None]/255*a; return img*(1-m)+hexc(col)*m
def hexa(cx,cy,r,rot=0): return [(cx+r*math.cos(rot+k*math.pi/3),cy+r*math.sin(rot+k*math.pi/3)) for k in range(6)]
def star(cx,cy,r,n,seed,rot=0,sx=1,sy=1):
    g=np.random.default_rng(seed); return [(cx+sx*q*math.cos(rot+k*math.pi/n),cy+sy*q*math.sin(rot+k*math.pi/n)) for k in range(2*n) for q in [r*(g.uniform(.95,1.3) if k%2 else g.uniform(.6,.72))]]
ICI=os.path.dirname(os.path.abspath(__file__)); PIN=cv2.imread(ICI+'/logo_pin.png',-1).astype(np.float32)/255; WORD=cv2.imread(ICI+'/logo_word.png',-1).astype(np.float32)/255
def paste(img,L,cx,cy,w,a=1.):
    h=int(w*L.shape[0]/L.shape[1]); w=int(w); l=cv2.resize(L,(w,h),interpolation=cv2.INTER_AREA); x=int(cx-w/2);y=int(cy-h/2); m=l[...,3:]*a; img[y:y+h,x:x+w]=img[y:y+h,x:x+w]*(1-m)+l[...,2::-1]*m; return img
def grade(p,c,i):
    """image 3D -> style. i = n° d'image dessinée (sert à faire vivre le trait)"""
    p=plats(dict(p))
    if c.get('encrage'): import encrage; p=encrage.bouche(p)
    A=up(cl(p['Combined'][...,3])); rgb=np.maximum(up(p['Combined'][...,:3]),0); alb=np.maximum(up(p['Diffuse Color'][...,:3]),0); em=np.maximum(up(p['Emission'][...,:3]),0); z=up(np.minimum(p['Depth'],900),cv2.INTER_LINEAR); idx=up(p['Object Index'],cv2.INTER_NEAREST).round()
    char=((idx>=10)&(idx<30)).astype(np.float32); char=cv2.GaussianBlur(char,(0,0),1.3); ball=(idx==97).astype(np.float32); hero=np.maximum(char,ball)
    lit=np.maximum(rgb-em,0)
    if 'Ombre' in p: om=cv2.GaussianBlur(up(p['Ombre'],cv2.INTER_LINEAR),(0,0),1.6)*(1-hero)*(idx==90); lit=lit*(1-om*.66)[...,None]
    L=lum(lit)/(lum(alb)+.02); L=cl(L/1.05,0,2.2); li=c.get('lisse',0.); Lb=cl((L if not li else cv2.GaussianBlur(L,(0,0),5))+BRUSH*.035*(1-.9*li)*(.6+L)); dx_=.035+.055*li
    bands=np.float32([.10,.34,.66,1.0,1.5]); q=np.full_like(L,bands[0])
    for a,b,th in zip(bands[:-1],bands[1:],(.16,.40,.72,1.18)): q+= (b-a)*sst(th-dx_,th+dx_,Lb)
    mixk=.62*hero+.42*(1-hero); Ln=L*(1-mixk)+q*mixk; col=lit*(Ln/np.maximum(L,.02))[...,None]
    # ombres teintées violet, lumières chaudes
    sh=((1-sst(.05,.55,Ln))*(1-((idx%10<=1)&(char>.5)&(lum(em)>.0015))))[...,None]; col=col*(1-sh*np.float32([.25,.42,.0]))+sh*alb*np.float32([.045,.02,.13])*1.4+sh*np.float32([.010,.004,.035])*np.where((idx%10==1)*char>.5,cl(lum(alb)/.03),1.)[...,None]; col+=em*.75
    fog=(1-np.exp(-cl(z-26,0)/210))[...,None]*.62; col=col*(1-fog)+hexc('#4b2a9a')**2.2*fog*1.05+hexc('#ff3f86')**2.2*fog*.22*(YY/H)[...,None]
    col=col*(1-.72*(char*((idx%10)==3)*(lum(em)<.05)))[...,None]; s=1-np.exp(-col*1.55); s=cl(s)**(1/2.2); g=lum(s)[...,None]; s=cl(g+(s-g)*1.28)
    s0=s                                                                         # image sans motif (réglage « encrage », voir encrage.py)
    # trame hexagonale dans les demi-tons
    d=cl(.92-Ln*1.05); pet=c.get('petit',0.); HC=HP if pet>.5 else HA; k10=idx%10; oeil=char*((k10==3)|((k10<=1)&(lum(em)>.0015))); vis=char*(k10<=2); HX=HC*hero+HB*(1-hero); dots=sst(-.06,.06,d*.98-HX)*sst(.06,.3,d)*(1-sst(.86,.97,d)); ds=dots*(.34*hero+.26*c.get('trames',1.)*(1-hero))*(1-oeil)*(1-(.45+.25*pet)*vis); s=s*(1-ds[...,None])+(s*np.float32([.42,.22,.74])+np.float32([.05,0,.10]))*ds[...,None]
    hl=sst(1.12,1.7,L)*char*(1-oeil)*(k10!=2)*sst(.010,.028,lum(alb)); hd=sst(-.05,.05,hl*.62-HC)*(.42-.25*pet*vis); s=s*(1-hd[...,None])+cl(s*1.25+.16)*hd[...,None]
    # hachures dans l'ombre profonde des persos
    ha=np.abs(((XX*.82+YY*.57+BRUSH*5)/13)%1-.5)*2; hh=sst(.62,.78,ha)*sst(.30,.12,Ln)*hero*.55*(1-c.get('lisse',0.))*(1-.85*(k10==1))*(1-oeil); s=s*(1-hh[...,None])+hexc('#0a0626')*hh[...,None]
    if c.get('encrage'): import encrage; s=encrage.poser(__import__('types').SimpleNamespace(**{k_:globals()[k_] for k_ in('W','H','hexc','lum')}),s0,s,p,c,idx,hero,oeil)
    sk=sky(c['cam'],c['lens'],c.get('decal',(0,0))); s=s*A[...,None]+sk*(1-A[...,None])
    # décalage d'impression : plus c'est loin du point, plus les couleurs se séparent (remplace le flou)
    foc=c['focus']; m=cl(np.abs(np.log(np.maximum(z,.5)/foc))-.35,0,1.6)/1.6*(1-.92*hero); m=np.where(A<.5,.35,m); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),3); k=(9+c.get('glitch',0)*26)
    sp=np.stack([shift(s[...,0],-k,k*.35),s[...,1],shift(s[...,2],k,-k*.35)],-1); mm=cl(m*1.5+c.get('glitch',0))[...,None]; s=s*(1-mm)+sp*mm
    # halo
    gl=cv2.resize(cl(s-.72)*3.0+cl(up(p['Emission'][...,:3])*.10,0,.8),(W//4,H//4),interpolation=cv2.INTER_AREA); gl=cv2.GaussianBlur(gl,(0,0),4)*.5+cv2.GaussianBlur(gl,(0,0),16)*.7; s=1-(1-cl(s))*(1-cl(cv2.resize(gl,(W,H))*.42))
    # encre vivante
    e,en,tt=edges(p,max(c['focus'],1)); TT=up(cv2.dilate(tt,np.ones((3,3),np.uint8)),cv2.INTER_LINEAR); wx=noise(i*7+1,60,1.5); wy=noise(i*7+2,60,1.5); TRT=c.get('trait',.5 if c.get('encrage') else None); wx,wy=(wx*0,wy*0) if TRT else (wx,wy); E=up(e.astype(np.float32),cv2.INTER_LINEAR); N=up(en.astype(np.float32),cv2.INTER_LINEAR)
    N0=N; E=cv2.dilate(E,np.ones((3,3),np.uint8))*hero+E*(1-hero); prs=.5+.18*BRUSH*(0 if TRT else 1); E=sst(prs-.22,prs+.22,(EB:=cv2.GaussianBlur(cv2.remap(E,XX+wx,YY+wy,1),(0,0),1.5)*1.55))*sst(.08,.3,EB); N=sst(.42,.8,cv2.GaussianBlur(cv2.remap(N,XX+wx,YY+wy,1),(0,0),1.1)*1.3)*.75*char
    fin=c.get('petit',0.)
    if fin: E1=up(e.astype(np.float32),cv2.INTER_LINEAR); E1=sst(.42,.72,cv2.GaussianBlur(cv2.remap(E1,XX+wx*.4,YY+wy*.4,1),(0,0),.8)*1.15)*.85; E=E*(1-TT*fin)+E1*TT*fin; ch2=cv2.GaussianBlur(char*(k10==2),(0,0),1.); N=N*(1-.5*TT*fin*(1-ch2))+ch2*fin*.55*sst(.22,.6,cv2.GaussianBlur(N0,(0,0),.7)*1.25)*char
    mi=c.get('mince'); MI=0.
    if mi:                                                                       # petits persos au loin (au-delà de mi) : contour fin, visages et maillots lisibles
        MI=hero*sst(mi*.92,mi*1.04,z); TI=cv2.erode(((idx>=10)&(idx<90)&(k10<=3)).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32); gr=e.shape[0]>=H; E2=sst(*((.20,.52) if gr else (.34,.70)),cv2.GaussianBlur(cv2.remap(up(e.astype(np.float32),cv2.INTER_LINEAR),XX+wx*.25,YY+wy*.25,1),(0,0),.8 if gr else .7)*1.15)*.92*(1-.88*TI); MI=np.maximum(MI,cv2.dilate(MI,np.ones((19,19),np.uint8))); E=E*(1-MI)+E2*MI; N=N*(1-.60*MI)*(1-.7*MI*TI)
    if TRT: import trait; c['trait']=TRT; return trait.poser(__import__('types').SimpleNamespace(**{k_:globals()[k_] for k_ in('W','H','hexc','lum','shift','BRUSH')}),s,E,N,p,c,idx,hero,char,TT,MI)
    ink=np.maximum(E,N); c['ink']=ink; c['hero']=hero; EG=E*char*(1-.75*TT)*(1-.95*MI); g2=shift(EG,-7,4)*(1-E); s=s*(1-g2[...,None]*.6)+hexc('#19e68c')*g2[...,None]*.6; g3=shift(EG,7,-4)*(1-E); s=s*(1-g3[...,None]*.5)+hexc('#ff2e88')*g3[...,None]*.5
    s=s*(1-ink[...,None]*.93)+hexc('#0a0626')*ink[...,None]*.93
    return s
def proj(c,p):
    v=c['VP']@np.array([*p,1.]); return (v[0]/v[3]*.5+.5)*W,(1-(v[1]/v[3]*.5+.5))*H,v[3]
def finish(s,c,i):
    t=c['t']; fx=c['fx']; hero=c['hero'][...,None]; ink=c['ink'][...,None]; bx,by,bw=proj(c,c['ball']); base=s
    if fx=='speed':
        r=np.random.default_rng(i); l=s.copy()
        for _ in range(46):
            y=r.uniform(120,H); L=r.uniform(250,1100); x=r.uniform(-300,W); h=r.uniform(1.5,8)*(1+y/H); l=poly(l,[(x,y),(x+L,y-L*.1-h),(x+L,y-L*.1+h)],['#ffffff','#19e68c','#ff2e88','#ffd84d'][r.integers(4)],.75) if False else l
        m=np.zeros((H,W,3),np.float32); a=np.zeros((H,W),np.float32)
        for _ in range(60):
            y=r.uniform(60,H); L=r.uniform(260,1100); x=r.uniform(-300,W); h=r.uniform(1.2,7); P=np.int32(np.array([(x,y),(x+L,y+L*.10-h),(x+L,y+L*.10+h)])*16); cc=['#ffffff','#19e68c','#ff2e88','#ffd84d'][r.integers(4)]; cv2.fillPoly(m,[P],hexc(cc).tolist(),cv2.LINE_AA,4); cv2.fillPoly(a,[P],.8,cv2.LINE_AA,4)
        s=np.where(a[...,None]>.02,s*(1-a[...,None])+m*a[...,None],s)*(1-hero)+base*hero
        for q,cc in((46,'#19e68c'),(92,'#ff2e88')): g=(shift(c['hero'],q,5)*(1-c['hero'])*sst(.45,.7,1-HA)*.55)[...,None]; s=s*(1-g)+hexc(cc)*g
    if fx=='impact':
        k=int(round(c['fu']*12)); L=lum(base)[...,None]
        if k==0: s=np.where(L>.42,1.,0.)*hexc('#ffffff')+np.where(L>.42,0.,1.)*hexc('#0a0626'); s=lines(s,bx,by,60,3,260,'#0a0626',.02); s=s*(1-hero)+np.where(L>.36,hexc('#ffffff'),hexc('#0a0626'))*hero; s=poly(s,star(bx,by,170,11,4),'#19e68c')
        elif k==1: s=np.where(L>.45,hexc('#ff2e88'),hexc('#0a0626')); s=lines(s,bx,by,70,5,220,'#19e68c',.02); s=s*(1-hero)+np.where(L>.38,hexc('#eafff4'),hexc('#0a0626'))*hero; s=poly(s,star(bx,by,250,13,6,.2),'#ffffff')
        else:
            R=[0,0,330,470,560][min(k,4)]; d=np.hypot(XX-bx,YY-by); g=(sst(R+260,R-120,d)*sst(-.05,.05,1.15-d/(R+120)*.7-HS))[...,None]*(1-hero*.75); s=s*(1-g)+hexc('#19e68c')*g; s=lines(s,bx,by,46,k,300,'#ffffff',.012)*(1-hero)+s*hero; s=poly(s,star(bx,by,R*.62,14,k,.1*k),'#ffd84d'); s=poly(s,star(bx,by,R*.42,14,k+9,.1*k),'#ffffff')
            s=text(s,'BAM',300,1500,300,'#ffffff',14,rot=9,stroke=16)
    if fx in('burst','trail','but','speedc'):
        s=lines(s,bx,by,34 if fx!='trail' else 40,i,330 if fx!='trail' else 420,'#ffffff',.007,.85)*(1-hero)+s*hero
    if fx=='trail':
        P=[proj(c,p) for p in c['trail']]; P=[p for p in P if p[2]>.6]; r=np.random.default_rng(i); sc=1.45*c['lens']/24*H
        for col,kw in(('#ff2e88',1.45),('#19e68c',1.0),('#ffffff',.5)):
            U=[];D=[]
            for j,(x,y,w) in enumerate(P):
                a=P[max(0,j-1)];b=P[min(len(P)-1,j+1)]; n=np.array([-(b[1]-a[1]),b[0]-a[0]]); n=n/max(np.linalg.norm(n),1e-3)*sc*.42/w*kw*(1-j/len(P))*(1+.25*r.uniform(-1,1)); U.append((x+n[0],y+n[1]));D.append((x-n[0],y-n[1]))
            if len(U)>2: s=poly(s,U+D[::-1],col,.9)*(1-c['hero'][...,None]*0)+0
        for j,(x,y,w) in enumerate(P):
            for _ in range(2): q=sc*.12/w*r.uniform(.5,1.6); s=poly(s,hexa(x+r.normal(0,sc*.5/w),y+r.normal(0,sc*.5/w),q,r.uniform(0,1)),['#19e68c','#ffffff','#ffd84d'][r.integers(3)],.95)
        bm=(c['idxball'])[...,None]; s=s*(1-bm)+base*bm
    if fx=='but':
        u=c['fu']; k=1-(1-min(1,u/.22))**3; k*=1+.10*math.sin(u*22)*math.exp(-u*5); cx,cy=430,440; bg=s
        s=poly(s,star(cx+14,cy+20,450*k,15,2,.05*int(u*12)%.3,1,.72),'#0a0626'); s=poly(s,star(cx,cy,430*k,15,2,.05*int(u*12)%.3,1,.72),'#ff2e88'); s=poly(s,star(cx,cy,350*k,15,7,.1,1,.72),'#ffd84d')
        d=np.hypot(XX-cx,(YY-cy)/.72); g=((d<335*k)*sst(-.05,.05,(d/(335*k+1))*.75-HB))[...,None]*.8; s=s*(1-g)+hexc('#ff9b1a')*g
        if k>.3: s=text(s,'BUT',cx,cy-20,int(330*k)//4*4,'#ffffff',16,rot=7,stroke=20)
    if fx=='hero':
        u=c['fu']; d=np.hypot(XX-540,YY-900); g=(sst(.0,.08,(d/1500)*.9*cl(u*2)-HS*.8)*.55)[...,None]*(1-hero)*(YY<1250)[...,None]*0; r=np.random.default_rng(3)
        for _ in range(38):
            x=r.uniform(0,W); y=(r.uniform(0,H)+u*r.uniform(150,330))%H; q=r.uniform(7,20); a=u*r.uniform(-5,5); s=poly(s,[(x+q*math.cos(a+k)*(.4+.6*abs(math.cos(u*4+x))),y+q*math.sin(a+k)) for k in(0,1.05,2.09,3.14,4.19,5.24)],['#19e68c','#ffffff','#ffd84d','#ff2e88'][r.integers(4)],.95)
        s=s*(1-hero)+base*hero
    # titres
    def tag(s,a,x,y,name,sub,col,left=True):
        k=1-(1-cl(a/.18))**3; x=x+(1-k)*(-700 if left else 700); f=font(88); f2=font(40); w=max(f.getlength(name),f2.getlength(sub))+90; P=lambda o:[(x+o,y+o),(x+w+30+o,y-22+o),(x+w+o,y+176+o),(x-24+o,y+190+o)]
        s=poly(s,P(14),'#0a0626'); s=poly(s,P(0),col); im=Image.fromarray(np.uint8(cl(s)*255)); d=ImageDraw.Draw(im); d.text((x+34,y+58),name,font=f,fill=(255,255,255) if col!='#ffd84d' else (10,6,38),anchor='lm'); d.text((x+34,y+135),sub,font=f2,fill=(10,6,38),anchor='lm'); return np.float32(im)/255
    sh=c['shot']
    if sh in'A': 
        j=1.12 if i==0 else 1; s=text(s,'DERNIER BUT',540,268 if i else 252,int(150*j),'#ffffff',10,stroke=12); s=text(s,'GAGNE',540,440 if i else 456,int(216*j),'#ffd84d',13,stroke=14)
        if t>.75: s=tag(s,t-.75,60,1425,'MEHDI','0 PITIÉ, 0 ÉCHAUFFEMENT','#16a34a')
    if sh=='B': s=tag(s,t-1.7-.12,330,1520,'RAYAN','LE MUR DU QUARTIER ZARMA','#ff7a1a',False)
    if sh=='H':
        u=c['fu']; g=(sst(900,1700,YY)*.0+sst(560,60,YY)*.72)[...,None]*float(cl(u/.3)); s=s*(1-g)+hexc('#0a0626')*g
        a=float(cl((u-.35)/.2)); k=1+.25*(1-a); 
        if a>0: s=paste(s,PIN,540,205,118*k,a); s=paste(s,WORD,540,335,640*k,a)
        if u>.75: s=text(s,'TON CITY. TES POTES. TON MATCH.',540,450,58,'#ffffff',5,stroke=7)
        if u>1.15: s=poly(s,[(262,1482),(836,1462),(822,1592),(246,1606)],'#0a0626'); s=poly(s,[(250,1470),(824,1450),(810,1580),(234,1594)],'#16a34a'); s=text(s,'FOOTZONE.APP',530,1522,92,'#ffffff',5,('#0b5d2c','#0b5d2c'),rot=2)
    if sh!='H': s=poly(s,[(764,96),(1052,88),(1046,152),(756,158)],'#16a34a'); s=text(s,'FOOTZONE.APP',904,122,44,'#ffffff',0,('#16a34a','#16a34a'),rot=1.5)
    # papier + grain + vignette
    s=s*(1+.028*noise(i*5+3,1.6)[...,None]); v=1-.30*sst(.55,1.05,np.hypot((XX/W-.5)*1.1,(YY/H-.5)))[...,None]; return np.uint8(cl(s*v)*255)
def make(path,c,i):
    p=load(path); s=grade(p,c,i); c['idxball']=cv2.GaussianBlur((up(p['Object Index'],cv2.INTER_NEAREST).round()==97).astype(np.float32),(0,0),1); return finish(s,c,i)[...,::-1]
