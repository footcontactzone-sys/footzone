"""Vidéo 4 s : un seul décor calculé par plan, persos par-dessus, caméra au montage. Reprend là où il s'est arrêté.
python3 video5.py DOSSIER LARGEUR [images] [--minutes 8]   largeur 540 = test, 720 = HD. S'arrête proprement après le temps donné ; relancer la même commande pour continuer."""
import sys,time as _t; T0=_t.time(); MAXI=1e9
if '--minutes' in sys.argv: q=sys.argv.index('--minutes'); MAXI=60*float(sys.argv[q+1]); del sys.argv[q:q+2]
from plans5 import *; import film5 as F; from nettoie_decor import nettoie
os.makedirs(D,exist_ok=True); PL=plans(); LISTE=[(p,i,I) for p in PL for i,I in enumerate(p['images'])]; K=eval('list(%s)'%sys.argv[3]) if len(sys.argv)>3 else range(48)
sys.stdout.reconfigure(line_buffering=True)
# retards des tissus : une seule simulation par perso, relue à chaque image
def sim(a,T): T=sorted(set(float(t) for t in T)); return a.simule(-14.,max(T)+.02,T)
LAG={'m':sim(m,[I['tm'] for p,_,I in LISTE if p['nom']!='5']),'r':sim(r,[I['tr'] for p,_,I in LISTE]),'f':sim(M5[0],[I['tm'] for p,_,I in LISTE if p['nom']=='5'])}
class Rejoue:                                                                                  # donne le retard déjà calculé à film5.poser
    def __init__(s,a,q): s.__dict__.update(a=a,q=q)
    def __getattr__(s,n): return getattr(s.a,n)
    def simule(s,t0,t1,c): return {c[0]:LAG[s.q][c[0]]}
F.m,F.r,F.M5=Rejoue(m,'m'),Rejoue(r,'r'),(Rejoue(M5[0],'f'),M5[1])
def rendre(W_,H_,bord,ech):
    s.S.cycles.samples=ech; c=s.render(D+'/_x.exr',W_,H_,bord); P=lire(D+'/_x.exr')
    if P['Combined'].shape[:2]!=(H_,W_): raise SystemExit('taille %s'%(P['Combined'].shape,))
    return P,c
def cam_decor(vis):
    for o in DEC: o.hide_render=False; o.visible_camera=vis
def voir(q,balle): s.M.visible('m' in q); s.R.visible('r' in q); s.E.ball.hide_render=not balle
def bord_persos(v,W_,H_,qui,balle=True):
    M_=np.array(s.cam.matrix_world); r_,up,d=M_[:3,0],M_[:3,1],-M_[:3,2]; k=v['lens']/24*H_; P=[]
    if balle: c=np.array(s.E.ball.matrix_world.translation); P+=[c+A(*q)*RB for q in np.ndindex(2,2,2)]+[c-A(*q)*RB for q in np.ndindex(2,2,2)]
    for a,q in((s.M,'m'),(s.R,'r')):
        if q in qui: P+=[p for o in a.tout() if not o.hide_render for p in (getv(o)[::40]@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3])]
    P=np.array(P)-v['cam']; z=P@d; ok=z>.4; x=W_/2+P[ok]@r_/z[ok]*k; y=H_/2-P[ok]@up/z[ok]*k; m_=6
    return tuple(float(np.clip(q,0,1)) for q in((x.min()-m_)/W_,(x.max()+m_)/W_,1-(y.max()+m_)/H_,1-(y.min()-m_)/H_))
def par_dessus(dec,P):
    """persos (avec transparence) posés sur le décor, couche par couche"""
    a=np.clip(P['Combined'][...,3:4],0,1); pl=a[...,0]>.5; R={}
    for k in dec:
        if k=='Combined': R[k]=np.concatenate([P[k][...,:3]+dec[k][...,:3]*(1-a),np.maximum(a,dec[k][...,3:4])],-1)
        elif k in P: R[k]=np.where(pl if dec[k].ndim==2 else pl[...,None],P[k],dec[k])
    return R
# ---------------------------------------------------------------- décors (un par plan)
def ombre_(v,qui,W_,H_): F.w,F.h=W_,H_; o=F.ombre(v,qui); F.w,F.h=w,h; return o
def cadre_cam(v): s.camera(v['cam'],v['to'],v['lens'],v.get('roulis',0.)); return np.array(s.cam.matrix_world)
def sauve(f,**k): np.savez(f[:-4]+'_tmp.npz',**k); os.rename(f[:-4]+'_tmp.npz',f)      # un calcul coupé ne laisse pas de fichier abîmé
def decor_fixe(nom,v,W_,H_,bord=None):
    f='%s/decor%s.npz'%(D,nom)
    if not os.path.exists(f):
        t=time.time(); cadre_cam(v); lumiere(v); voir('',False); cam_decor(True); P,_=rendre(W_,H_,bord,28); P=nettoie(P); sauve(f,**{k:q.astype(np.float32 if k in('Depth','Object Index') else np.float16) for k,q in P.items()}); print('DECOR',nom,round(time.time()-t,1),'s')
    return {k:q.astype(np.float32) for k,q in np.load(f).items()}
