"""LOUPE : persos éloignés nets (réglage choisi par Kilyan le 25/12 pour toutes les scènes avec des persos loin de la caméra).
Chaque perso est calculé seul, K fois plus grand que dans l'image, mis en style comme un perso proche, puis réduit et posé dans l'image. Visages, numéros et bords restent nets.
    Z=loupe.boites(G,cam,to,lens,L,H)                  zone de chaque perso à l'écran (G : volumes de verif_croise.py)
    loupe.rendre(s,cc,boite,L,H,T)                     après s.render de la scène entière (cc) : calcule la zone en grand -> T.exr, T.pkl
    loupe.styler(T,ids,trait,seuils,filles)            style de la zone -> T.png (couleurs + transparence, déjà réduit à la taille de l'image)
    loupe.poser(image,T)                               du plus loin au plus proche"""
import cv2,pickle,numpy as np
TAILLE=1300          # le perso (ou le duo) est calculé sur environ 1300 pixels de haut
def boites(G,cam,to,lens,L,H,marge=14):
    import verif_croise as VC; r={}
    for n,m in VC.ecran(G,cam,to,lens,L,H).items():
        y,x=np.where(m)
        if len(y): r[n]=(max(0,x.min()-marge),max(0,y.min()-marge),min(L,x.max()+marge+1),min(H,y.max()+marge+1))
    return r
def reunir(*B): B=np.array(B); return (*B[:,:2].min(0),*B[:,2:].max(0))
def rendre(s,cc,b,L,H,T,ech=16,k=None):
    x0,y0,x1,y1=[int(v) for v in b]; k=k or int(np.clip(round(TAILLE/(y1-y0)),2,8)); r=s.S.render; a=s.S.cycles.samples; s.S.cycles.samples=ech; r.use_border=r.use_crop_to_border=True; r.resolution_x,r.resolution_y=L*k,H*k; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/L,x1/L,1-y1/H,1-y0/H; r.filepath=T+'.exr'
    import bpy; bpy.ops.render.render(write_still=True); r.use_border=r.use_crop_to_border=False; s.S.cycles.samples=a; c=dict(cc,lens=cc['lens']*H/(y1-y0),centre=((L/2-x0)/(x1-x0),(H/2-y0)/(y1-y0))); pickle.dump(dict(cc=c,b=(x0,y0,x1,y1),k=k),open(T+'.pkl','wb')); return k
