# file.py : écrit le travail à faire (plans, dessins utiles) ; suite=1 : reprend là où ça s'est arrêté
import json
A_='/tmp/dr/avant/anim/'; R=json.load(open('/tmp/dr/plages.json')); P=[]
for p in 'p_jambes d_vante d_98 d_genou d_non d_banc e_vante e_sur e_genou e_survet e_echauf e_sprint e_pont e_respect e_fin e_banc'.split():
    a,b=R[p]; t=json.load(open(A_+p+'.json'))['t']; I=[int(round(x*24)) for x in t if a-.09<=x<=b+.09]; P.append(dict(plan=p,d=round(max(t)+.05,2),images24=I,milieu=False))
print(sum(len(q['images24']) for q in P)); json.dump(dict(plans=P,w=810,ech=3,suite=1,gros=1.,grain=.85,lumiere=[-.85,.60,.40],plus=['/tmp/studio/semaine1/gestes_fins.py','/tmp/studio/semaine1/gestes_parle.py']),open('/tmp/dr/travail.json','w'))
