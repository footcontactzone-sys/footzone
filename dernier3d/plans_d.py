# « Le dernier du classement », étape 3 (2/01/2027) : images fixes des deux couvertures et de la fin. À charger après blinde7/plans_b7.py
import gros_plan as GPD
if 'CACHE_D' not in globals(): CACHE_D=[]
ASSIS=lambda **k:dict(dict(yaw=.0,hip=(0,-.05,HB-.12),hipr=(-.20,0,0),chest=(.14,.0,.0),head=(.02,.0,.0),epaules=.06,footl=(-.70,-2.75,0,0,-.12),footr=(.80,-2.65,0,0,.16),kneel=(-.30,-.5,1.),kneer=(.35,-.5,1.),mainl='genou',handdl=(.9,-5.6,-6.2),handxl=(-.117,.534,-.837),elbl=(-1.2,.30,.2),mainr='genou',handdr=(-.9,-5.2,-6.6),handxr=(.117,.534,-.837),elbr=(1.2,.35,.2),vers=dict(l=(('k',-1),GL),r=(('k',1),(.0,-.30,.75)))),**k)
BLASE=dict(bi=.075,bo=-.045,ba=-.05,lu=.30,ll=.05,mw=.20,cl=-.055,cr=-.040,gz=.62)          # il lève les yeux vers son numéro, sans un mot
DEPITE=dict(bi=.085,bo=-.050,ba=-.05,lu=.26,ll=.06,mw=.20,cl=-.065,cr=-.050,gx=.0,gz=.0)
CHERCHE=dict(bi=.075,bo=.06,ba=.10,lu=.02,ll=.02,mw=.21,cl=.005,cr=.03,gx=.75,gz=.05)
import garcons as GAR_
def karim_():
    """Karim comme dans « 1 degré », avec un nez bien visible (règle du 1/01, 17 h 49)"""
    L=[x for x in GAR_.config('karim').get('accessoires',[]) if x[0] not in('nez_relief','oreille_propre')]; return P_('karim',accessoires=L+[('nez_relief',-.385,1.08,.33,1.25,1.15,1.,1.15),('oreille_propre',)])          # le col du survêtement : corrigé par « Persos 3D » (2/01, 12 h 12), attendre sa version
def assis_(P,e,x): met('karim',P,e,x,YB_-.15,prep=lambda p,P:(MP.ajoute(p,'genou',(-1,1)),P)[1])
def c_visage():
    """couverture 1 : gros plan de Karim, seul sur le banc, qui regarde son numéro"""
    enseigne(0); ouvre(0) if CACHE_D else None; fins('banc_d',lambda:outils.banc(XB,YB_,0.)); karim_(); x=XB; assis_(ASSIS(yaw=.10,chest=(.20,.02,.05),head=(-.20,.05,.10)),BLASE,x); soigne('karim'); lum(x,YB_-2,7,.95); lumiere_froide(); return dict(cam=(x+.1,YB_-13.,7.1),to=(x+.05,YB_,7.75),lens=42,trait=.44,petit=.2,bouge=['karim'],lumiere=(-.80,.65,.40))
def c_banc():
    """couverture 2 : le banc en entier, Karim au bout ; la place vide est mieux classée que lui"""
    enseigne(0); ouvre(0) if CACHE_D else None; fins('banc_d',lambda:outils.banc(XB,YB_,0.)); karim_(); x=XB-2.35; assis_(ASSIS(yaw=.18,chest=(.22,.0,-.05),head=(.06,-.05,-.52)),dict(DEPITE,gx=.55,gz=.35),x); soigne('karim'); lum(x+1,YB_-3,6,.95); lumiere_froide(); return dict(ombres_sol=ombres(ombres_debout('karim',1.3)),cam=(XB-.1,YB_-29.,6.6),to=(XB-.1,YB_,6.9),lens=42,trait=.40,petit=.2,bouge=['karim'],lumiere=(-.80,.65,.40))
COIN_F=(-31.6,-21.3,10.6,14.4,71.55); VUE_FD=((-24.,36.,10.6),(-24.,60.,10.6),30)
def comptoir():
    o=boxo('comptoir',(-26.,65.2,2.35),(15.,1.5,4.7),B.mat('cptr','#c2273f',rough=.6),122); q=boxo('comptoir',(-26.,65.0,4.85),(15.8,2.1,.35),B.mat('cptd','#f4ead8',rough=.5),123); bache('bachefin',*COIN_F[:4],COIN_F[4],'#1b55cf'); return 1
def ouvre(on):
    """devant le snack : sans le grillage du fond, sans l'enseigne (la bâche la remplace) ni les lampadaires ; vitrine moins forte. on=0 : tout revient"""
    if on and not CACHE_D:
        for o in list(bpy.data.objects):
            n=o.name.split('.')[0]; X=[v.co[1] for v in o.data.vertices] if o.type=='MESH' else [q.co[1] for w in o.data.splines for q in w.points] if o.type=='CURVE' else []
            if (n in('grille','pot','mat','matp','proj','lampe','lamp','lampadaire','boule','globe') and X and min(X)>44) or n in('ens','enscadre','enspied'): CACHE_D.append((o,o.hide_render))
        for o in list(bpy.data.objects):
            if o.type in('MESH','CURVE') and not any(o is q[0] for q in CACHE_D):
                V=np.array([tuple(v.co)[:3] for v in o.data.vertices]) if o.type=='MESH' else np.array([tuple(q.co)[:3] for w in o.data.splines for q in w.points]); 
                if len(V) and abs(np.median(V[:,0])+24)<2.5 and 62<np.median(V[:,1])<69 and np.ptp(V[:,0])<6 and V[:,2].max()>13: CACHE_D.append((o,o.hide_render)); print('CACHE',o.name,flush=True)
    for o,h in CACHE_D: o.hide_render=True if on else h
    for m in bpy.data.materials:
        if m.name.split('.')[0]=='vit' and m.node_tree: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.15 if on else 3.
def c_fin():
    """fin : Karim cherche le numéro 1 ; derrière lui, flou, le gérant du snack essuie son comptoir"""
    enseigne(0); ouvre(1); fins('fin_d',comptoir); karim_(); X,Y=-22.3,49.5
    met('karim',dict(yaw=.16,chest=(-.05,.0,-.04),head=(-.06,.03,-.30),epaules=.0,footl=(-.50,.05,0,0,-.18),footr=(.55,-.1,0,0,.2)),CHERCHE,X,Y)
    met('gerant',dict(yaw=.10,chest=(.14,.0,.0),head=(.02,.0,.10),footl=(-.50,.05,0,0,-.18),footr=(.55,-.1,0,0,.2),handr=(.12,-.55,-2.85),elbr=(1,.5,-.3),handl=(-.12,-.55,-2.85),elbl=(-1,.5,-.3),mainr='relax',mainl='relax'),'TRANQUILLE',-27.7,67.0)
    soigne('karim'); lum(X,Y-2,9,.9); lumiere_froide(); return dict(cam=VUE_FD[0],to=VUE_FD[1],lens=VUE_FD[2],trait=.42,petit=.2,bouge=['karim','gerant'],lumiere=(-.80,.65,.40))
