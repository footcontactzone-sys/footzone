"""City blindé avec les 22 persos, sans double, style normal (encrage moyen, trait fin). Même cadrage que city_vide.
Mehdi n'est PAS dans l'image (il arrive dans la vidéo) : à sa place, un figurant de dos.
python3 match22.py geo [cles…]       volumes de chacun dans sa pose (gardés dans /tmp/m22)
python3 match22.py verif             personne ne se traverse, ballons compris : OBLIGATOIRE avant le rendu
python3 match22.py couche K [div] [ech]   rend une couche (0 à 3 : 7 persos au plus par couche, la mémoire ne tient pas tout le monde)
python3 match22.py vide [div] [ech]       le city vide, même décor
python3 match22.py style SORTIE.jpg [vide]   met en style et assemble les couches selon la profondeur"""
import sys,os; I_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[I_+'/../persos/groupe4',I_+'/../persos/groupe3',I_]
import voir3 as V3; from voir3 import propre; import match as M; from match import *; import verif_croise as VC,encrage,pickle,loupe
D='/tmp/m22/'; os.makedirs(D,exist_ok=True); L,H=1080,1920; TR,FI,TM=.24,.50,.35          # contour, plus fin que 2 pixels permis (persos petits), points du décor
M.JOUEURS[:]=[q[:6] if q[0]!='lucas' else q[:5]+((-.10,6.),) for q in M.JOUEURS[:10]]; M.JOUEURS[:]=[('ines',-15.5,-6.,'orange','trot',(.80,3.)) if q[0]=='ines' else ('enzo',11.,-16.,'orange','trot',(-.80,3.6)) if q[0]=='enzo' else q for q in M.JOUEURS]+[('bilal',24.5,40.,'sans','trot',(-.45,11.))]
DEVANT=[('kevin',-9.3,-45.5,'devant','chips',None),('figurant',7.4,-45.5,'devant','regarde',None)]
ATTENTE=[('sofiane',-23.4,55.4,.30,'assis'),('wei',-17.9,56.2,.10,'assis'),('ravi',-14.1,57.0,1.20,'parle'),('hugo',-10.6,57.0,-1.15,'ecoute'),('nassim',-4.4,58.6,.10,'adosse'),('ibrahim',12.0,56.0,-.05,'croises'),('mathis',15.7,57.0,-.05,'heure'),('samira',19.4,55.6,-.25,'ballon2'),('aminata',22.9,56.6,-.60,'ecoute')]
TOUS=[(q[0],)+tuple(q[1:]) for q in M.JOUEURS]+DEVANT+[(a[0],a[1],a[2],'attente',a[4],a[3]) for a in ATTENTE]
COUCHES=[[c for c in('jordan','moussa','ines','enzo','lucas','ancien')],['yanis','karim','rayan','theo','bilal'],['nassim','wei','ravi','hugo','sofiane'],['ibrahim','mathis','samira','aminata'],['kevin','figurant']]
H_=dict(handl=(-.46,-.24,-2.15),handr=(.46,-.24,-2.15)); CORR=dict(moussa=dict(handr=(.98,.50,-2.05),elbr=(.6,1,-.1),handl=(-2.05,.05,-1.55),elbl=(-.4,.6,-.9),mainl='ouverte',handdl=(-.85,.05,-.35),handxl=(.25,-.85,.3)),hugo=H_,sofiane=dict(handl=(.10,-2.05,-1.22),handr=(-.05,-2.20,-1.05)),aminata=dict(handl=(-.52,-.24,-2.15),handr=(.52,-.24,-2.15)),wei=dict(handr=(-.05,-2.0,-1.20)),ibrahim=dict(handr=(-.42,-.80,-1.42),handl=(.46,-.95,-1.05)))                                                                            # petites corrections de pose par perso
def monter(s,c,ident):
    """pose le perso, lui met sa chasuble et son ballon ; renvoie (perso, visage, volumes)"""
    q=next(q for q in TOUS if q[0]==c); _,x,y,eq,act,cr=q; p=perso(c,ident); p.k=getattr(p,'k',1.); CO={}; R=lambda al:CO.setdefault(al,None) or CO.__setitem__(al,Coureur(p,c,al)) or CO[al]; n0=set(bpy.data.objects.keys())
    if act=='regarde': yb=vers(x,y); P=base(yaw=yb+.10,chest=(.03,0,.02),footl=(-.62,.10,0,0,-.22),footr=(.66,-.18,0,0,.26),handl=(-.42,-.16,-2.12),elbl=(-1,.35,-.05),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3),handr=(.60,-.10,-3.05),mainr='relax'); P.update(loc=(x,y,0),head=(.0,0,.0),face=p.expr('neutre'))
    else: P=pose(p,R,c,x,y,cr if eq=='attente' else 0.,act,None if eq=='attente' else cr)
    if act=='ballon2': P.update(chemin.BRAS_BALLON2)
    if eq in('orange','sans') and act!='chips':                                    # regard : la tête reste lisible (trois quarts ou profil), les yeux finissent le chemin jusqu'au ballon
        h=list(P['head']); t=P['yaw']+P['chest'][2]; v=vers(x,y); v=t+(v-t+np.pi)%(2*np.pi)-np.pi
        if c in('ines','enzo','lucas'): h[2]=float(np.clip(t+h[2],-.95,.95)-t); P['head']=tuple(h)
        if c=='karim': h[0]-=.24; P['head']=tuple(h)                              # menton relevé : on voit ses yeux sous les boucles
        P['face']=dict(P['face'],gx=float(np.clip((v-t-h[2])*1.3,-1,1)))
    if c=='lucas': montre(p)          # avant la pose : elle suit le poignet
    P.update(CORR.get(c,{})); p.pose(P); G={}; g=VC.capture(p)
    if act=='ballon2':
        garde=s.E.ball.matrix_world.copy(); chemin.ballon_sous_le_bras(p,s,P,centre=chemin.CENTRE2); b=s.E.ball.copy(); bpy.context.scene.collection.objects.link(b); G['ballon de '+c]=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64,tenu=c); s.E.ball.matrix_world=garde
    if eq=='orange':
        for o in p.tout():
            if 'chasuble' in o.name: o.hide_render=True
        chasuble(p); g['parts']+=[(o.name.split('.')[0][len(p.n):],)+VC._maille(o) for o in bpy.data.objects if o.name not in n0 and 'chasub' in o.name and not o.hide_render]
    G[c]=g; return p,P['face'],G
