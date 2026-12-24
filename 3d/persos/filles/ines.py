"""Inès : visage A choisi par Kilyan le 22/12 (19 h 25), sourcils de C, yeux validés à ne plus toucher (au repos)."""
from fiches import BASE
EXPR=dict(neutre={},
    determinee=dict(bz0=.185,bfin=.270,barc=.045,bep=.027,hu=.092,sourire=.004,lw=.180,ride=0.),
    contente=dict(bz0=.255,bfin=.240,barc=.075,hb=.056,hu=.094,sourire=.060,lw=.250,ouv=.150,dents=.52,plis=1.,joue=(.475,-.615,-.345,.29,.262,.225),lh=.040,lb=.052),
    enervee=dict(bz0=.130,bfin=.300,barc=.030,bep=.030,hu=.082,hb=.066,sourire=-.034,lw=.172,ride=1.,lh=.046,lb=.058))
_L=lambda A,B:dict(lu=.10+(1-A)/.9,ll=.02+(1-B)/.8)                              # ouvertures validées (hauteurs des yeux) -> réglages de paupières
def _p(e,A,B,**k): d={a:b for a,b in EXPR[e].items() if a not in('hu','hb','joue')}; return dict(d,**_L(A,B),**k)
EXPRESSIONS=dict(neutre={},determinee=_p('determinee',.92,1.),content=_p('contente',.94,.70,jo=1.),enerve=_p('enervee',.82,.825)); EXPRESSIONS['surprise']=dict(bz0=.325,bfin=.262,barc=.088,sourire=.014,lw=.146,ouv=.155,ov=1.,lu=0.,ll=0.,es=1.17)          # sourcils levés en arc, jamais froncés (demandé le 22/12 à 23 h 49)
EXPRESSIONS['contente'],EXPRESSIONS['enervee']=EXPRESSIONS['content'],EXPRESSIONS['enerve']
def config(e='neutre'): return dict(BASE,longueurs=('queue',),racine=((.10,.36,1.17),(.45,1.50)),elastique='#facc15',hair='queue_ines',visage=dict(encre='#07040c',trait=1.32,monte=.004))
