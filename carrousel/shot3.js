// node shot3.js DOSSIER : les 5 photos avec les persos 3D, 1080 x 1350. Version TikTok : node shot3.js DOSSIER 1920 slides3-vertical.html
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:+(process.argv[3]||1350)}});const O=process.argv[2]||'.';
await p.goto('file://'+__dirname+'/'+(process.argv[4]||'slides3.html'));await p.waitForFunction(()=>window.READY===1);await p.waitForTimeout(300);
for(let i=1;i<=5;i++){const el=await p.$('#t'+i);await el.screenshot({path:`${O}/p${i}.png`});}await b.close();})();
