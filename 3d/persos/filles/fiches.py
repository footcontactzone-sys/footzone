"""Inès : trois propositions de visage. Couleurs, tenue, corps et queue-de-cheval identiques."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'v2'))
BASE=dict(cle='ines',nom='Inès la Sniper',age=22,taille=1.68,skin='#c98f62',lip='#a8483f',hc='#2b170e',blush=.34,hair='queue_bouclee',cou_z=-.14,elastique='#15803d',seuil=1.,cou=.232,coup=.268,tete=(.93,.97,1.0),
    fondu=dict(ligne=([-1.2,-.66,-.50,-.34,-.20,-.10,.06,.22,.36,.60,.85,1.2],[.64,.57,.47,.33,.14,.04,.13,.13,-.10,-.40,-.54,-.58]),lf=.585,w=.05,flou=2,yt=-.57,dt=.07,net=.08,irr=.03,co=.12,d=.97),
    type='maillot',top='#facc15',topd='#b7791f',pants='#18181b',shoe='#fb7185',sole='#f8fafc',sw='#18181b',lacets='#ffffff',chaussettes='#facc15',ep_col=.080,col='#15803d',
    carrure=dict(ep=.81,tx=.86,ta=.80,ha=.98,ty=.90,br=.76,cu=.94,buste=.10),main=.90,pied=.92,accessoires=[('numero',10,'#18181b')],decals=[])
VISAGES=dict(
    # A : ovale doux, regard franc, petit nez droit
    A=dict(),
    # B : visage plus rond et court, grands yeux, sourcils droits plus fournis, nez rond, lèvres pleines, taches de rousseur
    B=dict(wx=(.05,.230,.425,.610,.750,.835,.865,.885,.900),joue=(.47,-.60,-.42,.31,.275,.26),hu=.124,hb=.094,tilt=.015,ir=.121,el=.396,ex=.396,nez=dict(p=-.040,l=-.035,w=1.32,r=1.18,c=.026,dos=1.12),lw=.178,lh=.066,lb=.080,barc=.022,bz0=.262,bfin=.252,bep=.034,taches=70),
    # C : visage plus long et sculpté, pommettes hautes, yeux félins, nez plus long, sourcils arqués, grande bouche, grain de beauté
    C=dict(wx=(.05,.190,.335,.485,.630,.775,.855,.885,.900),joue=(.50,-.60,-.26,.25,.23,.16),hu=.088,hb=.064,tilt=.095,ir=.100,el=.408,ex=.402,nez=dict(p=.022,l=.040,w=.92,r=.90,c=.002,dos=1.0),lw=.212,lh=.052,lb=.070,lz=-.675,barc=.066,bz0=.230,bfin=.255,bep=.022,grain_b=1))
PLUS=dict(A={},B=dict(tete=(.96,.97,.955)),C=dict(tete=(.90,.97,1.045)))
def config(v): return {**BASE,**PLUS[v],'visage':VISAGES[v]}
