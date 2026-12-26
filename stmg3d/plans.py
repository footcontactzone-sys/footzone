# plans : A téléphone en main (3 écrans au montage) · B Kévin, chip en main · C0 Hugo explique, C1 zéro match, C2 sondage, C3 tableau, C4 graphiques · D0 Kévin colorie, D1 la feuille de près · F fin (Hugo choqué, Kévin mange) · Z couverture
EX=expressions.E
def OBJ(): return {n:L for n,L in dict(table=TA,chip=[CH],feuille=[FE],paquet=[SAC],sachet=[SAP]).items() if not L[0].hide_render}
def cache(L,on=True):
    for o in L: o.hide_render=on
def monde(table=False,vide=0):
    for o in FT_+MI:
        if 'm0' not in o: o['m0']=[x for l in o.matrix_world for x in l]
        m=list(o['m0']); o.matrix_world=Matrix([m[i:i+4] for i in range(0,16,4)])
    cache([BOIS,SAP]+sum(STY,[]))
    s.ball((0,-900,0)); s.lights((0,-2,7),(0,1),1.05); s.key.data.size=7; s.key.data.color=(1,.95,.86); s.r1.data.color=(1,.78,.42); s.r2.data.color=(.45,.75,1.); cache(TA+[FE,SAC]+FT_+MI,not table); cache([CH]); cache(TEL.O); cache([TB[0]],bool(vide)); cache([TB[1]],not vide); montre(KV,False); montre(HG,False)
def debout(x,y,**k): return dict(dict(loc=(x,y,0),footl=(-.52,.06,0,0,-.18),footr=(.54,-.10,0,0,.24),handl=(-.46,-.16,-3.12),elbl=(-.45,1,-.2),handr=(.46,-.16,-3.12),elbr=(.45,1,-.2),mainl='relax',mainr='relax'),**k)
def assis(x,y,**k): return dict(dict(loc=(x,y,0),hip=(0,0,-1.75),footl=(-.75,-2.4,0,0,-.15),footr=(.75,-2.4,0,0,.15),kneel=(-.4,-1,.6),kneer=(.4,-1,.6)),**k)
def tete(p,x=0,y=-.4,z=-.15): return np.array(p.HD@Vector((x,y,z)))
def bouche_chip(p,sur_levre=(.05,-1.02,-.60),r=(.25,.1,.5)):
    """la chip est entre les lèvres et les doigts"""
    cache([CH],False); CH.matrix_world=p.HD@Matrix.Translation(sur_levre)@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[1],4,'Y'); return np.array(CH.matrix_world)[:3,3]
BLASE=dict(bi=-.01,bo=-.02,br=.05,lu=.36,ll=.12,mw=.20,cl=.0,cr=.03,nas=.2)
MACHE=dict(bi=.03,ba=.2,lu=.20,ll=.24,mw=.20,cl=.060,cr=.085,grin=.35,nas=.2,moue=.2)
K_=lambda p:getattr(p,'k',1.)*A(p.c.get('gabarit',(1,1))[0],p.c.get('gabarit',(1,1))[0],p.c.get('gabarit',(1,1))[1])
def bras(p,P,m,W,R,z_coude=None,dehors=None):
    """main m (l ou r) : poignet en W (monde), orientation R (repère de la main -> monde). Coude : posé à la hauteur z_coude, ou tourné vers dehors (direction du monde)"""
    p.pose(dict(P,face={}),False); k=K_(p); l=A(*P.get('loc',(0,0,0))); sd=-1 if m=='l' else 1; C=np.array(p.B['chest']); Ci=np.linalg.inv(C); w=l+(A(*W)-l)/k; P['hand'+m]=tuple((Ci@np.r_[w,1])[:3]-p.J['s',sd]); P['handd'+m]=tuple(-(Ci[:3,:3]@R[:,2])*9.); P['paume'+m]=tuple(-R[:,1])
    if z_coude is not None:
        S=(C@np.r_[p.J['s',sd],1])[:3]; u=B.unit(w-S); D=np.linalg.norm(w-S); x=(1.8**2-1.5**2+D*D)/(2*D); y=math.sqrt(max(0,1.8**2-x*x)); e1=B.unit(np.cross(u,A(0,0,1))); e2=np.cross(e1,u); T=[(abs((S+u*x+y*(math.cos(a)*e1+math.sin(a)*e2))[2]*k[2]-z_coude)+(0 if (math.cos(a)*e1+math.sin(a)*e2)[0]*sd>0 else 9),a) for a in np.linspace(0,2*math.pi,721)]; a=min(T)[1]; dehors=math.cos(a)*e1+math.sin(a)*e2; print('coude',m,np.round((S+u*x+y*dehors-l)*k+l,2),'écart',round(min(T)[0],2),'étirement',round(D/3.3,2),flush=True)
    P['elb'+m]=tuple(Ci[:3,:3]@A(*dehors)); return P
