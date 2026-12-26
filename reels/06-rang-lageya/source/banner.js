// node banner.js FONTDIR OUT.png : line 3 of the lyric, shaped by HarfBuzz, printed on the cloth banner
const {chromium}=require('playwright'),fs=require('fs');const [,,font,out]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1720,height:400}});const f=fs.readFileSync(`${font}/tiro-devanagari-hindi-devanagari-400-normal.woff2`).toString('base64');
await p.setContent(`<style>@font-face{font-family:T;src:url(data:font/woff2;base64,${f})}body{margin:0;background:transparent}#t{width:1720px;height:400px;box-sizing:border-box;border:12px solid #000;outline:4px solid #000;outline-offset:-26px;display:flex;align-items:center;justify-content:center;font:400 178px/1 T;-webkit-text-stroke:3px #000;white-space:nowrap}</style><div id=t>जो पहले कुछ कम था</div>`);
await p.evaluate(()=>document.fonts.load('92px T','दिल'));await p.waitForTimeout(200);await p.screenshot({path:out,omitBackground:true});await b.close()})()