def peau_egale(p,ids,force=.80):
    """même couleur de peau des deux côtés : la lumière de la scène (projecteur d'un côté, ombre de l'autre) est ramenée à sa valeur moyenne sur la peau, les ombres dessinées restent"""
    i=np.round(p['Object Index']); em=p['Emission'][...,:3].sum(-1)>.0015; C=p['Combined'].copy(); al=np.maximum(p['Diffuse Color'][...,:3],0)
    for n in ids:
        m=(i//10==n)&(i%10==1)&~em
        if m.sum()<50: continue
        r=np.maximum(C[m][:,:3],0)/np.maximum(al[m],.004); l=r@np.float32([.2126,.7152,.0722]); c=np.median(r[l>=np.percentile(l,45)],0); C[m,:3]=C[m][:,:3]*(1-force)+al[m]*c*force
    p['Combined']=C; return p
def visages(im,brut,cc,idx,ids,k,force=1.7):
    """yeux, sourcils, narines et bouche repris du calcul (le style les efface de loin), puis un peu épaissis : ils survivent à la réduction"""
    h,w=idx.shape; R,T=cc['cam'][:3,:3],cc['cam'][:3,3]; fo=cc['lens']/24*h; cu,cv_=cc['centre']; l=(brut@np.float32([.2126,.7152,.0722])).astype(np.float32); l=np.clip(l,.002,1)**.45
    for q in cc['persos']:
        if q['id'] not in ids: continue
        d=(q['HD'][:3,3]-T)@R; r=1.55*float(np.linalg.norm(q['HD'][:3,0]))*fo/-d[2]; x,y=w*cu-d[0]/d[2]*fo,h*cv_+d[1]/d[2]*fo; x0,x1,y0,y1=[int(np.clip(v,0,m)) for v,m in((x-r,w),(x+r,w),(y-r,h),(y+r,h))]
        if x1-x0<9 or y1-y0<9: continue
        z=np.s_[y0:y1,x0:x1]; i=idx[z]; m=((i//10==q['id'])&((i%10<=1)|(i%10==3))).astype(np.uint8); m=cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32); L=l[z]; s=2.2*k; b=cv2.GaussianBlur(L*m,(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),.05); g=np.where(m>0,np.clip(L/np.maximum(b,.01),.15,1.),1.).astype(np.float32); g=1-(1-g)*np.clip((1-g-.13)/.17,0,1);          # seulement les vrais traits foncés : ni reflet, ni ombre douce, ni taches de rousseur
        e=cv2.erode(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k|1,k|1))); g=np.minimum(1,.35*g+.65*np.minimum(e,g)); g=g**force; g=1+(g-1)*cv2.GaussianBlur(m,(0,0),.8); im[z]=np.clip(im[z]*g[...,None],0,1)
    return im
def styler(T,ids,trait=.24,seuils={},filles=(),nettete=.55,bras=1.,visage=.55,dedans=.68,liseres=.3):
    """trait : même valeur que cc['trait'] pour l'image entière ; l'épaisseur du contour ne change pas à l'arrivée"""
    import finition; from voir3 import propre,style; q=pickle.load(open(T+'.pkl','rb')); cc,k,(x0,y0,x1,y1)=q['cc'],q['k'],q['b']; w,h=(x1-x0)*k,(y1-y0)*k; u=w/1080; st=propre(style(w,h,seuils=seuils,doux=filles)); p=st.load(T+'.exr'); p={n:(np.pad(v,[(0,max(0,h-v.shape[0])),(0,max(0,w-v.shape[1]))]+[(0,0)]*(v.ndim-2),mode='edge')[:h,:w] if isinstance(v,np.ndarray) and v.ndim>1 else v) for n,v in p.items()}          # le calcul rend parfois une zone d'un pixel de plus ou de moins
    brut=np.maximum(p['Combined'][...,:3],0).copy(); p=peau_egale(p,ids)
    cc=dict(cc,trait=max(.5,3*trait)*k/(3*u),finesse=.1,petit=0.,mince=0,bras_clairs=bras,liseres=liseres,visage=visage,dedans=dedans,decal=(w/2-w*cc['centre'][0],h/2-h*cc['centre'][1])); g=[n for n in ids if n in filles]; ch=st.load; st.load=lambda _:p
    im=st.cl(finition.styler(st,T,cc,tuple(g),3) if g else st.grade(p,dict(cc,lisse=.35),3)); st.load=ch; i=np.round(p['Object Index']); im=visages(im,brut,cc,cv2.resize(i.astype(np.float32),(w,h),interpolation=0),ids,k); m=np.isin(i//10,ids)&(i<90)|((i==97) if q.get('balle',True) else False); m=m.astype(np.uint8); d=cv2.distanceTransform(1-m,cv2.DIST_L2,5); autre=((i>=10)&(i<90)&(m==0)).astype(np.uint8); a=np.clip(1.6*k-d,0,k)/k*(1-cv2.dilate(autre,np.ones((3,3),np.uint8)))          # le perso, son contour, et presque rien du décor
    np.save(T+'_g.npy',np.uint8(im*255)) if q.get('voir') else None
    r=lambda v:cv2.resize(v.astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); al=r(a); im=r(im*a[...,None])/np.maximum(al,1e-3)[...,None]; f=cv2.GaussianBlur(im,(0,0),.8); im=np.clip(im+(im-f)*nettete*(cv2.erode((al>.98).astype(np.uint8),np.ones((3,3),np.uint8)))[...,None],0,1)
    np.savez_compressed(T+'_l.npz',im=np.float16(im),a=np.float16(al),b=(x0,y0,x1,y1)); return T
def poser(im,T):
    z=np.load(T+'_l.npz'); x0,y0,x1,y1=z['b']; a=z['a'].astype(np.float32)[...,None]; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-a)+z['im'].astype(np.float32)*a; return im
def decor(vide,couches):
    """décor net : l'image du lieu vide, avec les ombres au sol des persos. couches : [(image en style, masque des persos)], toutes en 0..1 à la taille de l'image"""
    r=np.ones_like(vide)
    for im,m in couches:
        q=np.clip((cv2.GaussianBlur(im,(0,0),1.5)+.02)/(cv2.GaussianBlur(vide,(0,0),1.5)+.02),.25,1.)
        ok=1-cv2.dilate(m.astype(np.uint8),np.ones((13,13),np.uint8)).astype(np.float32); a=q*ok[...,None]; f=q.copy(); plein=ok>0
        for s in(3,6,12,24): B=cv2.GaussianBlur(ok,(0,0),s); v=cv2.GaussianBlur(a,(0,0),s)/np.maximum(B,1e-4)[...,None]; w=(~plein)&(B>.02); f[w]=v[w]; plein|=w
        f=np.where(plein[...,None],f,1.); f=np.where(ok[...,None]>0,f,cv2.GaussianBlur(f,(0,0),2)); r=np.minimum(r,f)
    return vide*r
