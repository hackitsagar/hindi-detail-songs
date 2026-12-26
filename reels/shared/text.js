// node text.js cues.json FONTDIR OUTDIR : shapes each supplied line with Chromium/HarfBuzz to transparent PNGs (one per row)
const {chromium}=require('playwright'),fs=require('fs');const [,,cues,font,out]=process.argv;
(async()=>{const c=JSON.parse(fs.readFileSync(cues));fs.mkdirSync(out,{recursive:true});const b64=f=>fs.readFileSync(`${font}/${f}`).toString('base64');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:220},deviceScaleFactor:+(process.env.SCALE||1)});
await p.setContent(`<style>${['devanagari','latin','latin-ext'].map((s,i)=>`@font-face{font-family:T;src:url(data:font/woff2;base64,${b64(`tiro-devanagari-hindi-${s}-400-normal.woff2`)});${s=='devanagari'?'':'unicode-range:U+0-24F;'}}`).join('')}
body{margin:0;background:transparent}#t{height:220px;width:1080px;display:flex;align-items:center;justify-content:center;font:400 92px/1 T;color:#FFF6E4;white-space:nowrap}</style><div id=t><span></span></div>`);
await p.evaluate(()=>document.fonts.load('92px T','दिल'));const w=[];
for(const l of c.lines){const rows=l.text.split('/').map(s=>s.trim());for(let i=0;i<rows.length;i++){const m=await p.evaluate(([s])=>{const e=document.querySelector('#t span');e.style.fontSize='92px';e.textContent=s;let k=e.getBoundingClientRect().width;if(k>790)e.style.fontSize=92*790/k+'px';return e.getBoundingClientRect().width},[rows[i]]);w.push([l.id,i,m|0]);await p.screenshot({path:`${out}/${l.id}_${i}.png`,omitBackground:true})}}
console.log(JSON.stringify(w),await p.evaluate(()=>document.fonts.check('92px T','दिल')));await b.close()})()
