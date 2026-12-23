"""Tenues détaillées du groupe 1 : motifs calculés dans le repère du vêtement au repos (ils suivent le tissu). Aucun logo, écusson ni sponsor ; dessins inventés."""
import bpy,numpy as np,math
B=None
class V:
    """petite algèbre de noeuds : V(x)+1, abs, frac, entre…"""
    def __init__(s,nt,o): s.nt,s.o=nt,o
    def op(s,k,b=None,c=None):
        n=s.nt.nodes.new('ShaderNodeMath'); n.operation=k
        for i,v in enumerate((s,b,c)):
            if v is None: continue
            if isinstance(v,V): s.nt.links.new(v.o,n.inputs[i])
            else: n.inputs[i].default_value=float(v)
        return V(s.nt,n.outputs[0])
    __add__=lambda s,b:s.op('ADD',b); __sub__=lambda s,b:s.op('SUBTRACT',b); __mul__=lambda s,b:s.op('MULTIPLY',b); __truediv__=lambda s,b:s.op('DIVIDE',b); __radd__=__add__; __rmul__=__mul__; __rsub__=lambda s,b:s*-1+b
    def abs(s): return s.op('ABSOLUTE')
    def frac(s): return s.op('FLOORED_MODULO',1.)
    def min(s,b): return s.op('MINIMUM',b)
    def max(s,b): return s.op('MAXIMUM',b)
    def sup(s,a,d=.010): return ((s-a)/(2*d)+.5).max(0.).min(1.)                 # 1 si s > a, bord net mais lissé
    def inf(s,a,d=.010): return 1-s.sup(a,d)
def peindre(nom,fn):
    """fn(x,y,z,base) -> [(masque, couleur)] posés l'un sur l'autre ; la maille du tissu reste visible"""
    m=bpy.data.materials[nom]; nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; mix=[n for n in nt.nodes if n.type=='MIX' and n.data_type=='RGBA'][0]; a=N('ShaderNodeAttribute'); a.attribute_name='rest'; sp=N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'],sp.inputs[0]); x,y,z=[V(nt,o) for o in sp.outputs]
    for k in 'AB':
        i=[q for q in mix.inputs if q.name==k and q.type=='RGBA'][0]; c0=np.array(i.default_value[:3]); r_=[q for q in mix.inputs if q.name=='A' and q.type=='RGBA'][0]; f=getattr(peindre,'f_'+k); cur=None
        for mk,col in fn(x,y,z):
            n=N('ShaderNodeMix'); n.data_type='RGBA'; fa=[q for q in n.inputs if q.name=='Factor' and q.type=='VALUE'][0]; A_=[q for q in n.inputs if q.name=='A' and q.type=='RGBA'][0]; B_=[q for q in n.inputs if q.name=='B' and q.type=='RGBA'][0]; L(mk.o,fa); B_.default_value=(*np.minimum(B.lin(col)*f,1),1)
            if cur is None: A_.default_value=(*c0,1)
            else: L(cur,A_)
            cur=[q for q in n.outputs if q.type=='RGBA'][0]
        L(cur,i)
def teinte(amp): peindre.f_A=1-amp; peindre.f_B=1+amp*.45
def manche(x,y,z): return (x.abs()+z*.07).sup(1.02+.07*8.2,.012)*z.sup(6.4)     # couture d'épaule
def bout(x,y,z): return ((x.abs()-1.14)*.545-(z-7.86)*.839)                      # distance le long de la manche (0 épaule, 1,12 ourlet)
def haut_ancien(x,y,z):
    v=((x.abs()*.78+z)/.42).frac(); m=manche(x,y,z); return [((v-.5).abs().inf(.25,.022),'#6526cf'),((v-.5).abs().inf(.035,.02),'#a78bfa'),(z.inf(5.13),'#ffffff'),(m,'#ffffff'),(m*(bout(x,y,z)-.93).abs().inf(.035),'#7c3aed')]
def haut_yanis(x,y,z):
    m=manche(x,y,z); t=1-m; return [(t*((x/.235).frac()-.5).abs().inf(.10,.03),'#173fae'),(m*bout(x,y,z).sup(.98),'#1e3a8a'),(m*(bout(x,y,z)-.93).abs().inf(.018),'#ffffff'),(z.inf(5.12),'#1e3a8a')]
