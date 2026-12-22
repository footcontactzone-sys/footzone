"""Contrôle des 7 persos : python3 planche_v4.py calcul mehdi,rayan… ; python3 planche_v4.py queue ; python3 planche_v4.py planches"""
import sys,os; from garcons import *; import cv2,finition; D='/tmp/v4/'; os.makedirs(D,exist_ok=True); VUES=dict(surprise={},decu={},content={},ferme=dict(clin=1.),haut=dict(gz=1.),bas=dict(gz=-1.),profil={})
def faire(s,cle,V,cz=9.45,f=30,bord=(0,1,.22,.78)):
    p=perso(cle); st=style(seuils={1:encre(cle)},doux=(1,) if cle=='ines' else ()); k=getattr(p,'k',1.)
    for nom,ex,plus,y in V:
        p.pose(dict(loc=(0,0,0),yaw=y,face=dict(p.expr(ex),**plus))); s.camera((0,-7.6*k,cz*k),(0,0,cz*k),f); s.lights((0,0,9*k),(0,1),.60); T=D+cle+'.exr'; c=s.render(T,540,960,bord); c.update(focus=7.6*k,petit=0.); im=finition.styler(st,T,c) if cle=='ines' else st.cl(st.grade(st.load(T),c,3)); cv2.imwrite(D+'%s_%s.png'%(cle,nom),np.uint8(im*255)[440:1480,:,::-1])
    p.visible(0)
if sys.argv[1]=='calcul':
    for cle in sys.argv[2].split(','): s=scene(12); faire(s,cle,[(n,n if n in('surprise','decu','content') else 'neutre',e,-1.57 if n=='profil' else 0.) for n,e in VUES.items() if len(sys.argv)<4 or n in sys.argv[3].split(',')]); print(cle,flush=True)
elif sys.argv[1]=='queue': faire(scene(14),'ines',[('q%d'%i,'neutre',{},y) for i,y in enumerate((0,-.66,-1.57,2.6))],9.35,38)
elif sys.argv[1]=='planches':
    from PIL import Image,ImageDraw,ImageFont; ici=os.path.dirname(os.path.abspath(__file__)); F=lambda z:ImageFont.truetype(ici+'/../../../polices/Anton-Regular.ttf',z)
    def planche(titre,L,nc,cad,w,h,sortie):
        nl=-(-len(L)//nc); im=Image.new('RGB',(nc*w+(nc-1)*6,100+nl*(h+6)),'#0b0e14'); d=ImageDraw.Draw(im); d.text((im.width/2,50),titre,font=F(56),fill='#fff',anchor='mm')
        for i,(f,t) in enumerate(L):
            r=i//nc; m=len(L)-r*nc; x0=(nc-m)*(w+6)//2 if m<nc else 0; x,y=x0+(i%nc)*(w+6),100+r*(h+6); im.paste(Image.open(D+f+'.png').convert('RGB').crop(cad).resize((w,h),Image.LANCZOS),(x,y)); d.text((x+w/2,y+h-34),t,font=F(40),fill='#ffd84a',stroke_width=4,stroke_fill='#0b0e14',anchor='mm')
        im.save(ici+'/'+sortie,quality=94,subsampling=0)
    N=dict(mehdi='MEHDI',rayan='RAYAN',ancien="L'ANCIEN",yanis='YANIS',karim='KARIM',theo='THÉO',ines='INÈS'); planche('SURPRISE : VERSION RETOUCHÉE',[(c+'_surprise',t) for c,t in N.items()],3,(270,215,810,855),440,521,'v4_surprise.jpg')
    planche("QUEUE-DE-CHEVAL D'INÈS : RETOUCHE",[('ines_q%d'%i,t) for i,t in enumerate(('FACE','TROIS QUARTS','PROFIL','DOS'))],2,(0,40,1080,1000),700,622,'v4_queue.jpg')
