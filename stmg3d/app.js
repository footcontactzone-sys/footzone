// vraie appli FootZone (index.html du dépôt) en local : Kévin crée un match (lundi 28/12, 18 h, 10 joueurs), puis les joueurs rejoignent. Tout est intercepté, rien n'est écrit dans Supabase. Serveur local sur /home/claude/footzone, port 8765.
const {chromium}=require('/home/claude/.npm-global/lib/node_modules/playwright'),fs=require('fs');
const C='/tmp/cdn/node_modules/',M={'leaflet.min.js':C+'leaflet/dist/leaflet.js','leaflet.markercluster.js':C+'leaflet.markercluster/dist/leaflet.markercluster.js','supabase.js':C+'@supabase/supabase-js/dist/umd/supabase.js','leaflet.min.css':C+'leaflet/dist/leaflet.css','MarkerCluster.css':C+'leaflet.markercluster/dist/MarkerCluster.css'};
const av=n=>'http://localhost:8765/av/'+n+'.jpg',J=['kevin','karim','jordan','enzo','moussa','lucas','sofiane','nassim','bilal','hugo'],N={kevin:'Kévin'};
const P=J.map(id=>({id,pseudo:N[id]||id[0].toUpperCase()+id.slice(1),handle:id+'_city',avatar_url:av(id),is_bot:false,points:9,cgu_ok_at:'2026-01-01',ville:'Lyon',departement:'69',region:'84'}));
const T=[{id:'t1',nom:'City stade · Lyon',ville:'Lyon',departement:'69',type:'city',lat:45.75,lng:4.85,nb_avis:12,note_moyenne:4.6,adresse:'Lyon 7e'}];let n=0;
const MA=()=>[{id:'m1',terrain_id:'t1',created_by:'kevin',debut:'2026-12-28T17:00:00Z',places:10,niveau:'Tous niveaux',description:null,statut:'ouvert',match_joueurs:J.slice(0,n).map(i=>({match_id:'m1',user_id:i,venue_ok_at:null,checkin_at:null,profiles:{id:i,pseudo:N[i]||i,avatar_url:av(i)}}))}];
(async()=>{const b=await chromium.launch({args:['--lang=fr-FR'],env:{...process.env,LANGUAGE:'fr',LANG:'fr_FR.UTF-8'}});const c=await b.newContext({viewport:{width:402,height:+(process.env.VH||720)},deviceScaleFactor:4,hasTouch:true,isMobile:true,timezoneId:'Europe/Paris',locale:'fr-FR'});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,160)));
await p.clock.install({time:new Date('2026-12-27T17:40:00+01:00')});
await p.route(/cdnjs|jsdelivr/,r=>{const f=M[r.request().url().split('/').pop()];f?r.fulfill({path:f,contentType:f.endsWith('css')?'text/css':'application/javascript'}):r.abort();});
await p.route(/tile|arcgis|openstreetmap|geo\.api|api-adresse/,r=>r.abort());
await p.route(/localhost:8765\/av\//,r=>r.fulfill({path:__dirname+'/av/'+r.request().url().split('/').pop(),contentType:'image/jpeg'}));
await p.route(/supabase\.co/,r=>{const u=decodeURIComponent(r.request().url()),t=(u.match(/rest\/v1\/(?:rpc\/)?(\w+)/)||[])[1],m=r.request().method();let d=[];const h={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'};
 if(m==='OPTIONS')return r.fulfill({status:200,headers:h});
 if(t==='profiles')d=P;if(t==='terrains')d=T;if(t==='matchs'){if(m==='POST')n=1;d=n?MA():[];}if(t==='match_joueurs')d=n&&m!=='POST'?MA()[0].match_joueurs:[];r.fulfill({status:200,headers:h,contentType:'application/json',body:JSON.stringify(d)});});
await p.addInitScript(()=>{for(const [k,v] of [['fz_intro_done','1'],['fz_consent','1']])try{localStorage.setItem(k,v)}catch(e){}});
const O=__dirname+'/cap/',shot=async n=>p.screenshot({path:O+n+'.png'}),w=async n=>{for(let i=0;i<n;i+=100){await p.clock.runFor(100);await new Promise(r=>setTimeout(r,30));}};
await p.goto('http://localhost:8765/index.html',{waitUntil:'domcontentloaded'});await p.addStyleTag({content:':root{--sat:0px!important}'});await w(200);await shot('demarrage');
await p.evaluate(()=>{window.installNudge=()=>{};window.momentAd=()=>{};window.suggestPush=()=>{};});await w(2500);
await p.evaluate(({P,T})=>{document.querySelectorAll('#splash,#intro').forEach(e=>e.remove());state.me={id:'kevin'};state.profile=P[0];state.terrains=T;state.currentTerrain='t1';showTab('carte');},{P,T});await w(800);
await p.evaluate(()=>{openCreateMatch();document.getElementById('mDebut').value='2026-12-28T18:00';});await w(700);await shot('nouveau');
const box=await p.evaluate(()=>{const r=document.getElementById('mBtn').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]});
await p.evaluate(T=>{state.terrains=T;state.currentTerrain='t1';window.MB=createMatch();},T);await w(900);await shot('cree');
const lien=await p.evaluate(()=>new Promise(r=>{navigator.share=d=>{r(d);return Promise.resolve()};shareMatch('m1')}));
await w(4000);
for(n=1;n<=10;n++){await p.evaluate(()=>renderTerrainSheet('matchs'));await w(500);await shot('j'+n);}
const card=await p.evaluate(()=>{const c=[...document.querySelectorAll('.card')].find(x=>/\/10/.test(x.textContent)&&x.getBoundingClientRect().height<260&&x.getBoundingClientRect().height>60).getBoundingClientRect();return [c.left,c.top,c.width,c.height]});
fs.writeFileSync(O+'info.json',JSON.stringify({box,card,lien}));console.log(JSON.stringify({box,card,lien}));await b.close();})();