def haut_ines(x,y,z):
    m=manche(x,y,z); a=((x/.52).frac()-.5).abs(); b=((z/.60).frac()-.5).abs(); l=a+b; a2=((x/.52+.5).frac()-.5).abs(); b2=((z/.60+.5).frac()-.5).abs(); return [((l-.30).abs().inf(.045,.03),'#d99a06'),((a2+b2).inf(.12,.03),'#e3a80e'),(m*bout(x,y,z).sup(.96),'#15803d'),(z.inf(5.11),'#15803d')]
def haut_theo(x,y,z):
    m=manche(x,y,z); d=x*.72+(z-6.95)*.69; return [((1-m)*d.abs().inf(.33),'#1e3a5f'),(m*bout(x,y,z).sup(1.0),'#1e3a5f')]
def haut_karim(x,y,z):
    q=z+x.abs()*.16; d=bout(x,y,z); e=(x.abs()-1.14)*.839+(z-7.86)*.545; b=(y-.05).abs().inf(.085,.012)*d.sup(.86)*d.inf(2.72)*e.sup(.0)*x.abs().sup(1.3)          # b : bande de manche, dans le tissu (jamais décollée)
    return [(q.sup(7.62),'#f1f5f9'),(q.sup(7.80),'#7f1d1d'),(b,'#f1f5f9')]
def short(bord,cote,pip):
    def f(x,y,z):
        p=x.abs()+z*.15; return [(p.sup(.955+.525),cote),((p-1.465).abs().inf(.020),pip),(z.inf(3.60),bord),((z-3.665).abs().inf(.016),pip)]
    return f
def chausse(rev,lis,bas=None):
    def f(x,y,z):
        o=[(z.sup(1.80),rev),((z-1.735).abs().inf(.025),lis)]; return o+([(z.inf(.80),bas)] if bas else [])
    return f
def poches(s,col,fer):
    """deux poches zippées en biais, avec leur tirette"""
    import accessoires as Ac
    for sd in(-1,1):
        P=[]
        for u in np.linspace(0,1,14): x,z=sd*(.40+.20*u),6.62-.62*u; P.append(Ac.touche(s,s.dtop,np.array([x,0,z]),np.array([0,-1.,0]))+[0,-.012,0])
        P=np.array(P); s.lie(B.tubes([(P,np.full(14,.060))],B.mat(s.n+'poche',col,rough=.8),s.n+'poche',s.I),'top'); s.lie(B.tubes([(P+[0,-.036,0],np.full(14,.026))],B.mat(s.n+'pzip',fer,rough=.4),s.n+'pzip',s.I),'top'); q=P[1]+[0,-.05,0]; s.lie(B.tubes([(q+np.outer(np.linspace(0,1,4),[0,-.012,-.17]),np.array([.022,.034,.034,.026]))],B.mat(s.n+'ptir',fer,rough=.4),s.n+'ptir',s.I),'top')
def pantalon_karim(x,y,z):
    """liseré bordeaux collé au liseré blanc, d'un seul côté : deux couleurs, jamais trois bandes"""
    yy=(z-2.92).max(0.)*.0202-(2.92-z).max(0.)*-.056-.17; d=y-yy; c=(x.abs()).sup(.50); return [(c*(d+.05).abs().inf(.075),'#f1f5f9'),(c*(d+.205).abs().inf(.080),'#7f1d1d')]
T=dict(
    ancien=dict(haut=haut_ancien,short=short('#7c3aed','#7c3aed','#ffffff'),ch=chausse('#ffffff','#ffffff')),
    yanis=dict(haut=haut_yanis,short=short('#1e3a8a','#2563eb','#1e3a8a'),ch=chausse('#1e3a8a','#ffffff')),
    ines=dict(haut=haut_ines,short=short('#15803d','#15803d','#facc15'),ch=chausse('#15803d','#15803d')),
    theo=dict(haut=haut_theo,short=short('#f1f5f9','#16304f','#f1f5f9'),ch=chausse('#1e3a5f','#1e3a5f')),
    karim=dict(haut=haut_karim,pan=pantalon_karim))
def habiller(s):
    import moteur; global B; B=moteur.B; t=T.get(s.c.get('cle'))
    if not t: return
    n=s.n; teinte(.55 if s.c['type']=='sweat' else .42); peindre(n+'top',t['haut'])
    if 'short' in t: teinte(.35); peindre(n+'pan',t['short'])
    if 'pan' in t:
        for q in [q for q in s.skinned if q['o'].name.startswith(n+'bande')]: s.skinned.remove(q); bpy.data.objects.remove(q['o'])
        teinte(.55); peindre(n+'pan',t['pan'])
    if 'ch' in t: teinte(.42); peindre(n+'chauss',t['ch'])
