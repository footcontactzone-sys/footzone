// vraie appli FootZone (index.html du dépôt) lancée en local avec des joueurs d'exemple. Rien n'est écrit dans Supabase : tout est intercepté.
const {chromium}=require('/opt/npm-tools/node_modules/playwright'),fs=require('fs');
const C='/tmp/cdn/node_modules/',M={'leaflet.min.js':C+'leaflet/dist/leaflet.js','leaflet.markercluster.js':C+'leaflet.markercluster/dist/leaflet.markercluster.js','supabase.js':C+'@supabase/supabase-js/dist/umd/supabase.js','leaflet.min.css':C+'leaflet/dist/leaflet.css','MarkerCluster.css':C+'leaflet.markercluster/dist/MarkerCluster.css'};
const av=n=>'http://localhost:8765/av/'+n+'.jpg';
const J=[['mehdi','Mehdi','mehdi_du_city','Attaquant',23,1],['yanis','Yanis','yanis.roulette','Milieu',17,1],['jordan','Jordan','jordan_le_vanneur','Ailier',14,1],['moussa','Moussa','moussa_mur','Défenseur',9,1],['enzo','Enzo','enzo_genou','Attaquant',7,1],['karim','Karim','karim_jarrive','Milieu',5,1],['rayan','Rayan','rayan_revanche','Défenseur',3,1],['kevin','Kévin','coach_kevin','Gardien',2,1],['lucas','Lucas','lucas_nouveau','Milieu',2,1],['idriss','Idriss','idriss_69','Défenseur',2],['walid','Walid','walid_gants','Gardien',1],['amine','Amine','amine_retourne','Attaquant',1],['theo','Théo','theo_poteau','Attaquant',1]];
const P=J.map(([id,pseudo,handle,poste,n,a])=>({id,pseudo,handle,poste,avatar_url:a?av(id):null,is_bot:false,points:n,cgu_ok_at:'2026-01-01',ville:'Lyon',departement:'69',region:'84'}));
const V=[];J.forEach(j=>{for(let i=0;i<j[4];i++)V.push({joueur_id:j[0],voter_id:'v'+i,terrain_id:'t1'});});
const T=[{id:'t1',nom:'City stade · Lyon',ville:'Lyon',type:'city',lat:45.75,lng:4.85,nb_avis:12,note:4.6}];
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:402,height:874},deviceScaleFactor:3,hasTouch:true,isMobile:true});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,160)));
await p.route(/cdnjs|jsdelivr/,r=>{const f=M[r.request().url().split('/').pop()];f?r.fulfill({path:f,contentType:f.endsWith('css')?'text/css':'application/javascript'}):r.abort();});
await p.route(/tile|arcgis|openstreetmap|geo\.api|api-adresse/,r=>r.abort());
await p.route(/localhost:8765\/av\//,r=>r.fulfill({path:__dirname+'/'+r.request().url().split('/').pop(),contentType:'image/jpeg'}));
await p.route(/supabase\.co/,r=>{const u=decodeURIComponent(r.request().url()),t=(u.match(/rest\/v1\/(?:rpc\/)?(\w+)/)||[])[1];let d=[];const h={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'};
 if(r.request().method()==='OPTIONS')return r.fulfill({status:200,headers:h});
 if(t==='terrain_votes')d=V;if(t==='profiles')d=P;if(t==='terrains')d=T;r.fulfill({status:200,headers:h,contentType:'application/json',body:JSON.stringify(d)});});
await p.addInitScript(()=>{for(const [k,v] of [['fz_intro_done','1'],['fz_consent','1']])try{localStorage.setItem(k,v)}catch(e){}});
await p.goto('http://localhost:8765/index.html',{waitUntil:'domcontentloaded'});await p.addStyleTag({content:':root{--sat:0px!important}'});await p.evaluate(()=>{window.installNudge=()=>{};});await p.waitForTimeout(2500);
await p.evaluate(()=>{document.querySelectorAll('#splash,#intro').forEach(e=>e.remove());RK_SCALES[2][3]='Ex : Rhône (69)';showTab('classements');state.rankTab='joueurs';});await p.waitForTimeout(1200);
const O=__dirname+'/cap/';fs.mkdirSync(O,{recursive:true});const shot=n=>p.screenshot({path:O+n+'.jpg',type:'jpeg',quality:97});
await shot('a0');                                                              // classement national
await p.evaluate(()=>document.getElementById('rkScaleBtn').click());for(let i=0;i<4;i++){await shot('m'+i);await p.waitForTimeout(60);}await p.waitForTimeout(400);await shot('m9');   // menu ouvert
const box=await p.evaluate(()=>{const b=[...document.querySelectorAll('.rk-menu button')].pop().getBoundingClientRect(),c=document.getElementById('rkScaleBtn').getBoundingClientRect();return {par:[b.left+b.width/2,b.top+b.height/2],btn:[c.left+c.width/2,c.top+c.height/2]};});
await p.evaluate(async()=>{document.querySelector('.rk-menu')?.remove();state.rankScale='terrain';state.rankLimit=50;setZone('t1','City stade · Lyon');syncRankChips();await fillRankZone();await renderRanking();});await p.waitForTimeout(700);
await shot('t0');                                                              // classement du terrain
const info=await p.evaluate(()=>{const s=document.getElementById('screen-classements');let e=s;while(e&&!(e.scrollHeight>e.clientHeight+4&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;window.SC=e||document.scrollingElement;
  window.BAN=[...document.querySelectorAll('#screen-classements *')].filter(x=>/Concours du Nouvel An/.test(x.textContent)&&x.getBoundingClientRect().width>300&&x.getBoundingClientRect().height<120&&x.getBoundingClientRect().height>40)[0];
  const lig=q=>{let n=[...document.querySelectorAll('#rankList .rk-name')].find(x=>x.textContent.includes(q));return n.closest('.card')};window.LR=lig('Rayan');window.AV=[...document.querySelectorAll('#podium > div > div')][1].firstElementChild;const b=x=>{const r=x.getBoundingClientRect();return [r.left,r.top,r.width,r.height].map(v=>Math.round(v))};return {ban:b(BAN),banId:BAN.id||BAN.className,mt:getComputedStyle(BAN).margin,podium:b(document.getElementById('podium')),av:b(AV),rayan:b(LR),max:SC.scrollHeight-SC.clientHeight};});
const doux=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,S1=46,S2=+(process.env.S2||292);
// 1. le podium vient au milieu, le bandeau du concours sort
await p.evaluate(()=>{SC.style.setProperty('padding-bottom','260px','important');const c=getComputedStyle(BAN);BAN.dataset.h=BAN.offsetHeight;BAN.dataset.mt=parseFloat(c.marginTop);BAN.dataset.mb=parseFloat(c.marginBottom);BAN.style.boxSizing='border-box';BAN.style.overflow='hidden';BAN.dataset.pt=parseFloat(c.paddingTop);BAN.dataset.pb=parseFloat(c.paddingBottom);});
for(let i=0;i<=20;i++){const e=doux(i/20);await p.evaluate(([e,y])=>{const k=1-e,d=BAN.dataset;BAN.style.height=d.h*k+'px';BAN.style.minHeight='0';BAN.style.marginTop=d.mt*k+'px';BAN.style.marginBottom=d.mb*k+'px';BAN.style.paddingTop=d.pt*k+'px';BAN.style.paddingBottom=d.pb*k+'px';BAN.style.opacity=Math.max(0,1-e*1.6);if(k===0)BAN.style.display='none';SC.scrollTop=y;},[e,S1*e]);await shot('p'+String(i).padStart(2,'0'));}
// 2. la photo de Mehdi grossit légèrement (boom)
const podium=await p.evaluate(()=>{const r=document.getElementById('podium').getBoundingClientRect();return [r.top,r.height]});
await p.evaluate(()=>{AV.style.position='relative';AV.style.zIndex=5;AV.style.transformOrigin='50% 60%';});
for(let i=0;i<=8;i++){await p.evaluate(z=>{AV.style.transform='scale('+z+')';},1+.16*i/8);await shot('b'+i);}
await p.evaluate(()=>{AV.style.transform='';});
// 3. la liste descend une fois jusqu'à Rayan
for(let i=0;i<=30;i++){await p.evaluate(y=>{SC.scrollTop=y;},S1+(S2-S1)*doux(i/30));await shot('s'+String(i).padStart(2,'0'));}
// 4. la ligne de Rayan s'éclaire (snipe)
const lr=await p.evaluate(()=>{const r=LR.getBoundingClientRect();LR.dataset.bg=getComputedStyle(LR).backgroundColor;return [r.top,r.height]});
for(let i=1;i<=8;i++){await p.evaluate(u=>{LR.style.setProperty('background',`rgba(255,255,255,${.20*u})`,'important');LR.style.setProperty('border-radius','12px','important');LR.style.setProperty('border-color','transparent','important');LR.style.setProperty('box-shadow',`0 0 0 7px rgba(255,255,255,${.20*u})`,'important');LR.style.position='relative';LR.style.zIndex=3;},i/8);await shot('h'+i);}
info.podium2=podium;info.lr=lr;info.S1=S1;info.S2=S2;const DY=S2;
fs.writeFileSync(O+'info.json',JSON.stringify({box,info,DY}));console.log(JSON.stringify({box,info}));
await b.close();
require('child_process').execSync(`cd ${O} && python3 -c "import cv2,glob;[cv2.imwrite(f,cv2.resize(cv2.imread(f),(830,1805),interpolation=cv2.INTER_AREA),[1,96,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]) for f in glob.glob('*.jpg')]"`);})();
