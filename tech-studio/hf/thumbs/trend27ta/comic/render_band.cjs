const {chromium}=require('playwright');const fs=require('fs');
const V={baloo:['baloo-thambi-2-tamil-800-normal.woff2','montserrat-latin-900-normal.woff2',126,8],mukta:['mukta-malar-tamil-800-normal.woff2','archivo-black-latin-400-normal.woff2',140,10],catamaran:['catamaran-tamil-900-normal.woff2','archivo-black-latin-400-normal.woff2',124,6]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const k of ['junior','freshers'])for(const [v,[ta,lat,sz,dy]] of Object.entries(V)){
 const h=fs.readFileSync('band.html','utf8').replace('BASE',`base_${k}.png`).replace('TAFONT',ta).replace('LATFONT',lat).replace('SIZE',sz).replace('DY',dy);
 fs.writeFileSync('_t.html',h);await p.goto('file://'+process.cwd()+'/_t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:`band_${k}_${v}.png`});}
await b.close();fs.unlinkSync('_t.html');})();
