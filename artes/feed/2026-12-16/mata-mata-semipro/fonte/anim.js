const {S}=require('./feed');const {css}=require('./lib');const {chromium}=require('playwright');const cp=require('child_process');
(async()=>{const D=+process.argv[2],N=180,k=3;const b=await chromium.launch();const W=1080*D,H=1350*D;const fs=require('fs');const dir='fr'+D;fs.mkdirSync(dir,{recursive:true});
const job=async j=>{const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:D});await p.setContent(`<style>${css}</style><div class="f" style="width:1080px;height:1350px">${S[0]}</div>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(let f=j;f<N;f+=k){await p.evaluate(t=>{// loop perfeito: pulso sobe 2x, brilho 1x, cards flutuam em seno
 const q=(t*2)%1;document.querySelectorAll('.pu').forEach(e=>e.setAttribute('stroke-dashoffset',14-q*128));
 const s=Math.min(1,Math.max(0,(t-.38)/.26));document.getElementById('sh').style.backgroundPosition=(150-s*200)+'% 0';
 const y=Math.sin(t*2*Math.PI)*7;ca.style.transform=`translateY(${y}px)`;cb.style.transform=`translateY(${-y}px)`},f/N);
 await p.screenshot({path:`${dir}/${String(f).padStart(3,'0')}.jpg`,type:'jpeg',quality:94})}};
await Promise.all([0,1,2].map(job));await b.close();
cp.execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${dir}/%03d.jpg -c:v libx264 -crf ${D>1?18:15} -preset medium -pix_fmt yuv420p -movflags +faststart out/capa-${W}.mp4`)})()
