import sys,json; sys.argv=['x','/tmp/_.mp4']; sys.path.insert(0,'/tmp/studio/semaine1')
s=open('/tmp/studio/semaine1/v_tribunal2.py').read().split('T1=None')[0]; exec(s)
R=dict(u_card=[(0,TC),(3.4,3.4)],u_dispute=[(0,C1-TC),(.95,C4-TSC+.95)],a_vu=[(0,TY-C1)],u_enzo=[(0,C2-TE)],z_enzo=[(0,C3-C2)],k_score=[(0,C5-C4)],m_score=[(0,TB-C5)],t_paix=[(0,TX-TAF)],u_fin=[(0,C6-TX)],f_faute=[(0,C7-C6)],a_leve=[(0,TZ-C7)],t_part=[(0,C8-TZ),(1.25,2.0)],f_pen=[(0,C9-C8)])
n=0
for p,L in R.items():
    t=json.load(open('/tmp/studio/semaine1/anim/%s.json'%p))['t']; k=[x for x in t if any(a-.09<=x<=b+.09 for a,b in L)]; n+=len(k); print(p,[(round(a,2),round(b,2)) for a,b in L],'utiles',len(k),'sur',len(t))
print(n,'t_vide',TY2,TE); json.dump(R,open('/tmp/dr/plages2.json','w'))
