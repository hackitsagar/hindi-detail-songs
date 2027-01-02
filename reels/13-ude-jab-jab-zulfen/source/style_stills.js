const fs=require('fs');const {chromium}=require('playwright');eval(fs.readFileSync('chars.js','utf8').replace(/^const /gm,'var '));
const font=f=>fs.readFileSync('node_modules/@fontsource/kalam/files/'+f).toString('base64');
// S1 lane boys
const boy=(x,y,s,f,hat,e,m,r=0)=>G(x,y,s,P('M0 -130 C100 -132 150 -70 146 20 C146 120 140 260 150 720 L-150 720 C-140 260 -146 120 -146 20 C-150 -70 -100 -132 0 -130Z',{f})+P('M-128 -60 C-170 -150 -120 -190 -96 -180 C-70 -168 -56 -136 -50 -124 M128 -60 C170 -150 120 -190 96 -180 C70 -168 56 -136 50 -124',{f})+hat+eye(-50,6,e,1)+eye(50,6,e,-1)+C(0,38,15,K,{ry:11})+mouth(56,m)+blush(-94,54)+blush(94,54),r);
const shades=P('M-104 -26 L104 -26 L98 26 C80 50 30 46 20 10 L-20 10 C-30 46 -80 50 -98 26Z',{f:K,w:12})+P('M-78 -6 l20 22 M42 -6 l20 22',{s:'#fff',w:9});
const cap=P('M-118 -76 C-110 -180 110 -180 118 -76 L190 -66 C170 -44 60 -60 -118 -76Z',{f:'#e0203c'});
const quiff=P('M-70 -124 C-90 -210 20 -230 90 -190 C60 -180 70 -140 40 -122Z',{f:K});
const S={};
S.a=bg('#fff','#fff1b8',540,760)
 +T('अभी छेड़ेंगे',540,330,150,'#7a1230','#ffd0dc',-3)+T('गली के सब लड़के',540,545,118,'#7a1230','#ffd0dc',2)
 +G(540,930,1.35,sheBody()+sheHead({e:'squeeze',m:'wob'})+arm('M-84 190 C-150 190 -150 110 -112 84')+arm('M84 190 C150 190 150 110 112 84'))
 +boy(150,1390,1.15,'#cfd6dd',quiff,'dot','whistle',8)+boy(930,1380,1.15,'#f6c48a',cap,'happy','open',-8)+boy(385,1600,1.2,'#fff',shades,'','w',3)+boy(740,1640,1.25,'#a9cff0',quiff,'heart','open',-3)
 +G(110,1040,.34,heart(),-12)+G(965,1010,.38,heart(),12)+G(205,860,.24,heart(),8);
// S2 snake walk
const sn='M350 850 C350 1000 860 920 860 1090 C860 1270 230 1180 230 1390 C230 1600 700 1560 860 1640 C930 1676 960 1740 1010 1730';
let bands='';
S.b=bg('#fff','#d9f5df',540,1100)
 +T('तेरी चाल है',540,270,140,'#0d4f45','#bdf0d6',2)+T('नागन जैसी',540,460,160,'#0d4f45','#bdf0d6',-3)
 +P(sn,{w:196})+P(sn,{w:166,s:'#38b6a0'})+P(sn,{w:40,s:'#ffd23e',x:'stroke-dasharray="1 92"'})
 +G(350,850,1.15,sheHead({e:'shut',m:'w'}))+G(872,1400,.86,heBody()+arm('M-76 180 C-130 190 -150 150 -156 110')+arm('M76 180 C130 190 150 150 156 110')+heHead({e:'heart',m:'open'}),10)
 +P('M1010 1230 q28 30 0 60 M700 1230 q-28 30 0 60',{w:12})+G(960,700,.32,heart(),14)+G(90,1060,.3,heart(),-12)+G(120,1730,.34,heart(),8);
// S3 heart
S.c=bg('#fff','#ffe0e7',540,1080)
 +T('ये दिल तुझे',540,300,150,'#a3122f','#ffc4d0',-2)+T('दे जाएँगे',540,500,165,'#a3122f','#ffc4d0',2)
 +moon(930,690,.62,'happy','w')
 +G(548,960,2.25,heart('#ff5c7a',9))+P('M400 850 q40 -62 100 -34',{s:'#fff',w:22})
 +G(255,1420,.98,sheBody()+sheHead({e:'happy',m:'open'}))+G(840,1430,.98,heBody()+heHead({e:'big',m:'o'}))
 +arm('M322 1580 C430 1560 470 1380 468 1130')+arm('M190 1580 C40 1540 10 1300 60 1230')+arm('M778 1590 C660 1560 628 1380 628 1130')+arm('M905 1590 C1030 1560 1050 1380 1020 1300')
 +P('M330 690 l-36 -40 M230 900 l-50 -6 M845 980 l50 6',{w:13,s:'#ff5c7a'});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in S){await p.setContent(`<style>@font-face{font-family:Kalam;font-weight:700;src:url(data:font/woff2;base64,${font('kalam-devanagari-700-normal.woff2')})}body{margin:0}</style><svg width="1080" height="1920" viewBox="0 0 1080 1920"><filter id="r" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="15" xChannelSelector="R" yChannelSelector="G"/></filter><filter id="r2" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="9"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter><g filter="url(#r)">${S[k].replace(/<g [^>]*font-family.*?<\/text><\/g>/g,'')}</g><g filter="url(#r2)">${(S[k].match(/<g [^>]*font-family.*?<\/text><\/g>/g)||[]).join('')}</g></svg>`);await p.evaluate(()=>document.fonts.load('700 50px Kalam','अ'));const t=Date.now();await p.screenshot({path:`st_${k}.png`});console.log(k,Date.now()-t)}await b.close()})();
