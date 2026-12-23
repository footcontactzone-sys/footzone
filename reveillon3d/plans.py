# plans : a deux-plans, b tonton, c Mehdi, d mamie et le gratin, e Mehdi derrière la montagne, h « j'ai match demain », z couverture
EX=expressions.E; S_=lambda k,n,ph=0.:math.sin(2*math.pi*(k/n+ph))
def teint(p,c,c2=None):
    """change la couleur du pull (mamie = lavande)"""
    for nom,col in((p.n+'top',c),(p.n+'rib',c2 or c)):
        for m in bpy.data.materials:
            if m.name.split('.')[0]!=nom: continue
            for n in m.node_tree.nodes:
                if n.type=='MIX' and n.data_type=='RGBA':
                    for q in n.inputs:
                        if q.type=='RGBA' and q.name in 'AB' and not q.is_linked: q.default_value=(*np.minimum(lin(col)*(.80 if q.name=='A' else 1.12),1),1)
def assis(x,y,**k): return dict(dict(loc=(x,y,0),hip=(0,0,-1.95),footl=(-.75,-2.6,0,0,-.15),footr=(.75,-2.6,0,0,.15),kneel=(-.4,-1,.6),kneer=(.4,-1,.6)),**k)
def table_mains(p,P,z=4.62,dx=.55,dy=-2.25):
    """les deux mains posées sur la nappe"""
    l=A(*P['loc']); vers(p,P,'l',l+A(-dx,dy,z)); vers(p,P,'r',l+A(dx,dy,z)); P.update(elbl=(-1,.5,-.5),elbr=(1,.5,-.5)); P.setdefault('mainl','relax'); P.setdefault('mainr','relax'); return P
def grat(n):
    for i,o in enumerate(GR): o.hide_render=i!=n-1
def cuil(on):
    for o in CU: o.hide_render=not on
