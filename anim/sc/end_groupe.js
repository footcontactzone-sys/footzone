const E = {l1:'Ton groupe répond plus ?', l2:'Lance l\'appel sur la carte 📣', acc:'#38bdf8', cam:{x:0,y:2.8}, actors:t=>[0,1,2,3,4].map(i=>arrival(15+i,-3+i*1.5,10.5+(i%2)*1.5,t+2,i*.3))};
function frame(t){ endCard(t, E); }
