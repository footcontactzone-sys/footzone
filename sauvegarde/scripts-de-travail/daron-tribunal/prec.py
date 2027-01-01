import sys; sys.argv=['x','/tmp/_.mp4']; sys.path.insert(0,'/tmp/studio/semaine1')
s=open('/tmp/studio/semaine1/v_daron2.py').read().split('T1=None')[0]; exec(s)
R=dict(e_vante=(0,C1),d_vante=(0,C2-C1),e_sur=(0,T4-C2),e_genou=(.8,TS-T4+.8),e_survet=(0,C3-TS),d_98=(0,C4-C3),e_echauf=(C4-TEC,TSP-TEC),e_sprint=(0,C5-TSP),d_genou=(0,C6-C5),e_pont=(C6-TPF,C7-TPF),p_jambes=(0,C8-C7),e_respect=(0,TB-C8),e_fin=(0,C9-TX),d_non=(0,TZ-C9),e_banc=(0,max(C10-TZ,1.9)),d_banc=(0,C11-C10))
import json
n=0
for p,(a,b) in R.items():
    t=json.load(open('/tmp/studio/semaine1/anim/%s.json'%p))['t']; k=[x for x in t if a-.09<=x<=b+.09]; n+=len(k); print(p,round(a,2),round(b,2),'utiles',len(k),'sur',len(t))
print(n,'dessins utiles', 'cartes:',TB,TX)
json.dump(R,open('/tmp/dr/plages.json','w'))
