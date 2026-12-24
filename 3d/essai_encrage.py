"""Essai du réglage « encrage » (moins de points, plus d'ombres) : avant / léger / moyen / fort, en gros plan, plan moyen et de loin.
python3 essai_encrage.py calcul [mehdi aminata tonton]      calcule 3 images par perso dans /tmp/encrage (une fois)
python3 essai_encrage.py planche SORTIE.jpg                 met en style, sans rien recalculer"""
import sys,os,pickle; D3=os.path.dirname(os.path.abspath(__file__)); D=os.environ.get('DOS','/tmp/encrage/'); os.makedirs(D,exist_ok=True); CLES=('mehdi','aminata','tonton'); PLANS=('gros','moyen','loin'); W0,H0=[int(v) for v in os.environ.get('TAILLE','540,675').split(',')]
sys.path[:0]=[D3+'/persos/groupe3',D3+'/persos/groupe2',D3+'/persos',D3]
VIS=dict(mehdi='concentration',aminata='determinee',tonton='mdr')
if __name__=='__main__' and sys.argv[1]=='calcul':
    os.chdir(D3+'/persos/groupe2'); from voir3 import *; import encrage,kevin as KV,accessoires as AC,garcons as GAR; lin=B.lin
    t=open(D3+'/../reveillon3d/salon.py').read(); i=t.index('@AC.acc\ndef moustache'); exec(t[i:t.index('lin=B.lin\n',i)])          # le tonton du Réveillon
    s=scene(12)
    for c in [x for x in sys.argv[2:] if x in CLES] or CLES:
        p=GAR.Perso(dict(TONTON,bras='v2'),1) if c=='tonton' else perso(c); k=getattr(p,'k',1.); f=p.expr(VIS[c]) if hasattr(p,'expr') else B.EXPR[VIS[c]]
        P=dict(p.c.get('pose0',{}),yaw=-.30,face=f,handl=(-.46,-.16,-3.12),elbl=(-.45,1,-.2),mainl='relax',handr=(.62,-.10,-2.30),elbr=(1,.6,-.1),mainr='relax',footl=(-.52,.06,0,0,-.18),footr=(.54,-.10,0,0,.24))
        for pl in PLANS:
            p.pose(dict(P,loc=(0,0,0)))
            if pl=='gros': cam,to,le,fo=(0,-7.6*k,9.35*k),(0,0,9.05*k),35,7.6*k
            if pl=='moyen': cam,to,le,fo=(0,-17*k,8.2*k),(0,0,7.35*k),42,17*k
            if pl=='loin': cam,to,le,fo=(4.,-52,9.),(1.5,0,5.4),46,52
            s.camera(cam,to,le); s.lights((0,0,8.5*k if pl!='loin' else 6),(0,1),.7); n=D+c+'_'+pl; cc=s.render(n+'.exr',W0,H0); cc.update(focus=fo,petit=dict(gros=0.,moyen=.6,loin=1.)[pl],persos=[encrage.infos(p,f,doux=c in FILLES)],cle=c); pickle.dump(cc,open(n+'.pkl','wb')); print(c,pl,flush=True)
        if 'suivi' in sys.argv:                                                      # les motifs suivent-ils ? la tête tourne et le buste avance
            for i in range(8): y=-.30+.09*i; p.pose(dict(P,loc=(.10*i-.35,0,0),yaw=y,head=(0,0,.05*i))); s.camera((0,-7.6*k,9.35*k),(0,0,9.05*k),35); n=D+c+'_s%d'%i; cc=s.render(n+'.exr',W0,H0); cc.update(focus=7.6*k,petit=0.,persos=[encrage.infos(p,f,doux=c in FILLES)],cle=c); pickle.dump(cc,open(n+'.pkl','wb'))
        for o in p.tout(): o.hide_render=True
        p.pose(dict(P,loc=(0,-900,0)))
COL=(('AVANT',None),('LÉGER','leger'),('MOYEN','moyen'),('FORT','fort'))
def styles():
    os.chdir(D3+'/persos/groupe2'); global np,cv2,finition,ST
    import numpy as np,cv2; import voir3 as v3; import finition; S0=dict(mehdi=.085,tonton=.10,aminata=1.); ST={c:v3.propre(v3.style(1080,1350,seuils={1:S0[c]},doux=(1,) if c=='aminata' else ())) for c in CLES}
def une(c,pl,dose,scene='nuit',**plus):
    cc=dict(pickle.load(open(D+c+'_'+pl+'.pkl','rb')),**plus); st=ST[c]
    global MES; MES={}
    if dose: cc.update(encrage=dict(dosage=dose,scene=scene),mesure={})
    cc['mesure_trait']=MES; im=finition.styler(st,D+c+'_'+pl+'.exr',cc,(1,)) if c=='aminata' else st.grade(st.load(D+c+'_'+pl+'.exr'),dict(cc,lisse=.6) if c=='tonton' else cc,3); return np.uint8(np.clip(im,0,1)*255)[...,::-1].copy(),{k:{a:float(b) for a,b in v.items()} for k,v in cc.get('mesure',{}).items()}
if __name__=='__main__' and sys.argv[1]=='planche':
    SOR=os.path.abspath(sys.argv[2]); styles(); from PIL import Image,ImageDraw,ImageFont; F=lambda n:ImageFont.truetype(D3+'/polices/Anton-Regular.ttf',n); w=560; gx=14; HT=dict(gros=600,moyen=600,loin=400); CR=dict(gros=(150,110,800),moyen=(110,130,940),loin=(150,330,620)); NP=dict(gros='GROS PLAN',moyen='PLAN MOYEN',loin='DE LOIN'); X0=70; IM=Image.new('RGB',(X0+4*(w+gx),130+3*(3*(600+gx)-200+30)),'#0b0e14'); d=ImageDraw.Draw(IM); y=130
    for j,(t,_) in enumerate(COL): d.text((X0+j*(w+gx)+w/2,66),t,font=F(70),fill='#fff',anchor='mm')
    for c in CLES:
        for pl in PLANS:
            h=HT[pl]; L=Image.new('RGB',(h,X0),'#0b0e14'); ImageDraw.Draw(L).text((h/2,X0/2),NP[pl],font=F(34),fill='#19e68c',anchor='mm'); IM.paste(L.rotate(90,expand=True),(0,y))
            for j,(t,k) in enumerate(COL): im,me=une(c,pl,k); a,b,l=CR[pl]; im=im[b:b+l*h//w,a:a+l]; IM.paste(Image.fromarray(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)[...,::-1]),(X0+j*(w+gx),y)); print(c,pl,k,me,flush=True)
            y+=h+gx
        y+=30
    IM.save(SOR,quality=94)