BLASE=dict(bi=.05,bo=-.05,ba=-.2,lu=.40,ll=.14,mw=.17,cl=-.03,cr=-.03,moue=.12,fur=.15,net=1)
GRIN=dict(bi=.03,bo=.02,ba=.5,lu=.14,ll=.26,mw=.30,cl=.085,cr=.115,grin=.9,mo=.15,ol=1.35,teeth=1,jaw=.45,nas=.4)
def plan(p,k):
    for o in (CHR+TEL.O if 'CHR' in globals() else []): o.hide_render=True
    montre(M,True); montre(T,True); cuil(False); teint(T,'#8a2036','#4c0f1b'); grat(1); s.ball((0,-900,0)); s.lights((.4,-3,7),(0,1),1.05); s.key.data.size=7; s.key.data.color=(1,.90,.76); s.r1.data.color=(1,.62,.25); s.r2.data.color=(.95,.25,.65)
    if p in 'ab':                                                                               # tonton, le bras autour du cou de Mehdi
        n=8; b=S_(k,n); f=dict(GRIN); lev=.10*max(0,S_(k,4 if p=='b' else 8)); f.update(bl=lev,br=lev,gx=.75 if p=='a' else .35,gz=0.)
        Pt=assis(-1.75,.35,yaw=.20 if p=='a' else .16,hipr=(.05,0,0),chest=(.10,.16+.02*b,.06),head=(.04+.03*b,.14,.18 if p=='a' else .10),face=f); Pm=assis(1.35+.05*b,-.1,chest=(.04,.05+.02*b,0),head=(.05,.06+.03*b,.02),face=dict(BLASE,gx=-.05,clin=1. if (p=='a' and k==5) else 0.)); table_mains(M,Pm); M.pose(attrape(M,Pm))
        vers(T,Pt,'r',(2.55+.05*b,.55,6.55)); Pt.update(elbr=(.2,1,-.2),mainr='relax',mainl='relax'); vers(T,Pt,'l',(-3.1,-2.1,4.75)); Pt.update(elbl=(-1,.4,-.4)); T.pose(attrape(T,Pt))
        if p=='a': return dict(cam=(.05,-17.6,8.0),to=(0.,0,8.05),lens=38,focus=17,petit=.35,roulis=.02)
        h=np.array(T.HD@Vector((0,-.4,-.15))); return dict(cam=h+A(1.0,-5.4,-.1),to=h+A(.10,0,.45),lens=33,focus=5.4,roulis=-.05)
    if p=='c':                                                                                  # Mehdi, mort à l'intérieur
        montre(T,False); cl_=[0,0,0,.6,1,.5,0,0][k%8]; f=dict(BLASE,clin=cl_,gx=[-.9,-.5,0,0,0,0,0,0][k%8],gz=0.); Pm=assis(1.35,-.1,chest=(.05,0,0),head=(.06,.02,[-.14,-.08,0,0,0,0,0,0][k%8]),face=f); table_mains(M,Pm); M.pose(attrape(M,Pm)); h=np.array(M.HD@Vector((0,-.4,-.15))); return dict(cam=h+A(0,-6.2,.1),to=h+A(0,0,.35),lens=34,focus=6.2)
    if p=='d':                                                                                  # mamie ressert : k = 0..11, 3 cuillerées de 4 dessins (arrive, verse, repart, repos)
        e,q=divmod(k,4); grat(min(3,e+(1 if q>=1 else 0)) or 1); top=(.35,.35,1.35,2.75)[min(3,e+(1 if q>=1 else 0))]; Y=[dict(bi=.05,es=1.05,lu=.05,mw=.17,mo=0.),dict(bi=.10,es=1.12,mw=.16,mo=.05,ol=1.1),dict(EX['stress'],es=1.2,bi=.17)][e]; f=dict(Y,gx=.25 if q<2 else 0.,gz=-.7 if e<2 else -.2)
        Pm=assis(1.55,.15,chest=(-.03-.02*e,0,0),head=(-.02-.03*e,0,0),face=f); vers(M,Pm,'l',(.35,-1.5,5.6)); vers(M,Pm,'r',(2.75,-1.5,5.6)); Pm.update(elbl=(-1,.3,-.6),elbr=(1,.3,-.6),mainl='ouverte',mainr='ouverte',handdl=(.1,-.3,1),handdr=(-.1,-.3,1),handxl=(0,-1,0),handxr=(0,-1,0)) if e else None
        if not e: table_mains(M,Pm)
        M.pose(attrape(M,Pm)); teint(T,'#a78bda','#f5efff'); d_=[(.95,1.15),(.10,.62),(.55,1.15),(3.2,2.2)][q]; H=(1.55+1.50+d_[0],-3.6,ZT+top+d_[1]); Pt=dict(loc=(H[0]+3.25,-2.9,0),yaw=0.,hip=(0,0,-.6+.12*top)); vers(T,Pt,'l',H); Pt.update(elbl=(.1,.6,-1),mainl='poing',handdl=(-1.,0,-.18),handxl=(0,-1,.2)); T.pose(attrape(T,Pt)); cuil(q<3)
        O_=[o for n_,o in T.hand[-1] if n_=='poing'][0]; W=np.array(O_.matrix_world); c0=W[:3,3]+W[:3,:3]@A(0,0,-.45)*1.
        for i,o in enumerate(CU): o.matrix_world=Matrix.Translation(tuple(c0))@Matrix.Rotation(np.pi,4,'Z')@Matrix.Rotation(.02 if q!=1 else .30,4,'Y')
        CU[2].hide_render=q!=0
        return dict(cam=(2.0,-15.2,7.0),to=(2.02,-1,7.6),lens=36,focus=13.5,petit=.2)
    if p=='e':                                                                                  # il ne reste que ses yeux derrière la montagne : ils glissent vers la fenêtre
        montre(T,False); grat(3); gx=[0,0,.4,1.,1.2,1.2][min(k,5)]; f=dict(bi=.06,es=1.06,lu=.04,gx=gx,gz=.15,clin=1. if k==1 else 0.); Pm=assis(1.55,.15,head=(-.03,0,[0,0,.03,.08,.10,.10][min(k,5)]),face=f); table_mains(M,Pm); M.pose(attrape(M,Pm)); return dict(cam=(1.55,-11.6,7.75),to=(1.75,-1,7.9),lens=38,focus=10.5)
    if p=='h':                                                                                  # debout, ballon sous le bras, il salue : « j'ai match demain » ; tonton n'en revient pas
        grat(3); kk=k%8; Pm=dict(loc=(1.15,.9,0),yaw=.08,hip=(0,0,-.02),chest=(-.04,.05+.02*S_(kk,8),-.05),head=(-.02,.08,-.04),face=dict(EX['sourire'],gx=0.,clin=1. if kk==5 else 0.,mw=.27,cl=.10,cr=.12,grin=.6),footl=(-.6,.06,0,0,-.2),footr=(.6,.06,0,0,.2),handl=(-.98,-.50,-2.30),elbl=(-.95,.75,-.1),mainl='relax',handdl=(.72,-.10,-.52),handxl=(.30,.42,.80),handr=(.62+.22*S_(kk,4),-.95,1.95),elbr=(1,.1,-.5),mainr='ouverte',handdr=(-.10+.18*S_(kk,4),0,1),handxr=(0,-1,0)); M.pose(attrape(M,Pm))
        c=A(-1.50,-.12,5.90); y=Pm['yaw']; c=A(c[0]*np.cos(y)-c[1]*np.sin(y),c[0]*np.sin(y)+c[1]*np.cos(y),c[2]+.0)+A(*Pm['loc']); s.E.ball.matrix_world=Matrix.Translation(tuple(c))@Matrix.Rotation(.5,4,'X')@Matrix.Rotation(.7,4,'Z')
        f=dict(EX['surprise'],bi=.12,es=1.18,mo=.26,ol=1.25,mw=.17,gx=.8,gz=.55); Pt=assis(-2.0,.2,yaw=.42,chest=(-.10-.02*S_(kk,8),.02,.06),head=(-.18,.06,.16),face=f); vers(T,Pt,'l',(-3.0,-2.0,4.7)); vers(T,Pt,'r',(-.75,-2.0,4.75)); Pt.update(elbl=(-1,.4,-.4),elbr=(1,.4,-.4),mainl='relax',mainr='relax'); T.pose(attrape(T,Pt))
        return dict(cam=(.25,-18.6,7.6),to=(.15,0,8.15),lens=33,focus=18,petit=.4,roulis=-.02)
    if p=='i':                                                                                  # le téléphone et le chrono sur la nappe : k = secondes de 0 à 10
        montre(M,False); montre(T,False); grat(3); c=A(-.62,-5.25,ZT); TEL.poser(np.array(Matrix.Translation((c[0],c[1],c[2]+.47))@Matrix.Rotation(.06,4,'Z')@Matrix.Rotation(-.13,4,'X')))
        for o in TEL.O: o.hide_render=False
        for i,o in enumerate(CHR): o.hide_render=(1<=i<=11 and i-1!=k); o.matrix_world=Matrix.Translation((c[0]+.37,c[1]-.36,c[2]+.225))@Matrix.Rotation(-.12,4,'Z')@Matrix.Rotation(np.pi/2-.10,4,'X')@Matrix.Scale(.70,4)
        s.lights((.4,-3.5,6.6),(0,1),1.15); return dict(cam=(c[0]+.15,c[1]-3.35,ZT+.92),to=(c[0]+.14,c[1],ZT+.55),lens=50,focus=3.35,petit=.3,tel=np.array(TEL.M))
    if p=='z':                                                                                  # couverture : tonton se penche vers nous, Mehdi derrière, les mains sur la tête
        grat(3); s.lights((-1.,-8.5,6.2),(0,1),1.0); f=dict(GRIN,bl=.11,br=.02,gx=.05,gz=.05,mo=.17); Pt=dict(loc=(-1.45,-7.2,0),yaw=.12,hip=(0,0,-1.55),hipr=(.08,0,0),chest=(.14,.10,-.02),head=(-.10,.13,.02),face=f,mainl='relax',mainr='relax'); T.pose(attrape(T,Pt))
        Pm=assis(1.75,.2,hip=(0,0,-.85),chest=(.02,0,0),head=(-.06,-.05,.02),face=dict(EX['stress'],gx=0.,gz=0.,bi=.19,bo=-.07,es=1.14,mo=.15,net=0),handl=(.42,.05,2.02),elbl=(-1,-.2,0),handr=(-.42,.05,2.02),elbr=(1,-.2,0),mainl='ouverte',mainr='ouverte'); M.pose(attrape(M,Pm))
        return dict(cam=(.1,-17.2,7.6),to=(.0,0,8.3),lens=30,focus=11,petit=.25,roulis=.02)
    raise ValueError(p)
