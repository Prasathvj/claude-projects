const {chromium}=require('playwright');const {execSync}=require('child_process');const fs=require('fs');
(async()=>{fs.mkdirSync('fr',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/demo.html');await p.waitForTimeout(800);
const F=30,D=7;for(let i=0;i<F*D;i++){await p.evaluate(t=>window.seek(t),i/F);await p.screenshot({path:`fr/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});if(i%30==0)console.log('frame',i);}
await b.close();execSync('ffmpeg -y -loglevel error -framerate 30 -i fr/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 motion_demo.mp4');
execSync('ffmpeg -y -loglevel error -ss 3.6 -i motion_demo.mp4 -frames:v 1 still_a.jpg && ffmpeg -y -loglevel error -ss 5.45 -i motion_demo.mp4 -frames:v 1 still_b.jpg');})();
