# « 1 degré », images 3 et 4 (1/01/2027, Footzone 2) : Yanis en claquettes-chaussettes, les passes avec le bonnet. À charger après plans_b7.py et plans_couv.py
def sans_claquettes_glace(): [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0] in('glsem','chevj','bonnet')]
FIERT2=dict(bi=-.02,bo=.07,ba=.12,lu=.24,ll=.24,mw=.300,cr=.175,cl=.125,grin=.75,es=1.)
import tenues as TE_
def haut_yanis7(x,y,z):
    """son maillot, manches unies : le liseré du bord se déchirait en gros plan bras croisés"""
    m=TE_.manche(x,y,z); t=1-m; return [(t*((x/.235).frac()-.5).abs().inf(.10,.03),'#173fae'),(z.inf(5.12),'#1e3a8a')]
if 'yanis' not in PP: TE_.T['yanis']=dict(TE_.T['yanis'],haut=haut_yanis7)
PIEDS_Y=dict(footl=(-.62,.30,0,0,-.35),footr=(.66,-1.80,.02,-.36,.30),kneer=(.15,-1,.2))
def b_claq():
    """gros plan sur les claquettes-chaussettes : « Lui, il est venu en claquettes-chaussettes. » (voix de Mehdi)"""
    enseigne(0); fins(''); sans_claquettes_glace(); p=P_('yanis',**CLAQ); X0,Y0=.0,0.; P=dict(DEB,yaw=-.42,hip=(-.10,-.15,-.50),chest=(-.10,.02,.04),**PIEDS_Y)
    P['footl']=(-.80,.15,0,0,-.35); met('yanis',P,FIERT2,X0,Y0); lum(X0,Y0-2,3,.9); lumiere_froide(); return dict(ombres_sol=ombres(ombres_debout('yanis',1.2)),cam=(X0+.55,Y0-9.8,2.0),to=(X0-.10,Y0-.8,1.85),lens=46,trait=.46,trames=.8,bouge=['yanis'],lumiere=LUD)
def b_yanis():
    """Yanis coupé à la taille, bras croisés, menton levé, sourire fier : « C'est des crampons d'hiver. »"""
    from mouvements import attente_bras_croises as ABC; enseigne(0); fins(''); sans_claquettes_glace(); p=P_('yanis',**CLAQ); X0,Y0=.0,0.
    P=dict(DEB,yaw=-.02,hip=(-.10,.0,-.10),chest=(-.10,.03,-.03),head=(-.13,-.09,-.03),epaules=.10,regard=(.0,-.16)); P.update({k:v for k,v in ABC.croises(p).items() if k[:3] in('han','elb','mai')})
    met('yanis',P,FIERT2,X0,Y0); soigne('yanis'); lisse_flancs(p); lum(X0,Y0-2,8,.9); lumiere_froide()
    return dict(cam=(X0+.35,Y0-11.5,8.0),to=(X0+.02,Y0,9.0),lens=36,trait=.46,trames=.8,petit=.2,bouge=['yanis'],lumiere=(-.70,.80,.40))