class DecorMobile:
    """plan 1 : la caméra recule avec Mehdi. Le décor est calculé une fois (vue large + pelouse vue du dessus) puis replacé en 3D pour chaque image"""
    LARG=.60
    def __init__(z):
        v=vue1(11); z.v=dict(v,lens=v['lens']*z.LARG); z.w=int(w/z.LARG*1.0)//2*2; z.h=z.w*16//9; z.P=decor_fixe('1',z.v,z.w,z.h); z.M=cadre_cam(z.v)
        f=D+'/pelouse1.npz'; c=(vue1(0)['to']+vue1(11)['to'])/2; q=vue1(5)['cam']; z.L=64.; z.n=1700
        if not os.path.exists(f):
            t=time.time(); lumiere(vue1(5)); voir('',False); cam_decor(True); mid=(vue1(5)['cam']*.6+vue1(5)['to']*.4); C=s.cam.data; C.type='ORTHO'; C.ortho_scale=z.L; s.cam.matrix_world=Matrix.Translation((mid[0],mid[1],3.)); P,_=rendre(z.n,z.n,None,10); C.type='PERSP'; sauve(f,mid=mid,**{k:P[k].astype(np.float32) for k in('Combined','Diffuse Color','Object Index','Emission')}); print('PELOUSE',round(time.time()-t,1),'s')
        z.G={k:q for k,q in np.load(f).items()}
        yy,xx=np.mgrid[0:z.h,0:z.w]; k=z.v['lens']/24*z.h; d=z.P['Depth']; gr=np.isin(np.round(z.P['Object Index']),(93,94)).astype(np.uint8); gr=cv2.morphologyEx(gr,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))>0; d=np.where(gr,cv2.blur(cv2.erode(d,np.ones((13,13),np.uint8)),(9,9)),d)      # grillage : une seule nappe, sinon il grésille
        a=z.P['Combined'][...,3]>.5; d_=np.where(a,d,1e4).astype(np.float32); z.ok=a&(d<900)&~((d>1.12*cv2.erode(d_,np.ones((5,5),np.uint8)))&~gr);                      # bords mélangés devant/derrière : jetés (sinon contour fantôme)
        X=np.stack([(xx+.5-z.w/2)/k*d,-(yy+.5-z.h/2)/k*d,-d],-1)[z.ok]; z.X=X@z.M[:3,:3].T+z.M[:3,3]; z.src=np.flatnonzero(z.ok); sol=(np.round(z.P['Object Index'])==90)[z.ok]; print('sol : hauteur mesurée',round(float(np.median(z.X[sol,2])),3),'(doit être 0)')
    def image(z,v):
        M_=cadre_cam(v); k=v['lens']/24*h; q=(z.X-M_[:3,3])@M_[:3,:3]; d=-q[:,2]; ok=d>.5; x=w/2+q[:,0]/np.maximum(d,.5)*k; y=h/2-q[:,1]/np.maximum(d,.5)*k; ok&=(x>-1)&(x<w+1)&(y>-1)&(y<h+1); o=np.flatnonzero(ok); o=o[np.argsort(-d[o])]; buf=np.full((h+3)*(w+3),-1,np.int64); prof=np.full((h+3)*(w+3),1e9,np.float32)
        for dx,dy in((1,1),(0,1),(1,0),(0,0)):                                                         # chaque point couvre 2x2 pixels, le plus proche gagne
            i=(np.floor(y[o]-.5).astype(int)+1+dy)*(w+3)+np.floor(x[o]-.5).astype(int)+1+dx
            dd=d[o].astype(np.float32); t=np.full_like(prof,1e9); b=np.full_like(buf,-1); b[i]=o; t[i]=dd; m_=t<prof*.985; buf[m_]=b[m_]; prof[m_]=t[m_]
        buf=buf.reshape(h+3,w+3)[1:h+1,1:w+1]; prof=prof.reshape(h+3,w+3)[1:h+1,1:w+1]
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); R=np.stack([(xx+.5-w/2)/k,-(yy+.5-h/2)/k,-np.ones_like(xx)],-1)@M_[:3,:3].T; ds=np.where(R[...,2]<-1e-5,-v['cam'][2]/np.minimum(R[...,2],-1e-5),1e9); gx=v['cam'][0]+R[...,0]*ds; gy=v['cam'][1]+R[...,1]*ds
        src=np.where(buf>=0,z.src[np.maximum(buf,0)],-1); ciel=src<0; out={}; idxs=np.round(z.P['Object Index']).ravel()[np.maximum(src,0)]; sol_=(ds<400)&(ciel|(idxs==90)|(prof>ds*1.02))
        trou=ciel&~sol_&(cv2.erode(ciel.astype(np.uint8),np.ones((9,9),np.uint8))==0)                                        # petits trous : on prend le voisin
        if trou.any(): _,lab=cv2.distanceTransformWithLabels(ciel.astype(np.uint8),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL); L=np.zeros(lab.max()+1,np.int64); L[lab[~ciel]]=src[~ciel]; src=np.where(trou,L[lab],src)
        # trou laissé par un objet proche (projecteur) : on prolonge l'immeuble derrière, sauf si c'était vraiment du ciel
        imm=(src>=0)&(idxs>=100); vide=(src<0)&~sol_
        if vide.any() and imm.any():
            _,lab=cv2.distanceTransformWithLabels((~imm).astype(np.uint8),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL); L=np.zeros(lab.max()+1,np.int64); L[lab[imm]]=src[imm]; Lp=np.zeros(lab.max()+1,np.float32); Lp[lab[imm]]=prof[imm]; dl=Lp[lab]; W4_=v['cam']+R*dl[...,None]; q=(W4_-z.M[:3,3])@z.M[:3,:3]; kp=z.v['lens']/24*z.h; dq=np.maximum(-q[...,2],.1); ui=(z.w/2+q[...,0]/dq*kp).astype(int); vi=(z.h/2-q[...,1]/dq*kp).astype(int); in_=(ui>=0)&(ui<z.w)&(vi>=0)&(vi<z.h); ui,vi=np.clip(ui,0,z.w-1),np.clip(vi,0,z.h-1)
            devant=cv2.dilate(((z.P['Combined'][...,3]>.5)&(np.round(z.P['Object Index'])>90)&(np.round(z.P['Object Index'])<100)).astype(np.uint8),np.ones((7,7),np.uint8))>0; cache=vide&in_&devant[vi,ui]&(z.P['Depth'][vi,ui]<dq*.92); src=np.where(cache,L[lab],src); prof=np.where(cache,dl,prof); trou=trou|cache
        dp=np.where(prof<1e8,prof,60.); W3=v['cam']+R*(dp[...,None]) ; q=(W3-z.M[:3,3])@z.M[:3,:3]; kp=z.v['lens']/24*z.h; dq=np.maximum(-q[...,2],.1); up_,vp=(z.w/2+q[...,0]/dq*kp-.5).astype(np.float32),(z.h/2-q[...,1]/dq*kp-.5).astype(np.float32); lis=(src>=0)&~trou
        for n,p in z.P.items(): f=p.reshape(-1,*p.shape[2:]); q=f[np.maximum(src,0)].copy(); q[src<0]=0; out[n]=q
        for n in('Combined','Diffuse Color','Emission'): out[n]=np.where(lis[...,None],cv2.remap(z.P[n],up_,vp,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),out[n])
        out['Depth']=np.where(src<0,1e4,np.where(sol_,ds,np.where(prof<1e8,prof,out['Depth']))).astype(np.float32); mid=z.G['mid']; u=((gx-mid[0])/z.L+.5)*z.n-.5; t_=(.5-(gy-mid[1])/z.L)*z.n-.5; dans=sol_&(((u>1)&(u<z.n-2)&(t_>1)&(t_<z.n-2))|(src<0))
        for n in('Combined','Diffuse Color'): q=cv2.remap(z.G[n],u.astype(np.float32),t_.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); out[n]=np.where(dans[...,None],q,out[n])
        out['Object Index']=np.where(dans,90,out['Object Index']); out['Emission']=np.where(dans[...,None],0,out['Emission']); out['Normal']=np.where(dans[...,None],A(0,0,1),out['Normal']); out['Combined'][...,3]=np.where(sol_,1,out['Combined'][...,3]); return {k:q.astype(np.float32) for k,q in out.items()}
