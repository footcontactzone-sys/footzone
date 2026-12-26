// node shot3.js DOSSIER : les 5 photos avec les persos 3D (slides3.html) en 1080 x 1350
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});const O=process.argv[2]||'.';
await p.goto('file://'+__dirname+'/slides3.html');await p.waitForFunction(()=>window.READY===1);await p.waitForTimeout(300);
for(let i=1;i<=5;i++){const el=await p.$('#t'+i);await el.screenshot({path:`${O}/p${i}.png`});}await b.close();})();