def bonnet(pos,rot,k=1.):
    """bonnet de laine à pompon, côtes, revers, un peu de givre : il sert de ballon"""
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0]=='bonnet']; rg=np.random.default_rng(6); na=144; t=np.linspace(0,2*np.pi,na,endpoint=False); V=[];F=[];C=[]
    R_,W_,S_,Gv=[np.array(B.lin(c),float) for c in('#e8432e','#f6f1e6','#22306e','#eaf6ff')]
    prof=[(.70,-.52),(.80,-.55),(.86,-.48),(.88,-.34),(.86,-.20),(.80,-.13),(.755,-.12),(.765,.02),(.755,.16),(.725,.30),(.665,.44),(.57,.57),(.44,.67),(.28,.735),(.12,.765),(.0,.77)]
    from scipy.interpolate import interp1d
    s_=np.linspace(0,len(prof)-1,90); pr=np.stack([interp1d(range(len(prof)),[q[i] for q in prof])(s_) for i in(0,1)],1)
    for i,(r,z) in enumerate(pr):
        rev=s_[i]<6; cote=(.022 if rev else .016)*np.cos(t*(24 if rev else 36)); mou=.035*np.sin(2*t+.6)+.02*np.sin(3*t+2*z); rr=np.maximum(r+(cote+mou)*min(1,r/.5),0); V.append(np.stack([rr*np.cos(t),rr*np.sin(t)*.90,np.full(na,z)+.02*np.sin(t*2)],1))
        b=S_ if rev else (W_ if .10<z<.30 else R_); u=(.80+.20*np.cos(t*(24 if rev else 36)))[:,None]; c=np.tile(b,(na,1))*u; g=np.clip(rg.normal(.0,.5,na)+(.15 if z>.45 else -.75),0,1)[:,None]*.60; C.append(c*(1-g)+Gv*g)
    n=len(pr); F=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(n-1) for j in range(na)]; V=np.vstack(V); C=np.vstack(C)
    th,ph=np.meshgrid(np.linspace(0,np.pi,40),np.linspace(0,2*np.pi,80,endpoint=False),indexing='ij'); d=np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],-1).reshape(-1,3); bo=.30*(1+.10*np.sin(d[:,0]*17+1)*np.sin(d[:,1]*15)*np.sin(d[:,2]*16+2)+.03*rg.normal(0,1,len(d))); o=len(V); V=np.vstack([V,d*bo[:,None]+A(0,0,1.0)]); F+=[(o+i*80+j,o+i*80+(j+1)%80,o+(i+1)*80+(j+1)%80,o+(i+1)*80+j) for i in range(39) for j in range(80)]; C=np.vstack([C,np.tile(W_,(len(d),1))*(.86+.10*rg.random((len(d),1)))])
    me=bpy.data.meshes.new('bonnet'); me.from_pydata(V.tolist(),[],F); me.shade_smooth(); me.materials.append(bpy.data.materials.get('bonnet_m') or B.mat('bonnet_m',vcol=True,rough=1.,spec=.02)); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((len(V),4),np.float32); c[:,:3]=C; a.data.foreach_set('color',c.ravel()); q=me.attributes.new('rest','FLOAT_VECTOR','POINT'); q.data.foreach_set('vector',np.float32(V).ravel())
    ob=bpy.data.objects.new('bonnet',me); bpy.context.scene.collection.objects.link(ob); ob.pass_index=97; import mathutils; ob.matrix_world=Matrix.Translation(pos)@mathutils.Euler(rot).to_matrix().to_4x4()@Matrix.Scale(k,4); return ob
BON=[dict()]; MAINJ=[('ecartee',(.30,-.05,1),(.60,-.80,.1))]          # paume vers nous, cinq doigts écartés : « ici, la passe ! »
def b_bonnet():
    """Moussa vient de faire la passe, Jordan attend : le ballon, c'est un bonnet"""
    enseigne(0); fins(''); s.ball((0,-900,0),(0,0,0)); V=BON[int(T_+.5)%len(BON)]
    a=dict(DEB,yaw=.95,hip=(0,.05,-.28),hipr=(.0,-.10,.10),chest=(.10,-.06,-.25),head=(.22,.0,-.05),epaules=.10,footl=(-.50,.15,0,0,-.30),kneel=(-.25,-1,0),footr=(.30,-2.35,.42,-.22,1.00),kneer=(.45,-1,.3),regard=(.3,-.45)); a.update(V.get('a',{}))
    def pa(p,P): PC_[0]=p; P=bras_(P,'l',_b('bas',h=(1.25,-1.10,-2.05),e=(.8,.7,-.3),d=(.45,-.6,-.6))); return bras_(P,'r',_b('bas',h=(1.15,.75,-2.35),e=(.9,.5,-.2),d=(.5,.3,-.8)))
    xa,ya=V.get('pa',(-1.95,-3.2)); met('moussa',a,R1.RI,xa,ya,prep=pa)
    b=dict(DEB,yaw=-.62,hip=(0,.15,-.62),chest=(.24,.0,.05),head=(.10,.0,.05),epaules=.14,footl=(-.95,.05,0,0,-.35),footr=(.95,-.15,0,0,.35),kneel=(-.5,-1,0),kneer=(.5,-1,0),regard=(-.25,-.50)); b.update(V.get('b',{}))
    def pb(p,P): PC_[0]=p; P=bras_(P,'l','paume'); return bras_(P,'r',_b('coucou',h=(1.30,-.95,.50),e=(1.,.35,-.7),d=MAINJ[int(T_+.5)%len(MAINJ)][1],x=MAINJ[int(T_+.5)%len(MAINJ)][2],m=MAINJ[int(T_+.5)%len(MAINJ)][0]))
    xb,yb=V.get('pb',(3.7,3.4)); met('jordan',b,R1.RI,xb,yb,prep=pb)
    c=V.get('c',(1.60,-7.6,1.15)); bonnet(c,V.get('r',(.35,.55,.3)),.75); G['ballon']=VC.boule(c,.64); lum(0,-3,7,.95); lumiere_froide()
    return dict(ombres_sol=ombres(ombres_debout('moussa',1.2)+ombres_debout('jordan',1.2)+[(c[0],c[1],.7,.45,0.)]),cam=(.55,-24.6,4.6),to=(.55,0.,8.0),lens=25,trait=.38,trames=.8,bouge=['moussa','jordan','ballon'],lumiere=LUD)
