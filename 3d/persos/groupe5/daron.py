"""Le daron : 52 ans, front dégarni, couronne de cheveux poivre et sel, moustache grisonnante bien fournie, barbe de trois jours, joues pleines. Il grimace, le genou tire."""
from commun5 import *; import tenues5
bas=lambda y:np.interp(y,[-1.2,-.62,-.52,-.40,-.25,.05,.30,.60,.90,1.2],[.30,.30,.16,.02,.02,.06,-.06,-.28,-.42,-.48]); hau=lambda y:np.interp(y,[-1.2,-.70,-.55,-.30,.0,.30,.55,.80,1.2],[.10,.40,.66,.74,.82,.92,1.02,1.2,1.6])
def BO(x,y,z): x,y,z=[np.asarray(q,float) for q in(x,y,z)]; o=.022*np.sin(9*y+2)+.014*np.sin(23*y+x*6); return np.minimum(z-bas(y)-o,(hau(y)-z+o)*.9)
PERSO=dict(cle='daron',nom='Le daron',age=52,taille=1.72,yeux=dict(ex=.362,el=.350,hu=.076,hb=.062,tilt=-.040,ir=.098,irz=.000,irc=('#4a2a14','#1b0d06')),skin='#b07c55',lip='#94564a',hc='#3a3330',blush=.62,hair='couronne',levres=.92,cou_z=-.06,
    machoire=dict(gw=.900,gz=-.56,cz=-1.225,ov=(2.7,1.9),k=.12,ka=.38,ment=.250,ang=-1.02,ecart=.352,joue=(1.08,1.16,-.10),nez=dict(fond=1,l=.032,w=1.28,p=.045,pt=1.20,b=.034,r=1.26,ar=.050,az=.030)),tete=(1.030,1.0,1.0),
    sourcil=(.88,-.006),sourcil_l=1.05,repos=dict(lu=.05,bi=.004,cl=-.004),oreille=1.18,
    fondu=dict(d=0.),barbe=dict(d=.20,vol=.0,h=-.02,fondu=.22,patte=.5,mou=.6),
    type='sweat',zip=1,top='#2f6a5c',topd='#8c2f36',pants='#2f6a5c',shoe='#8b8f98',sole='#f4f4f4',sw='#1f4a40',lacets='#ffffff',cou=.365,coup=.385,
    carrure=dict(ep=1.04,tx=1.12,ta=1.58,ha=1.18,ty=1.20,br=1.06,cu=1.06,ventre=.10),accessoires=[('rides',.75,.80,.85,.90),('nez_relief',-.395,1.45,.34,1.,1.3),('dessin_oreille',.011),('col_zip','#8c2f36','#e6dac0'),('col_ferme','#8c2f36',.050),('bidon',.52),('bandes_droites',),('main_genou',)],decals=[],expression='neutre')
CORPS=dict(yaw=.16,hip=(-.02,.38,-.92),hipr=(.16,0,.04),chest=(.64,.03,.07),head=(-.55,.05,-.12),vers=dict(r=(('k',1),(.011,-.319,.750))),elbr=(1,.75,.1),mainr='genou',handdr=(-1.865,-7.301,-4.921),handxr=(.117,.534,-.837),handl=(-.70,.40,-1.98),elbl=(-1,.45,0),mainl='poing',handdl=(.7,.35,-.45),handxl=(.3,-.6,.3),footl=(-.62,.10,0,0,-.26),footr=(.62,-.42,0,0,.22))
SITU=dict(yaw=-.24,hip=(0,.05,-.05),hipr=(.04,0,.03),chest=(-.04,-.03,.05),head=(.0,.03,-.10),handr=(1.05,-1.35,1.00),elbr=(1,.2,-.7),mainr='ouverte',handdr=(.15,-.35,1.),handxr=(-.45,-1,-.1),handl=(-.90,.34,-1.98),elbl=(-1,.45,0),mainl='poing',handdl=(.7,.35,-.45),handxl=(.3,-.6,.3),footl=(-.55,.10,0,0,-.28),footr=(.58,-.20,0,0,.20))          # il crie ses conseils depuis la touche, une main dans le dos
AIE=dict(bi=.085,bo=-.030,ba=-.1,lu=.30,lur=.12,ls=-.12,ll=.30,lll=.10,fur=.45,fro=.0,nas=.45,mw=.250,mo=.070,ol=1.0,teeth=2,cl=.000,cr=.028,grin=.55,jaw=.12)
@K.coiffe
def couronne(s,ch,n,I,rng,c):
    """couronne de cheveux courts poivre et sel, dessus presque nu (quelques cheveux fins peignés en arrière), moustache"""
    T=[lin(h) for h in('#241f1d','#37302d','#4a423e')]; G=[lin(h) for h in('#a9a49e','#c9c4bd','#857f79')]; sourcils(s,'#38302c',n)
    fl=lambda q,t,p:A(.12*np.sign(p[0]),.80,-.42-.4*float(B.ss1(.2,.8,p[1])))
    L=peigne(BO,fl,T,rng,2600,(.20,.32),(.012,.050),(.009,.014),-.55,lambda p:.62-.25*float(B.ss1(-.2,.6,p[1])),G,(.012,4.),.12)
    H=peigne(lambda x,y,z:np.minimum(z-.74,.5),lambda q,t,p:A(.10*math.sin(p[0]*9),1.,.1),T,rng,900,(.34,.46),(.006,.016),(.0042,.006),.55,.45,G,(.03,3.),.05,None,16,lambda p:.36)
    M=[lin(h) for h in('#4a423d','#7a726b','#a59e97','#c4beb7','#dad5ce')]
    return [dessous4(s,n,I,lambda x,y,z:BO(x,y,z)-.05,'#5a514c',.008,.16),teintees(L,n+'meches',I+2,rough=.5,spec=.35,M=5,fin=True),meme_encre(teintees(H,n+'poils2',I+1,rough=.5,spec=.3,M=4,fin=True),s.ch),moustache(s,rng,M,2200,.315,-.545,.62,(.098,.146),(.009,.014),.018,.0,encre=False)]