def tient_paquet(p,P,W,doigts,paume,dehors,pend=(0.,0.,0.)):
    """main gauche de l'image : pince le haut du paquet de chips, qui pend dessous"""
    P['mainl']='sachet'; bras(p,P,'l',W,MP.oriente(doigts,paume),dehors=dehors); p.pose(attrape(p,P)); H=np.array([o for n,o in p.hand[-1] if n=='sachet'][0].matrix_world); c=(H@A(.02,-.290,-.760,1))[:3]; k=K_(p); cache([SAP],False)
    SAP.matrix_world=Matrix.Translation(tuple(c))@Matrix.Rotation(pend[2],4,'Z')@Matrix.Rotation(pend[1],4,'Y')@Matrix.Rotation(pend[0],4,'X')@Matrix.Diagonal((k[0],k[0],k[2],1))@Matrix.Translation((0,0,.09)); return P
def crane(p):
    """rayon des cheveux et du crâne dans chaque direction, autour du centre de la tête posée"""
    from scipy.spatial import cKDTree; V=[]
    for o in p.face.parts:
        n=o.name.split('.')[0]
        if o.type=='MESH' and not o.hide_render and not any(q in n for q in('lunet','verre')): v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world); V.append(v.reshape(-1,3)@M[:3,:3].T+M[:3,3])
    c=np.array(p.HD@Vector((0,.06,.10))); d=np.vstack(V)-c; r_=np.linalg.norm(d,axis=1); q=r_>.4; T=cKDTree(d[q]/r_[q][:,None]); r_=r_[q]
    def f(X): e=X-c; h=np.linalg.norm(e,axis=1); _,i=T.query(e/h[:,None],k=24); return h-np.partition(r_[i],18,axis=1)[:,18]
    return c,f
def sur_tete(p,P,m,u,doigts,dehors,serre=.045):
    """la main m est vraiment posée sur les cheveux : u = où, depuis le centre de la tête ; doigts = vers où ils pointent (les deux dans le repère de la tête) ; serre = enfoncement dans les cheveux"""
    sd=-1 if m=='l' else 1; p.pose(attrape(p,dict(P,**{'main'+m:'ecartee'}))); c,f=crane(p); Q=np.array(p.HD)[:3,:3]; Q=Q/np.linalg.norm(Q,axis=0); u=B.unit(Q@A(*u)); R=MP.oriente(Q@A(*doigts),-u); o=[o for n,o in p.hand[sd] if n=='ecartee'][0]; v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)[::4]*K_(p); v=v[v[:,2]<-.30]; W=c+u*1.6-R@A(0,-.05,-.72)
    for _ in range(60): g=f(v@R.T+W); W=W-u*(np.percentile(g,6)+serre)*.7
    P['main'+m]='ecartee'; bras(p,P,m,W,R,dehors=dehors); p.pose(attrape(p,P)); M=np.array(o.matrix_world); w=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',w); g=f(w.reshape(-1,3)@M[:3,:3].T+M[:3,3]); print('main',m,'sur les cheveux : au plus près %.1f cm, %d %% de la main touche'%(g.min()*17.65,100*np.mean(g<.03)),'coude',np.round(np.array(p.world['e',sd]) if ('e',sd) in p.world else 0,2),flush=True); return P