def duos(C):
    """persos calculés ensemble quand ils se touchent à l'écran"""
    G=[('jordan','moussa'),('ravi','hugo'),('ibrahim','mathis','samira','aminata')]; return [g for g in G if g[0] in C]+[(c,) for c in C if not any(c in g for g in G)]
def alleger(p):
    for o in p.tout():
        if o.hide_render: bpy.data.objects.remove(o)
    p.skinned.clear(); p.lisse={}; p.dtop=p.dbas=None; bpy.data.orphans_purge(do_recursive=True)
if __name__=='__main__':
    q=sys.argv[1]
    if q=='geo':
        s=scene(1); s.ball((BALLE[0],BALLE[1],.64),(.4,.2,.6)); city.coupe_devant(s); VC.sauve(VC.objets([o for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and o.name.split('.')[0] in('grille',)]+[o for o in s.E.goal2] if hasattr(s.E,'goal2') else [o for o in bpy.data.objects if o.name.split('.')[0]=='grille']),D+'decor.npz')
        for c in sys.argv[2:] or [q_[0] for q_ in TOUS]:
            p,f,G=monter(s,c,1)
            for n,g in G.items():
                if 'centre' in g: np.save(D+n.replace(' ','_')+'.npy',g['centre'])
                else: VC.sauve(g,D+c+'.npz')
            for o in p.tout(): bpy.data.objects.remove(o)
            for o in [o for o in bpy.data.objects if 'chasub' in o.name]: bpy.data.objects.remove(o)
            p.skinned.clear(); bpy.data.orphans_purge(do_recursive=True); print(c,flush=True)
    elif q=='verif':
        G={c[0]:VC.charge(D+c[0]+'.npz') for c in TOUS}; G['ballon du match']=VC.boule((*BALLE,.64)); G['ballon de samira']=VC.boule(np.load(D+'ballon_de_samira.npy'),.64,tenu='samira'); G['grillage']=VC.charge(D+'decor.npz'); G['grillage']['sorte']='objet'; r=VC.verifie(G,mini=1.); raise SystemExit(len(r))
    elif q in('couche','vide'):
        a=[int(v) for v in sys.argv[2:]]; k=a.pop(0) if q=='couche' else 9; div,ech=(a+[2,20])[:2] if len(a)<2 else a[:2]; s=scene(ech); city.lumiere(s); s.ball((BALLE[0],BALLE[1],.64),(.4,.2,.6)); O=[]; se={}
        for i,c in enumerate(COUCHES[k] if k<9 else []):
            if os.environ.get('SEULS') and c not in os.environ['SEULS'].split(','): continue
            p,f,_=monter(s,c,i+1); se[i+1]=encre(c); O.append(encrage.infos(p,f)); loin=next(t for t in TOUS if t[0]==c)[2]
            for o in p.face.parts:
                if any(o.name.split('.')[0].endswith(z) for z in('dh','db','fond')): o.pass_index=(i+1)*10+1
            Pc=A(*city.CADRE[0]); p.yeux_camera(Pc) if hasattr(p,'HD') else None; V3.B.YX.cote_cache(p,Pc) if hasattr(V3.B,'YX') else __import__('yeux').cote_cache(p,Pc); p.on=False          # yeux réglés avant d'alléger les volumes
            if loin>45: [leger(o,.75) for o in p.tout() if not o.hide_render]          # presque aucun allègement : les visages sont calculés en grand
            alleger(p); print(c,flush=True)
        T=D+'c%d'%k; cam,to,lens=city.CADRE; s.camera(cam,to,lens); cc=s.render(T+'.exr',L//div,H//div); d=float(np.linalg.norm(A(*cam)-A(*to))); cc.update(focus=d,petit=.8,mince=70,recul=d,encrage=dict(scene='nuit'),persos=O,seuils=se,filles=tuple(i+1 for i,c in enumerate(COUCHES[k] if k<9 else []) if c in V3.FILLES)); pickle.dump(cc,open(T+'.pkl','wb')); print('fini',flush=True)
        if k<9:                                                                    # chaque perso recalculé seul, en grand (loupe.py) : visages, numéros et bords nets
            Z=loupe.boites({c:VC.charge(D+c+'.npz') for c in COUCHES[k]},cam,to,lens,L,H)
            for g in duos([c for c in COUCHES[k] if not os.environ.get('SEULS') or c in os.environ['SEULS'].split(',')]):
                b=loupe.reunir(*[Z[c] for c in g]); n=loupe.rendre(s,cc,b,L,H,D+'l_'+g[0]); q_=pickle.load(open(D+'l_%s.pkl'%g[0],'rb')); q_['ids']=[COUCHES[k].index(c)+1 for c in g]; pickle.dump(q_,open(D+'l_%s.pkl'%g[0],'wb')); print('loupe',g,b,n,flush=True)
    elif q=='loupe1':
        T=D+'l_'+sys.argv[2]; q_=pickle.load(open(T+'.pkl','rb')); c_=q_['cc']; c_.update(trames=TM,lumiere=(-.50,-.80,.55)); pickle.dump(q_,open(T+'.pkl','wb')); loupe.styler(T,q_['ids'],TR,c_['seuils'],c_['filles']); print('style',sys.argv[2],flush=True)
        for x0,y0,x1,y1 in dict(kevin=[(54,166,69,193)]).get(sys.argv[2],()):          # petit gribouillis d'encre dans un pli du coude
            z=dict(np.load(T+'_l.npz')); im=np.uint8(np.clip(z['im'],0,1)*255); m=np.zeros(im.shape[:2],np.uint8); m[y0:y1,x0:x1]=1; z['im']=np.float16(cv2.inpaint(im,m,4,cv2.INPAINT_TELEA)/255); np.savez_compressed(T+'_l.npz',**z)
    elif q=='monte':                                                               # monte SORTIE.png [couches, ex. 0,1] : décor vide + ombres + persos nets, du plus loin au plus proche
        lire=lambda f:np.float32(cv2.imread(f)[...,::-1])/255; ks=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else list(range(len(COUCHES))); C_=[]
        for k in ks: C_.append((lire(D+'s%d.png'%k),cv2.resize(np.load(D+'z%d.npz'%k)['m'].astype(np.uint8),(L,H),interpolation=0)))
        im=loupe.decor(lire(D+'s9.png'),C_); Y_={t[0]:t[2] for t in TOUS}; fait=[c for k in ks for c in COUCHES[k] if os.path.exists(D+'l_%s_l.npz'%c)]
        for c in sorted(fait,key=lambda c:-Y_[c]): im=loupe.poser(im,D+'l_'+c)
        st=style(L,H); cc=pickle.load(open(D+'c9.pkl','rb')); cc['trames']=TM; p=st.load(D+'c9.exr')
        for h in city.HALOS: im=halo(st,im,p,cc,L,H,*h)
        cv2.imwrite(sys.argv[2],np.uint8(np.clip(im,0,1)*255+.5)[...,::-1]); print(sys.argv[2])
    elif q=='style1':
        import finition; k=int(sys.argv[2]); T=D+'c%d'%k; cc=pickle.load(open(T+'.pkl','rb')); cc.update(trait=TR,finesse=FI,trames=TM,lumiere=(-.50,-.80,.55)); F=cc['filles']; st=propre(style(L,H,seuils=cc['seuils'],doux=F)); im=st.cl(finition.styler(st,T+'.exr',cc,F,3) if F else st.grade(st.load(T+'.exr'),dict(cc,lisse=.6),3)); p=st.load(T+'.exr')
        cv2.imwrite(D+'s%d.png'%k,np.uint8(np.clip(im,0,1)*255+.5)[...,::-1]); idx=np.round(p['Object Index']); np.savez_compressed(D+'z%d.npz'%k,m=((idx>=10)&(idx<90))|(idx==97),z=p['Depth']); print('style',k,flush=True)
    elif q=='style':
        import subprocess; ks=[9] if 'vide' in sys.argv else list(range(len(COUCHES)))
        if 'vite' not in sys.argv: [subprocess.run([sys.executable,os.path.abspath(__file__),'style1',str(k)],check=True) for k in ks]
        I,Z,S=[],[],[]
        for k in ks: z=np.load(D+'z%d.npz'%k); m=z['m'].astype(np.uint8); zz=np.where(m>0,z['z'],1e9).astype(np.float32); r=lambda a,i:cv2.resize(a,(L,H),interpolation=i); m=(r(m.astype(np.float32),1)>.4); zz=r(zz,0); zz=np.where(m,cv2.erode(zz,np.ones((5,5))),1e9); e=cv2.erode(np.float32(zz),np.ones((5,5))); I.append(np.float32(cv2.imread(D+'s%d.png'%k))/255); Z.append(e); S.append(m)
        W=np.argmin(Z,0); vide=np.min(Z,0)>1e8; sol=np.min(I,0); out=np.zeros_like(I[0])          # partout ailleurs : le décor, avec toutes les ombres au sol
        for k in range(len(ks)): a=cv2.GaussianBlur(((W==k)&~vide).astype(np.float32),(0,0),.6)[...,None]; out+=I[k]*a
        a=cv2.GaussianBlur(vide.astype(np.float32),(0,0),.6)[...,None]; out+=sol*a; st=style(L,H); cc=pickle.load(open(D+'c%d.pkl'%ks[0],'rb')); cc['trames']=TM; p=st.load(D+'c%d.exr'%ks[0]); p['Depth']=np.float32(np.min([cv2.resize(st.load(D+'c%d.exr'%k)['Depth'],(p['Depth'].shape[1],p['Depth'].shape[0]),interpolation=0) for k in ks],0)); im=out[...,::-1]
        for h in city.HALOS: im=halo(st,im,p,cc,L,H,*h)
        cv2.imwrite(sys.argv[2],np.uint8(np.clip(im,0,1)*255)[...,::-1],[1,95]); print(sys.argv[2])
