"""contrôle des 48 images : contacts, glissements, ballon, traversées, cadrage"""
import sys,os; os.makedirs('/tmp/verif5',exist_ok=True); sys.argv=['x','/tmp/verif5','540']; from plans5 import *; from controle import controle
P=plans(); d=[q['t'] for q in PM_['touches']]
print('plan 1'); controle([m],b,d,[I['tm'] for I in P[0]['images']]); print('plan 3'); controle([m],b,d,[I['tm'] for I in P[2]['images']]); print('plan 4'); controle([m],b,d,T4); controle([r],b,d,T4)
a,bb=M5; print('plan 5'); controle([a],bb,[19,23],[I['tm'] for I in P[4]['images']])
print('flash : image',30+KF,'t =',T4[KF],'| touche du crochet à t =',[q['t'] for q in PM_['touches'] if q['pied']==-1 and q['t']>20][0])
v=base4()
for t,(x,y,k) in zip(T4,fenetres(v)): q=cadrage.bilan(v,t,t); print('  t %.2f Mehdi %.0f%% Rayan %.0f%%'%(t,100*q['m']['haut']*k,100*q['r']['haut']*k),end='')
print()
