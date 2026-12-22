"""Inès : visage A choisi par Kilyan le 22/12 (19 h 25), sourcils de C, yeux validés à ne plus toucher (au repos)."""
from fiches import BASE
EXPR=dict(neutre={},
    determinee=dict(bz0=.185,bfin=.270,barc=.045,bep=.027,hu=.092,sourire=.004,lw=.180,ride=0.),
    contente=dict(bz0=.255,bfin=.240,barc=.075,hb=.056,hu=.094,sourire=.060,lw=.250,ouv=.150,dents=.52,plis=1.,joue=(.475,-.615,-.345,.29,.262,.225),lh=.040,lb=.052),
    enervee=dict(bz0=.130,bfin=.300,barc=.030,bep=.030,hu=.082,hb=.066,sourire=-.034,lw=.172,ride=1.,lh=.046,lb=.058))
def config(e='neutre'): return dict(BASE,elastique='#facc15',hair='queue_ines',visage=dict(dict(encre='#07040c',trait=1.32,monte=.004),**EXPR[e]))
