"""Les 20 silhouettes à la même échelle, avec la toise : python3 silhouettes.py SORTIE.jpg [clés]"""
import sys,math; from moteur import *; import cv2; from PIL import Image,ImageDraw,ImageFont
W_,H_=2160,3840; AA=2; ANT=D3+'/polices/Anton-Regular.ttf'; PX=745/1.95/5.6667*.98                                    # pixels par unité (10,2 unités = 1,80 m)
NOMS=dict(ancien="L'ANCIEN",yanis='YANIS',ines='INÈS',karim='KARIM',theo='THÉO',enzo='ENZO',kevin='KÉVIN',lucas='LUCAS',moussa='MOUSSA',jordan='JORDAN',sofiane='SOFIANE',aminata='AMINATA',nassim='NASSIM',ibrahim='IBRAHIM',linh='LINH',chloe='CHLOÉ',fatou='FATOU',samira='SAMIRA',wei='WEI',mathis='MATHIS')
POSES=dict(kevin=dict(handr=(1.45,-.55,-2.55),elbr=(1,.8,-.2)),theo=dict(mainl='poing',handl=(-.75,-.2,-3.05)),sofiane=dict(handl=(-1.35,-.3,-2.75),handr=(1.35,-.3,-2.75),footl=(-.85,.06,0,0,-.3),footr=(.85,.06,0,0,.3)),moussa=dict(footl=(-.75,.06,0,0,-.25),footr=(.75,.06,0,0,.25)),ibrahim=dict(handr=(.75,-.1,-3.)),fatou=dict(handl=(-.62,.05,-2.0),elbl=(-1,.5,0),mainl='poing'))
YAW=dict(ines=-.95,enzo=-1.0,aminata=-1.0,chloe=-1.0,mathis=-1.0,nassim=-1.15,linh=-.8,moussa=-.6)      # tournés pour montrer ce qui les distingue
def bandes(s,yaw):
    m=np.zeros((900*AA,440*AA),np.uint8); q=PX*AA
    for o in s.tout():
        if o.hide_render or len(o.data.polygons)<1: continue
        M=np.array(o.matrix_world); V=B.getv(o)@M[:3,:3].T+M[:3,3]
        if abs(V[:,0]).max()>6: raise SystemExit('point égaré '+o.name)
        P=np.stack([220*AA+V[:,0]*q,880*AA-V[:,2]*q],1); me=o.data; n=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',n); ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); k=0
        F=ix.reshape(-1,4) if (n==4).all() else [f for f in np.split(ix,np.cumsum(n)[:-1])]
        for f in F: cv2.fillConvexPoly(m,np.int32(P[f]*16),255,cv2.LINE_8,4)
    return cv2.resize(m,(440,900),interpolation=cv2.INTER_AREA)
COUL=('#22c55e','#ff7a1a','#38bdf8','#ff2e88'); hx=lambda h:np.float32([int(h[i:i+2],16) for i in(1,3,5)])
if __name__=='__main__':
    im=Image.new('RGB',(W_,H_),'#0c0f14'); d=ImageDraw.Draw(im); F=lambda z:ImageFont.truetype(ANT,z); d.text((W_/2,92),'LES 20 PERSOS · SILHOUETTES',font=F(92),fill='#ffffff',anchor='mm'); LG=900; Y0=175; todo=sys.argv[2:] or sum(GROUPES,()); poses=[]
    for g,G in enumerate(GROUPES):
        y=Y0+g*LG; sol=y+LG-112; d.rectangle([0,y+12,W_,sol],fill=tuple(int(v) for v in hx(COUL[g])*.90+20)); d.rectangle([0,sol,W_,y+LG+6],fill='#0c0f14')
        for t in(1.60,1.70,1.80,1.90): yy=sol-t*5.6667*PX; d.line([(92,yy),(W_,yy)],fill=tuple(int(v) for v in hx(COUL[g])*.62),width=3); d.text((50,yy),('%.2f'%t).replace('.',','),font=F(30),fill='#0c0f14',anchor='mm')
        poses.append(sol)
    a=np.array(im).astype(np.float32); import bpy
    for g,G in enumerate(GROUPES):
        for i,cle in enumerate(G):
            if cle not in todo: continue
            bpy.ops.wm.read_factory_settings(use_empty=True); c=fiche(cle); p=Perso(c,1); y=YAW.get(cle,-.45); p.pose(dict(dict(loc=(0,0,0),yaw=y,face={},footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22),handl=(-.62,-.12,-3.08),handr=(.62,-.12,-3.08)),**POSES.get(cle,{}))); m=bandes(p,y).astype(np.float32)[...,None]/255; h=max((np.array(o.matrix_world)@np.c_[B.getv(o),np.ones(len(B.getv(o)))].T)[2].max() for o in [p.face.head])/5.6667; print(cle,'crâne à %.2f m'%h,flush=True)
            x0=int(100+i*412+206-220); y0=int(poses[g]-880); r=a[y0:y0+900,x0:x0+440]; k=r.shape[1]; r[:]=r*(1-m[:,:k])+hx('#0b0820')*m[:,:k]
    im=Image.fromarray(np.uint8(a)); d=ImageDraw.Draw(im); n=0
    for g,G in enumerate(GROUPES):
        for i,cle in enumerate(G): n+=1; c=fiche(cle); x=100+i*412+206; d.text((x,poses[g]+40),'%d. %s'%(n,NOMS[cle]),font=F(46),fill='#ffffff',anchor='mm'); d.text((x,poses[g]+86),('%.2f m · %d ans'%(c['taille'],c['age'])).replace('.',','),font=F(31),fill=COUL[g],anchor='mm')
    im.save(sys.argv[1],quality=93)
