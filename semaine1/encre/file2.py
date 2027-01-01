import json
A_='/tmp/dr/avant2/anim/'; R=json.load(open('/tmp/dr/plages2.json')); P=[]
for p in 'a_vu m_score z_enzo k_score a_leve f_faute f_pen u_card u_dispute u_enzo u_fin t_paix t_part'.split():
    t=json.load(open(A_+p+'.json'))['t']; I=[int(round(x*24)) for x in t if any(a-.09<=x<=b+.09 for a,b in R[p])]; P.append(dict(plan=p,d=round(max(t)+.05,2),images24=I,milieu=False)); print(p,len(I),end=' ')
print(sum(len(q['images24']) for q in P)); json.dump(dict(plans=P,w=810,ech=3,suite=1,propres=1,gros=1.,grain=.85,lumiere=[-.85,.60,.40],plus=['/tmp/studio/semaine1/gestes_fins.py','/tmp/studio/semaine1/gestes_parle.py']),open('/tmp/dr/travail.json','w'))
