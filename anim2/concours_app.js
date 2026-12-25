// vraie appli (index.html du dépôt) lancée en local, page du concours telle qu'elle sera le 26/12. Tout est intercepté, rien n'est écrit dans Supabase. Serveur local sur le dépôt, port 8765.
const {chromium}=require('/home/claude/.npm-global/lib/node_modules/playwright'),fs=require('fs');
const O=process.argv[2]+'/';fs.mkdirSync(O,{recursive:true});
const C='/tmp/cdn/node_modules/',M={'leaflet.min.js':C+'leaflet/dist/leaflet.js','leaflet.markercluster.js':C+'leaflet.markercluster/dist/leaflet.markercluster.js','supabase.js':C+'@supabase/supabase-js/dist/umd/supabase.js','leaflet.min.css':C+'leaflet/dist/leaflet.css','MarkerCluster.css':C+'leaflet.markercluster/dist/MarkerCluster.css'};
const av=n=>'http://localhost:8765/av/'+n+'.jpg',J=[['mehdi','Mehdi',46],['yanis','Yanis',41],['karim','Karim',37],['moussa','Moussa',30],['enzo','Enzo',22],['jordan','Jordan',17]];
const P=J.map(([id,pseudo,pts])=>({id,pseudo,handle:id+'_city',avatar_url:av(id),is_bot:false,points:pts,matchs:8,fiabilite:96,cgu_ok_at:'2026-01-01',ville:'Lyon',departement:'69',region:'84'}));
(async()=>{const b=await chromium.launch({args:['--lang=fr-FR'],env:{...process.env,LANGUAGE:'fr',LANG:'fr_FR.UTF-8'}}),c=await b.newContext({viewport:{width:402,height:+(process.env.VH||856)},deviceScaleFactor:+(process.env.DSF||2),hasTouch:true,isMobile:true,timezoneId:'Europe/Paris',locale:'fr-FR'}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,160)));
await p.clock.install({time:new Date('2026-12-26T10:02:00+01:00')});
await p.route(/cdnjs|jsdelivr/,r=>{const f=M[r.request().url().split('/').pop()];f?r.fulfill({path:f,contentType:f.endsWith('css')?'text/css':'application/javascript'}):r.abort();});
await p.route(/tile|arcgis|openstreetmap|geo\.api|api-adresse/,r=>r.abort());
await p.route(/localhost:8765\/av\//,r=>r.fulfill({path:__dirname+'/../humilie/'+r.request().url().split('/').pop(),contentType:'image/jpeg'}));
await p.route(/supabase\.co/,r=>{const u=decodeURIComponent(r.request().url()),t=(u.match(/rest\/v1\/(?:rpc\/)?(\w+)/)||[])[1],h={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'};let d=[];if(r.request().method()==='OPTIONS')return r.fulfill({status:200,headers:h});
 if(process.env.LOG)console.log(t);if(t==='profiles'||(/^classement/.test(t||'')&&!/saison/.test(t)))d=P;if(t==='fz_concours_participants')d=0;if(t==='fz_mes_filleuls')d={valides:0,en_attente:0};r.fulfill({status:200,headers:h,contentType:'application/json',body:JSON.stringify(d)});});
await p.addInitScript(()=>{for(const [k,v] of [['fz_intro_done','1'],['fz_consent','1']])try{localStorage.setItem(k,v)}catch(e){}});
const w=async n=>{for(let i=0;i<n;i+=100){await p.clock.runFor(100);await new Promise(r=>setTimeout(r,30));}},shot=n=>p.screenshot({path:O+n+'.png'});
await p.goto('http://localhost:8765/index.html',{waitUntil:'domcontentloaded'});await p.addStyleTag({content:':root{--sat:0px!important}'});await w(200);
await p.evaluate(()=>{window.installNudge=()=>{};window.momentAd=()=>{};window.suggestPush=()=>{};});await w(2500);
await p.evaluate(P=>{document.querySelectorAll('#splash,#intro').forEach(e=>e.remove());state.me={id:'mehdi'};state.profile=P[0];showTab('classements');majConcoursBanner();},P);await w(1500);await shot('a');
const box=await p.evaluate(()=>{const r=document.querySelector('#concoursBanner .card').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]});
await p.evaluate(()=>openConcours());await w(1500);await shot('b0');
const info=await p.evaluate(()=>{const s=document.getElementById('sheetShare'),b=s.querySelector('.sheet-body'),e=[s,b,...s.querySelectorAll('*')].find(x=>x.scrollHeight>x.clientHeight+40&&/(auto|scroll)/.test(getComputedStyle(x).overflowY));window.SC=e;const t=x=>{const c=[...b.children].find(q=>q.textContent.includes(x)).getBoundingClientRect(),z=e.getBoundingClientRect();return [c.top-z.top+e.scrollTop,c.height,z.top,z.height]};return {cls:e.className||e.id,max:e.scrollHeight-e.clientHeight,rec:t('Le meilleur recruteur'),act:t('Le joueur le plus actif')}});
const cib=([y,h,,H])=>Math.max(0,Math.min(info.max,y+h/2-H/2)),S1=cib(info.rec),S2=cib(info.act),N=12,ez=u=>u*u*(3-2*u);
for(let i=1;i<=N;i++){await p.evaluate(v=>{SC.scrollTop=v},S1*ez(i/N));await shot('s1_'+String(i).padStart(2,'0'));}
for(let i=1;i<=N;i++){await p.evaluate(v=>{SC.scrollTop=v},S1+(S2-S1)*ez(i/N));await shot('s2_'+String(i).padStart(2,'0'));}
fs.writeFileSync(O+'info.json',JSON.stringify({box,S1,S2,...info}));console.log(JSON.stringify({box,S1,S2,...info}));await b.close();})();
