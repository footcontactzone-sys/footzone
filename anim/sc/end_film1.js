const E = {l1:'Ton match peut être complet ce soir', l2:'Crée-le sur la carte ⚽', acc:'#22c55e', acc2:'#86efac', cam:{x:.5, y:3}, actors:t=>[0,1,2,3,4,5].map(i=>({id:30+i, x:-3+i*1.2, z:10.5+(i%2)*1.6, mood:['laugh','smile','talk'][i%3], wave: i%2==0}))};
function frame(t){ endCard(t, E); }
