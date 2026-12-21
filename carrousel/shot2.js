const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/slides2.html');await p.waitForFunction(()=>window.READY===1);await p.waitForTimeout(300);
for(let i=1;i<=5;i++){const el=await p.$('#t'+i);await el.screenshot({path:`concours-v2-${i}.png`});}await b.close();})();
