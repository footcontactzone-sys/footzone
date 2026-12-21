const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/m.html');await p.waitForFunction(()=>window.READY===1);fs.mkdirSync(__dirname+'/fr',{recursive:true});
const N=Math.round(17.5*30);for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${__dirname}/fr/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:88});}await b.close();})();