if __name__=='__main__':
    T=[]; B4=None; mob=None
    for k in K:
        p,i,I=LISTE[k]; f='%s/%03d.pkl'%(D,k)
        if os.path.exists(f) or any(os.path.exists('%s/s%03d.%s'%(D,k,e)) for e in('png','jpg')): continue
        n=p['nom']; prev=1.35*(T[-1] if T else 75*(w/720)**2)+(0 if os.path.exists('%s/decor%s.npz'%(D,n)) else 260*(w/720)**2)+(0 if n!='1' or os.path.exists(D+'/pelouse1.npz') else 120)          # durée prévue de cette image (+ son décor s'il manque)
        if time.time()-T0+prev>MAXI: print('PAUSE : relancer la même commande, prochaine image',k); break
        t0=time.time(); poser(I); fen=None
        if n=='4':
            if B4 is None: B4=base4(); W4=fenetres(B4)
            v=B4; W_=int(w*1.065)*2; H_=W_*16//9; fen=W4[i]; I['cam_']=v['cam']
        else: W_,H_=w,h; v=I['vue'](F.m,F.r) if callable(I['vue']) else I['vue']; I['cam_']=v['cam']
        poser(I); av=I.get('avant',''); qui=''.join(q for q in I['qui'] if q!=av)
        # --- décor
        t1=time.time()
        if n=='1': mob=mob or DecorMobile(); poser(I); dec=mob.image(v)
        elif n=='4':
            y0=min(q[1] for q in W4)/1920; y1=max(q[1]+1920/q[2] for q in W4)/1920; dec=decor_fixe('4',v,W_,H_,(0,1,max(0,1-y1-.01),min(1,1-y0+.01)))
        else:
            I0=dict(p['images'][len(p['images'])//2]); I0['cam_']=v['cam']; poser(I0); v0=I0['vue'](F.m,F.r) if callable(I0['vue']) else I0['vue']
            if n=='5': v0=p.setdefault('v0',v0); v=v0
            dec=decor_fixe(n,v0,W_,H_); poser(I)
        # --- persos
        cadre_cam(v); lumiere(v); cam_decor(False); voir(qui,True); P,c=rendre(W_,H_,bord_persos(v,W_,H_,qui),16); full=par_dessus(dec,P); full['Ombre']=ombre_(v,qui,W_,H_); R={'plein':full}; pb=np.array(s.E.ball.matrix_world.translation); pd=min((points_pied(s.M,sd,(F.M5[0] if n=='5' else F.m).P(float(I['tm']))) for sd in(-1,1)),key=lambda V:np.linalg.norm(V-pb,axis=1).min()); q_=pd[np.linalg.norm(pd-pb,axis=1).argmin()]; bal=(*cadrage.PX(v,[q_ if I.get('fx')=='flash' else pb])[0],1.)      # flash : éclat au point de contact pied-ballon
        if I.get('flou_fond'): R['fond']=dict(dec,Ombre=np.zeros((H_,W_),np.float32))
        if av: voir(av,False); R['avant']=dict(rendre(W_,H_,bord_persos(v,W_,H_,av,False),12)[0]); R['avant']['Ombre']=np.zeros((H_,W_),np.float32)
        lens=v['lens']; sh=(0.,0.)
        if fen:                                                                                     # recadrage du plan 4 : panoramique + zoom au montage
            x0,y0,kz=fen; g=W_/1080; e_=1080/w; M_=np.float32([[1/kz*e_*g,0,x0*g],[0,1/kz*e_*g,y0*g]]); z=lambda a,m_:cv2.warpAffine(a,M_,(w,h),flags=m_|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
            R['plein']={q:z(a.astype(np.float32),cv2.INTER_LINEAR if q in('Combined','Diffuse Color','Emission','Ombre') else cv2.INTER_NEAREST) for q,a in full.items()}; bal=((bal[0]-x0)*kz,(bal[1]-y0)*kz,bal[2]); lens=lens*kz; sh=((x0+540/kz-540)*kz,(y0+960/kz-960)*kz)
        foc=I['focus'] if 'focus' in I else float(np.linalg.norm(np.array(s.M.B['pelvis']@Vector((0,0,5.4)))-v['cam'])); c.update(lens=lens,decal=sh,focus=foc,petit=I.get('petit',1.),lisse=I.get('lisse',0.),t=k/12,fx={q:I[q] for q in('flou_fond','flou_avant','fx') if I.get(q)},balle=bal,v=v,plan=n,i=i)
        pickle.dump(({a:{q:u.astype(np.float32 if q in('Depth','Object Index') else np.float16) for q,u in b_.items()} for a,b_ in R.items()},c),open(f+'_','wb'),4); os.rename(f+'_',f); T.append(time.time()-max([t0]+[os.path.getmtime(q) for q in('%s/decor%s.npz'%(D,n),D+'/pelouse1.npz') if os.path.exists(q)])); print('IMG',k,'plan',n,'t',round(I['tm'],2),round(T[-1],1),'s')
    else: print('FINI : toutes les images demandées sont là')
    if T: print('MOYENNE',round(np.mean(T),1),'s sur',len(T))
