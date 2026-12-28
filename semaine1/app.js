// vraie appli FootZone (index.html du dépôt) en local, port 8765 : captures pour les 6 vidéos. Tout est intercepté, rien n'est écrit dans Supabase. Joueurs inventés.
// node app.js classement|match|score|concours
const {chromium}=require('/home/claude/.npm-global/lib/node_modules/playwright'),fs=require('fs');const Q=process.argv[2];
const C='/tmp/cdn/node_modules/',M={'leaflet.min.js':C+'leaflet/dist/leaflet.js','leaflet.markercluster.js':C+'leaflet.markercluster/dist/leaflet.markercluster.js','supabase.js':C+'@supabase/supabase-js/dist/umd/supabase.js','leaflet.min.css':C+'leaflet/dist/leaflet.css','MarkerCluster.css':C+'leaflet.markercluster/dist/MarkerCluster.css'};
const av=n=>fs.existsSync(__dirname+'/av/'+n+'.jpg')?'http://localhost:8765/av/'+n+'.jpg':null,J=['nassim','karim','jordan','enzo','moussa','lucas','sofiane','kevin','bilal','hugo','mehdi','yanis','rayan'],N={kevin:'Kévin'};let PTS={};
const P=()=>J.map((id,i)=>({id,pseudo:N[id]||id[0].toUpperCase()+id.slice(1),handle:id+'_city',avatar_url:av(id),is_bot:false,points:PTS[id]||9,pts_verifies:PTS[id]||9,confiance:.92,buts:3,passes:2,poste:['Attaquant','Milieu','Défenseur'][i%3],cgu_ok_at:'2026-01-01',ville:'Lyon',departement:'69',region:'84'}));
const T=[{id:'t1',nom:'City stade · Lyon',ville:'Lyon',departement:'69',type:'city',lat:45.75,lng:4.85,nb_avis:12,note_moyenne:4.6,adresse:'Lyon 7e'}];let n=0,etat={},CF=JSON.parse(process.env.CF||'{}');
const debut=CF.debut||'2026-12-30T17:00:00Z';
const MA=()=>[{id:'m1',terrain_id:'t1',created_by:etat.par||'nassim',soumis_par:etat.soumis||null,debut,places:10,niveau:CF.niveau||'Tous niveaux',description:null,statut:etat.statut||'ouvert',points_ok:etat.points||false,confiance:etat.conf||null,serie:CF.serie?'s1':null,equipes:etat.eq||[],rencontres:etat.re||[],match_equipes:etat.eq||[],match_rencontres:etat.re||[],match_joueurs:J.slice(0,n).map((i,k)=>({match_id:'m1',user_id:i,venue_ok_at:null,checkin_at:null,present:true,buts:0,passes:0,equipe_id:etat.eq?etat.eq[k%2].id:null,vote:(etat.votes||{})[i]||null,profiles:{id:i,pseudo:N[i]||i[0].toUpperCase()+i.slice(1),avatar_url:av(i)}}))}];
(async()=>{const b=await chromium.launch({args:['--lang=fr-FR'],env:{...process.env,LANGUAGE:'fr',LANG:'fr_FR.UTF-8'}});const c=await b.newContext({viewport:{width:402,height:+(process.env.VH||874)},deviceScaleFactor:4,hasTouch:true,isMobile:true,timezoneId:'Europe/Paris',locale:'fr-FR'});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));
await p.clock.install({time:new Date(CF.now||'2026-12-29T17:40:00+01:00')});
await p.route(/cdnjs|jsdelivr/,r=>{const f=M[r.request().url().split('/').pop()];f?r.fulfill({path:f,contentType:f.endsWith('css')?'text/css':'application/javascript'}):r.abort();});
await p.route(/tile|arcgis|openstreetmap|geo\.api|api-adresse/,r=>r.abort());
await p.route(/localhost:8765\/av\//,r=>r.fulfill({path:__dirname+'/av/'+r.request().url().split('/').pop(),contentType:'image/jpeg'}));
await p.route(/supabase\.co/,r=>{const u=decodeURIComponent(r.request().url()),t=(u.match(/rest\/v1\/(?:rpc\/)?(\w+)/)||[])[1],m=r.request().method();let d=[];const h={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'};
 if(m==='OPTIONS')return r.fulfill({status:200,headers:h});
 if(t==='profiles')d=P();if(t==='terrains')d=T;if(t==='matchs'){if(m==='POST')n=1;d=n?MA():[];if((r.request().headers().accept||'').includes('object'))d=d[0]||null;}if(t==='match_joueurs')d=n&&m!=='POST'?MA()[0].match_joueurs:[];if(t==='match_equipes')d=etat.eq||[];if(t==='match_rencontres')d=etat.re||[];
 if(t==='classement_saison')d=(CF.cl||[['nassim',46],['karim',38],['jordan',31],['moussa',24],['lucas',17],['enzo',11]]).map(([id,v])=>({...P().find(x=>x.id===id),points:v}));if(t==='fz_concours_participants')d=CF.part||7;if(t==='fz_concours_parrains'||t==='concours_parrains')d=[];
 if(process.env.DBG)console.log(m,t);r.fulfill({status:200,headers:h,contentType:'application/json',body:JSON.stringify(d)});});
await p.addInitScript(()=>{for(const [k,v] of [['fz_intro_done','1'],['fz_consent','1']])try{localStorage.setItem(k,v)}catch(e){}});
const O=__dirname+'/cap/'+(CF.pre||''),shot=async n=>p.screenshot({path:O+n+'.png'}),w=async n=>{for(let i=0;i<n;i+=100){await p.clock.runFor(100);await new Promise(r=>setTimeout(r,30));}},info={};
const boite=async f=>p.evaluate(f);
await p.goto('http://localhost:8765/index.html',{waitUntil:'domcontentloaded'});await p.addStyleTag({content:':root{--sat:0px!important}'});
await p.evaluate(()=>{window.installNudge=()=>{};window.momentAd=()=>{};window.suggestPush=()=>{};});await w(2500);
await p.evaluate(({P,T})=>{document.querySelectorAll('#splash,#intro').forEach(e=>e.remove());state.me={id:'nassim'};state.profile=P[0];state.terrains=T;state.currentTerrain='t1';showTab('carte');},{P:P(),T});await w(800);
if(Q==='classement'){
 // à chaque match joué, Nassim remonte dans le classement de sa ville
 const base={mehdi:41,yanis:37,jordan:33,moussa:28,karim:24,enzo:19,lucas:15,rayan:12,bilal:9,hugo:7,sofiane:6,kevin:3};
 await p.evaluate(()=>{showTab('classements');state.rankTab='joueurs';});await w(700);
 await p.evaluate(async()=>{const x=[...document.querySelectorAll('#screen-classements *')].filter(x=>/Concours du Nouvel An/.test(x.textContent)&&x.getBoundingClientRect().height<120&&x.getBoundingClientRect().height>40)[0];if(x)x.remove();state.rankScale='ville';setZone('Lyon','Lyon','69');syncRankChips();await fillRankZone();});await w(600);
 let k=0;for(const v of [18,27,35,44]){PTS={...base,nassim:v};await p.evaluate(()=>renderRanking());await w(700);await shot('cl'+k);
  info['cl'+k]=await p.evaluate(()=>{const e=[...document.querySelectorAll('#rankList .card, #podium > div > div')].find(x=>/Nassim/.test(x.textContent));const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]});k++;}
}
if(Q==='match'){
 await p.evaluate(()=>openCreateMatch());await p.evaluate(CF=>{document.getElementById('mDebut').value=CF.local;if(CF.niveau&&!CF.tard)document.getElementById('mNiveau').value=CF.niveau;},CF);await w(700);await shot('nouveau');
 info.niveau=await boite(()=>{const r=document.getElementById('mNiveau').getBoundingClientRect();return [r.left,r.top,r.width,r.height]});info.repete=await boite(()=>{const r=document.getElementById('mRepeat').getBoundingClientRect();return [r.left,r.top,r.width,r.height]});info.date=await boite(()=>{const r=document.getElementById('mDebut').getBoundingClientRect();return [r.left,r.top,r.width,r.height]});
 if(CF.niveau){await p.evaluate(CF=>{document.getElementById('mNiveau').value=CF.niveau;},CF);await w(200);await shot('niveau');}
 if(CF.repete){await p.evaluate(CF=>{document.getElementById('mRepeat').value=CF.repete;},CF);await w(200);await shot('repete');}
 info.btn=await boite(()=>{const r=document.getElementById('mBtn').getBoundingClientRect();return [r.left,r.top,r.width,r.height]});
 await p.evaluate(T=>{state.terrains=T;state.currentTerrain='t1';window.MB=createMatch();},T);await w(900);await shot('cree');
 info.lien=await p.evaluate(()=>new Promise(r=>{navigator.share=d=>{r(d);return Promise.resolve()};shareMatch('m1')}));await w(3600);
 const L=CF.joue||[1,4,8,10];for(const q of L){n=q;await p.evaluate(()=>renderTerrainSheet('matchs'));await w(500);await shot('j'+q);}
 info.card=await boite(()=>{const c=[...document.querySelectorAll('.card')].find(x=>/\/10/.test(x.textContent)&&x.getBoundingClientRect().height<300&&x.getBoundingClientRect().height>60).getBoundingClientRect();return [c.left,c.top,c.width,c.height]});
}
if(Q==='score'){
 n=10;etat={par:'nassim',eq:[{id:'e1',match_id:'m1',nom:'Équipe Karim',ordre:0},{id:'e2',match_id:'m1',nom:'Équipe Moussa',ordre:1}]};
 await p.evaluate(()=>openTerrain('t1'));await w(600);await p.evaluate(()=>renderTerrainSheet('matchs'));await w(600);await shot('avant');
 await p.evaluate(()=>openResultat('m1'));await w(900);await shot('res0');
 for(const [i,a,b] of [[1,3,2],[2,5,4]]){await p.evaluate(([a,b])=>{state.resRows[0][1]=a;state.resRows[0][2]=b;drawResRows();},[a,b]);await w(200);await shot('res'+i);}
 info.score=await boite(()=>{const r=document.querySelector('#resRows .card').getBoundingClientRect();return [r.left,r.top,r.width,r.height]});
 etat={...etat,statut:'joue',soumis:'nassim',re:[{id:'r1',match_id:'m1',equipe1:'e1',score1:5,score2:4,equipe2:'e2',ordre:0}],votes:{}};
 await p.evaluate(()=>closeSheets());await w(400);await p.evaluate(()=>openTerrain('t1'));await w(500);
 const V=['karim','moussa'];for(let k=0;k<=2;k++){etat.votes=Object.fromEntries(V.slice(0,k).map(x=>[x,'ok']));etat.points=k>=2;etat.conf=k>=2?.94:null;await p.evaluate(()=>renderTerrainSheet('matchs'));await w(600);await shot('conf'+k);}
 info.card=await boite(()=>{const c=[...document.querySelectorAll('.card')].find(x=>/confirm|Points|attente/i.test(x.textContent)&&x.getBoundingClientRect().height<420&&x.getBoundingClientRect().height>60);const r=c.getBoundingClientRect();return [r.left,r.top,r.width,r.height]});
}
if(Q==='concours'){await p.evaluate(()=>openConcours());await w(1200);await shot('concours');info.h=1;}
fs.writeFileSync(O+Q+'.json',JSON.stringify(info));console.log(JSON.stringify(info));await b.close();})();
