const {S,css}=require('./acc');const {chromium}=require('playwright');const cp=require('child_process');
(async()=>{const D=+process.argv[2],N=180,k=3;const b=await chromium.launch();const W=1080*D,H=1350*D;const fs=require('fs');const dir='fa'+D;fs.mkdirSync(dir,{recursive:true});
const job=async j=>{const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:D});await p.setContent(`<style>${css}</style><div class="f" style="width:1080px;height:1350px">${S[0]}</div>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(let f=j;f<N;f+=k){await p.evaluate(t=>{// a luz atravessa os batentes, de fora para dentro
 document.querySelectorAll('.dr').forEach(e=>{const i=+e.dataset.i,ph=((t*2+i/8)%1);const g=Math.max(0,1-Math.abs(ph-.5)/.14);if(!e.dataset.o)e.dataset.o=e.getAttribute('stroke-opacity');e.setAttribute('stroke-opacity',Math.min(1,+e.dataset.o+g*.6))});
 const s=Math.min(1,Math.max(0,(t-.35)/.28));document.getElementById('sh').style.backgroundPosition=(150-s*200)+'% 0';
 document.getElementById('esc').style.transform='scale('+(1+.03*Math.sin(t*4*Math.PI))+')'},f/N);
 await p.screenshot({path:`${dir}/${String(f).padStart(3,'0')}.jpg`,type:'jpeg',quality:94})}};
await Promise.all([0,1,2].map(job));await b.close();
cp.execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${dir}/%03d.jpg -c:v libx264 -crf ${D>1?18:15} -preset medium -pix_fmt yuv420p -movflags +faststart oa/capa-${W}.mp4`)})()
