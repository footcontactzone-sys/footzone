# plans de la bûche : A il avale tout (le ventre gonfle), B le buffet posé sur le ventre, Z couverture. Même serveur que le réveillon (salon.py).
def ventre(k):
    """gonfle le ventre de Mehdi (k = 0 à 2)"""
    for q in M.skinned:
        if 'v0_' not in q: q['v0_']=q['v'].copy()
        v=q['v0_'].copy(); x,y,z=v.T.copy(); g=np.clip(1-((z-6.05)/(1.35+.12*k))**2-(x/(1.16+.10*k))**2,0,1)**.62*B.ss1(.55,-.35,y)*(np.abs(x)<1.55)*(np.asarray([1. if 'pelvis' in q['B'] or 'belly' in q['B'] or 'chest' in q['B'] else 0.])[0])
        v[:,1]-=.92*k*g; v[:,0]+=.36*k*g*np.clip(x,-1,1); v[:,2]-=.10*k*g; q['v']=v
def cache(L,on=True):
    for o in L:
        try: o.hide_render=on
        except ReferenceError: pass
GAVE=dict(bi=.05,bo=-.03,lu=.30,ll=.22,mw=.165,mo=.0,moue=.55,cl=.02,cr=.02,net=1,jaw=.0)
def dessus(x,y):
    """point le plus haut du ventre autour de (x,y)"""
    V=[]
    for q in M.skinned:
        n=q['o'].name.split('.')[0]
        if n.endswith('top'): v=B.getv(q['o']).astype(float); V.append(v)
    v=np.vstack(V); d=np.hypot(v[:,0]-x,v[:,1]-y); w=v[d<.30]; return float(np.percentile(w[:,2],96)) if len(w) else 5.
def plan2(p,k):
    montre(M,True); montre(T,False); cuil(False); [setattr(o,'hide_render',True) for o in GR]; s.ball((0,-900,0)); s.lights((.4,-3,7),(0,1),1.05); s.key.data.size=7; s.key.data.color=(1,.90,.76); s.r1.data.color=(1,.62,.25); s.r2.data.color=(.95,.25,.65)
    for o in CHR+TEL.O: o.hide_render=True
    cache(TABLE,p!='A'); cache(CAN,p=='A')
    if p=='A':                                                                                  # k 0..3 : une bûche de moins à chaque dessin ; 4 : la dinde aussi ; 5..7 : il n'en peut plus
        n=min(k,3); [cache(BU[i],i<n) for i in range(3)]; cache(DI,k>=4); cache(OS,k<4); K_=[0,.45,.9,1.3,1.75,1.80,1.72,1.80][k]; ventre(K_); f=[dict(EX['sourire'],gx=-.4,gz=-.4),dict(GAVE),dict(GAVE,es=1.05,lu=.12),dict(GAVE,lu=.20),dict(GAVE,es=1.15,lu=.0,bi=.14),dict(GAVE),dict(GAVE,clin=1.),dict(GAVE)][k]
        Pm=assis(.15,.9+.35*K_,hip=(0,0,-1.55),chest=(-.10-.05*K_,.03*S_(k,4),0),head=(.05-.03*K_,.05*S_(k,4),.03),face=f); vers(M,Pm,'l',(-1.9,-1.7,4.75)); vers(M,Pm,'r',(2.1,-1.7,4.75)); Pm.update(elbl=(-1,.4,-.4),elbr=(1,.4,-.4),mainl='poing',mainr='poing'); M.pose(attrape(M,Pm)); return dict(cam=(.05,-18.2,8.6),to=(0.,-1,7.6),lens=33,focus=16.5,petit=.35,roulis=.02)
    [cache(b) for b in BU]; cache(DI); cache(OS)
    rp=.05*S_(k,6) if p=='B' else 0.; ventre(1.85+rp); f=dict(GAVE,lu=.42,ll=.20,clin=1. if (p=='B' and k==2) else 0.) if p=='B' else dict(EX['stress'],gx=.1,gz=-.5,bi=.18,bo=-.07,es=1.12,mo=.12)
    Pm=dict(loc=(0,.9,0),yaw=.0,hip=(0,0,-2.55),hipr=(-.42,0,0),chest=(-.16,0,0),head=(.62,.04,.04),face=f,footl=(-1.25,-3.9,0,0,-.25),footr=(1.25,-3.9,0,0,.25),kneel=(-.7,-.6,1),kneer=(.7,-.6,1),handl=(-1.5,-.35,-2.2),handr=(1.5,-.35,-2.2),elbl=(-1,.4,-.2),elbr=(1,.4,-.2),mainl='relax',mainr='relax'); M.pose(attrape(M,Pm)); garni=p=='Z' or k>=3
    NV.hide_render=not garni
    if garni:                                                                                   # la nappe épouse le ventre
        U=np.array([(x_,y_) for x_ in np.linspace(-1.45,1.45,33) for y_ in np.linspace(-2.05,.05,33)]); from scipy.interpolate import griddata; top=[q['o'] for q in M.skinned if q['o'].name.split('.')[0].endswith('top')][0]; v=B.getv(top).astype(float); g=np.zeros((60,60))-9; ix=np.clip(((v[:,0]+3)/.1).astype(int),0,59); iy=np.clip(((v[:,1]+4)/.1).astype(int),0,59); np.maximum.at(g,(ix,iy),v[:,2]); from scipy.ndimage import gaussian_filter,map_coordinates as mc_,maximum_filter; g=maximum_filter(g,3); g=gaussian_filter(np.where(g<0,g.max()-2.,g),1.2); zz=mc_(g,[(U[:,0]+3)/.1-.5,(U[:,1]+4)/.1-.5],order=1); B.setv(NV,np.c_[U,zz+.06]); NV.matrix_world=Matrix.Identity(4)
    if garni:                                                                                   # le buffet posé sur le ventre : nappe, bougie, bûche, clémentines, verre
        for nom,ob,x,y in BUF:
            z=dessus(x,y)
            for o,m0 in ob: o.hide_render=False; o.matrix_world=Matrix.Translation((x,y,z-.03+(.12 if (p=='B' and k==3) else 0.)))@m0
    else: [cache([o for o,_ in ob]) for _,ob,_,_ in BUF]
    return dict(cam=(.2,-15.8,9.4),to=(0,-.6,5.35),lens=36,focus=15,petit=.3,roulis=-.02) if p=='B' else dict(cam=(.2,-15.6,9.2),to=(0,-.6,6.0),lens=33,focus=15,petit=.3,roulis=.02)
