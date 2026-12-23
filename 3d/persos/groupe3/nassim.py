"""Nassim, le petit : 17 ans, visage encore rond, cheveux très courts, dégradé propre, petit trait rasé dans le sourcil."""
from commun3 import *
PERSO=dict(cle='nassim',nom='Nassim',age=17,taille=1.64,yeux='nassim',
    skin='#d8a87f',lip='#bd7468',hc='#2c1a10',blush=.30,hair='ras_degrade',levres=1.02,cou_z=-.10,
    machoire=dict(gw=.800,gz=-.40,cz=-1.195,ov=(2.05,1.70),k=.12,ka=.34,ment=.200,ang=-.88,ecart=.366,joue=(1.0,1.03,-.01),nez=dict(fond=1,l=-.030,w=1.0,p=-.012,pt=.84,b=-.010,r=.98,u=.035)),tete=(.985,1.0,.965),
    sourcil=(.84,.020),sourcil_l=.96,repos=dict(bi=.018,ba=.2,cl=.010,cr=.014),oreille=1.04,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.62,.56,.52,.50,.42,.26,.12,.06]),lf=.625,w=.60,yt=-.50,dt=.13,net=.055,irr=.030,co=-.09),
    type='sweat',top='#d9b98a',topd='#6b3f24',pants='#4b3a30',shoe='#f3ede2',sole='#6b3f24',sw='#6b3f24',lacets='#6b3f24',cou=.255,coup=.305,
    carrure=dict(ep=.86,tx=.86,ta=.88,ha=.92,ty=.90,br=.82,cu=.88),barbe=dict(d=.20,vol=.0,h=-.30,patte=.0,mou=.95),accessoires=[('capuche_plate',),('sourcil_raye',)],decals=[],expression='content')
@K.coiffe
def ras_degrade(s,ch,n,I,rng,c):
    """cheveux très courts, couchés vers l'avant, contour net au front, dégradé propre sur les côtés et la nuque"""
    return ras_naturel(s,n,I,([-1.2,-.80,-.62,-.50,-.30,.05,.30,.60,.90,1.2],[.610,.600,.570,.46,.40,.38,.32,.14,.0,-.06]),'#0c0604','#2f1c11')
def sourcil_raye(s,sd=1,u=.62,larg=.088):
    """petit trait rasé, net et légèrement en biais, dans un sourcil : couleur de peau, il suit toutes les expressions"""
    o=s.face.brow[sd]; nv=len(o.data.vertices); M=nv//11; a=np.arange(nv)%M/M*2*np.pi; val=(np.arange(nv)//M)/10.+.030*np.sin(a); at=o.data.attributes.new('raie','FLOAT','POINT'); at.data.foreach_set('value',val.astype(np.float32)); m=o.data.materials[0].copy(); o.data.materials[0]=m; nt=m.node_tree; N,L=nt.nodes.new,nt.links.new; b=nt.nodes['Principled BSDF']
    q=N('ShaderNodeAttribute'); q.attribute_name='raie'; d=N('ShaderNodeMath'); d.operation='COMPARE'; L(q.outputs['Fac'],d.inputs[0]); d.inputs[1].default_value=u; d.inputs[2].default_value=larg; r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=tuple(b.inputs['Base Color'].default_value); r.color_ramp.elements[1].color=(*(np.minimum(s.sk*1.35,1)),1); L(d.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    k=N('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; L(d.outputs[0],k.inputs[0]); k.inputs[1].default_value=-.10; k.inputs[2].default_value=1.; [L(k.outputs[0],w.inputs['Value']) for w in nt.nodes if w.type=='OUTPUT_AOV']          # presque pas d'encre sur le trait
def capuche_plate(s):
    """capuche posée à plat dans le dos : presque pas d'épaisseur"""
    q=objet(s,'capuche'); v=q['v']; y=v[:,1]; e=np.maximum(y-.46,0); v[:,1]=y-e+e*.30; v[:,2]-=.22*B.ss1(.45,1.0,y)*B.ss1(8.1,8.6,v[:,2]); v+=q['n']*.030
AC.TOUS['sourcil_raye']=sourcil_raye; AC.TOUS['capuche_plate']=capuche_plate

SITU=dict(yaw=-.14,hipr=(0,-.02,-.03),chest=(-.03,.03,-.03),head=(-.06,-.03,.12),handl=(-.62,-1.10,.35),elbl=(-1,.2,-1),mainl='ouverte',handdl=(-.15,-.10,1),handxl=(0,-1,-.1),handr=(.98,-.50,-2.30),elbr=(.95,.75,-.1),mainr='relax',handdr=(-.72,-.10,-.52),handxr=(-.30,.42,.80),footl=(-.50,-.20,0,0,-.18),footr=(.55,.25,.05,.15,.20))
def haut(x,y,z):
    """sweat sable, manches chocolat, fine couture claire"""
    m=manche_entiere(x,y,z); return [(m,'#6b3f24'),((x.abs()+z*.07-1.594).abs().inf(.020)*z.sup(6.4),'#f3ede2'),((1-m)*(z-7.30).abs().inf(.055),'#f3ede2'),((1-m)*(z-7.30).abs().inf(.028),'#6b3f24')]
def pantalon(x,y,z):
    """jogging uni, passepoil clair sur le côté"""
    return [(x.abs().sup(.50)*(y-.02).abs().inf(.022),'#d9b98a')]
TE.T['nassim']=dict(haut=haut,pan=pantalon)
