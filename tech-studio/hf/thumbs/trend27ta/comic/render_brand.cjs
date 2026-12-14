const {chromium}=require('playwright');const fs=require('fs');
const V={baloo:['baloo-thambi-2-tamil-800-normal.woff2','montserrat-latin-900-normal.woff2',124],mukta:['mukta-malar-tamil-800-normal.woff2','archivo-black-latin-400-normal.woff2',128]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const k of ['junior','freshers'])for(const [v,[ta,lat,sz]] of Object.entries(V)){
 const h=fs.readFileSync('brand.html','utf8').replace('BASE',`base_${k}.png`).replace('TAFONT',ta).replace('LATFONT',lat).replace('SIZE',sz).replaceAll('L1','AI-ஆல').replaceAll('L2','வேலை போச்சா?!');
 fs.writeFileSync('_t.html',h);await p.goto('file://'+process.cwd()+'/_t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:`brand_${k}_${v}.png`});}
await b.close();fs.unlinkSync('_t.html');})();
