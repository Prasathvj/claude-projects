const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [base,out] of [['base_junior.png','comic_junior.png'],['base_freshers.png','comic_freshers.png']]){
 const h=fs.readFileSync('comic.html','utf8').replace('BASE',base).replaceAll('L1','AI-ஆல').replaceAll('L2','வேலை போச்சா?!');
 fs.writeFileSync('_t.html',h);await p.goto('file://'+process.cwd()+'/_t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:out});}
await b.close();})();