def plan(p):
    if p=='A':                                                                                      # le téléphone est posé sur la table de classe, vu de dessus, avec des feutres et des miettes de chips
        monde(table=True); cache([FE,SAC]); cache([BOIS]+TEL.O,False); c=A(-.02,-3.95,ZT+.055); TEL.poser(np.array(Matrix.Translation(tuple(c))@Matrix.Rotation(.035,4,'Z')@Matrix.Rotation(-math.pi/2,4,'X')))
        cache(FT_); cache(sum(STY,[]),False)
        for L,(x,y,a) in zip(STY,((.318,-.10,1.48),(-.312,-.36,1.66))):
            for o in L: o.matrix_world=Matrix.Translation((c[0]+x,c[1]+y,ZT+.034))@Matrix.Rotation(a,4,'Z')
        for o,(x,y,a,k) in zip(MI,((-.31,.20,.4,.42),(-.355,.10,2.,.26),(-.27,.31,1.,.2),(.30,-.42,.9,.38),(.36,-.50,2.6,.22),(-.34,.66,.7,.5),(9,0,0,.1),(9,0,0,.1),(9,0,0,.1))): o.matrix_world=Matrix.Translation((c[0]+x,c[1]+y,ZT+.05*k+.004))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Scale(k,4)
        s.lights((c[0]-.1,c[1]+.1,c[2]+1.2),(0,1),1.0); s.key.data.size=3.2; s.key.data.color=(1,.96,.90); s.r1.data.energy*=.10; s.r2.data.energy*=0; v=A(0,-math.sin(.30),math.cos(.30)); q=A(0,.235,0); return dict(cam=c+q+2.10*v,to=c+q,lens=40,focus=2.10,petit=.6,tel=np.array(TEL.M))
    if p=='B':
        monde(); montre(KV,True); P=debout(.55,1.5,yaw=.04,chest=(-.02,.05,0),head=(-.03,.10,.05),face=dict(EX['blase'],gx=0.,gz=0.),); P['mainr']='posee'; bras(KV,P,'r',(1.98,-1.55,7.40),MP.oriente((.62,-.34,.70),(-.30,-.80,.50)),dehors=(.75,.35,-1)); tient_paquet(KV,P,(-1.13,-.72,7.06),(.40,-.20,-1),(.05,1,-.20),(-1,.5,-.12),(0,.24,.05))
        return dict(cam=(.60,-14.6,8.6),to=(.60,0,9.1),lens=36,focus=12.8,petit=.35)
    if p in('C0','C1'):
        f=p=='C1'; monde(); montre(HG,True); P=debout(-1.75,3.6,yaw=.16 if not f else .02,chest=(-.02,.03,.02),head=(-.02,.03,-.10 if not f else .0),face=dict(HG.expr('content'),gx=.0,bl=.03) if not f else dict(EX['stress'],gx=0.,gz=0.))
        if not f: vers(HG,P,'r',(1.05,4.6,9.15)); P.update(mainr='posee',elbr=(.7,.2,-.9),handdr=(1,.25,.45),handxr=(-.25,-1,.25)); P.update(handl=(-.62,-.10,-3.02))
        else: sur_tete(HG,P,'l',(-.52,-.52,.68),(.38,.30,.88),(-1,-.35,-.45),.0); sur_tete(HG,P,'r',(.52,-.52,.68),(-.38,.30,.88),(1,-.35,-.45),.0)
        HG.pose(attrape(HG,P)); return dict(cam=(.02,-12.6,9.2),to=(.02,3.6,10.3),lens=30,focus=15.8,petit=.35) if not f else dict(cam=(-1.0,-11.6,9.2),to=(-1.0,3.6,10.3),lens=31,focus=14.6,petit=.35)
    if p in('C2','C3','C4'):
        monde(); x,z=dict(C2=(1.55,11.25),C3=(1.72,8.75),C4=(1.75,6.35))[p]; return dict(cam=(x-.2,-1.8,z+.15),to=(x,8.7,z+.45),lens=26,focus=10.4,petit=.2,roulis=.03)
    if p in('D0','D1'):
        monde(table=True); montre(KV,True); FE.matrix_world=Matrix.Translation((.42,-4.05,ZT+.008))@Matrix.Rotation(-.06,4,'Z'); SAC.matrix_world=Matrix.Translation((-2.28,-3.70,ZT+2.02))@Matrix.Rotation(.10,4,'Z')@Matrix.Rotation(-.10,4,'X')
        P=assis(0.,.05,chest=(.20,.02,-.02),head=(-.13,.06,-.04),face=dict(EX['concentration'],gx=.14,gz=-.62,mx=.03,mw=.15)); P['hip']=(0,0,-1.98)
        # main droite : le feutre touche la feuille, la main s'appuie dessus ; main gauche à plat à côté du paquet ; coudes sur la table
        T_=A(.92,-4.0,ZT+.023); k=K_(KV); o=[o for n,o in KV.hand[1] if n=='ecrit'][0]; v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)*k
        for el in np.radians(np.arange(62,20,-1.)):                                                 # penche le feutre jusqu'à ce que le bord de la main repose sur la feuille
            R=MP.aligne(MP.FEUTRE['d'],(-.62*math.cos(el),-.78*math.cos(el),-math.sin(el)),(0,0,-1),(-.62,-.78,-.10)); W=T_-R@(POINTE*k)
            if (v@R.T+W)[:,2].min()<ZT+.040: break
        print('main qui écrit : dos vers',np.round(R[:,1],2),'doigts vers',np.round(-R[:,2],2),'pouce vers',np.round(R[:,0],2))
        print('feutre penché à %d degrés'%round(math.degrees(el))); bras(KV,P,'r',W,R,z_coude=ZT+.45); P['mainr']='ecrit'
        Rl=MP.oriente((.10,-1,-.10),(.10,-.05,-1)); bras(KV,P,'l',(-1.18,-3.20,ZT+.285),Rl,z_coude=ZT+.40); P['mainl']='posee'; KV.pose(attrape(KV,P)); H=np.array([o for n,o in KV.hand[1] if n=='ecrit'][1].matrix_world)
        for _ in range(3): W=W-((H@np.r_[POINTE,1])[:3]-T_); bras(KV,P,'r',W,R,z_coude=ZT+.45); KV.pose(attrape(KV,P)); H=np.array([o for n,o in KV.hand[1] if n=='ecrit'][1].matrix_world)          # la pointe touche exactement la feuille
        print('pointe du feutre',np.round((H@np.r_[POINTE,1])[:3]-T_,3),flush=True)
        for m_,sd in(('gauche',-1),('droite',1)): o=[o for n,o in KV.hand[sd] if n==('posee' if sd<0 else 'ecrit')][0]; v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world); print('main',m_,'plus bas point au-dessus de la table : %.1f cm'%(((v.reshape(-1,3)@M[:3,:3].T+M[:3,3])[:,2].min()-ZT)*17.65),flush=True)
        if p=='D0': return dict(cam=(-.24,-15.9,9.4),to=(-.24,-2.4,7.05),lens=36,focus=12.8,petit=.35)
        return dict(cam=(1.12,-8.2,9.6),to=(1.02,-3.62,4.75),lens=36,focus=6.8,petit=.3,roulis=.05)
    if p in('F','Z'):
        monde(); montre(KV,True); montre(HG,True); P=debout(1.75,.2,yaw=-.10,chest=(-.03,-.02,0),head=(-.04,-.03,-.05),face=dict(MACHE,gx=-.1 if p=='F' else 0.,gz=0.),); KV.pose(attrape(KV,P)); C=bouche_chip(KV,(.46,-1.26,-1.02),(.35,.2,.3)); R=MP.oriente((-.72,.15,.65),(-.35,.90,-.20)); P['mainr']='sachet'; bras(KV,P,'r',C+A(.15,-.02,-.06)-R@(A(.03,-.285,-.79)*K_(KV)),R,dehors=(1,.3,-.7)); tient_paquet(KV,P,(.30,-1.72,6.68),(.40,-.20,-1),(.05,1,-.20),(-1,.5,-.12),(0,.24,.05))
        Q=debout(-1.75,1.1,yaw=.30,chest=(-.04,.04,.05),head=(-.03,.05,.12),face=dict(HG.expr('surprise'),gx=.75,gz=-.15)); sur_tete(HG,Q,'l',(-.52,-.52,.68),(.38,.30,.88),(-1,-.45,-.45),.0); sur_tete(HG,Q,'r',(.52,-.52,.68),(-.38,.30,.88),(.8,-.6,-.40),.0); HG.pose(attrape(HG,Q))
        print('cordon',KV.cordons[0].marge,KV.cordons[0].marge_bout); return dict(cam=(-.15,-17.4,8.6),to=(-.15,0,8.95),lens=32,focus=15.8,petit=.35)
    raise ValueError(p)
