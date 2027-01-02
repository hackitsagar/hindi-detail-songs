// Reel 14: every picture is drawn by code. draw(t, text) -> svg for second t of the song piece. Words: 'second word'; ' / ' starts a new row.
const fs=require('fs');const {chromium}=require('playwright');eval(fs.readFileSync(__dirname+'/chars.js','utf8').replace(/^const /gm,'var '));
const B=.706,DUR=36.76;                       // measured beat (85 a minute, perfectly steady), length
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=(a,b,t)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)},mix=(a,b,u)=>a+(b-a)*u;
const pop=(t0,t,d=.32)=>{const u=cl((t-t0)/d);if(u<=0)return 0;const v=u-1;return 1+2.7*v*v*v+1.7*v*v};
const bob=(t,a=1)=>Math.abs(sin(PI*t/B))*a,sway=(t,a=1)=>sin(PI*t/B)*a,clap=t=>Math.pow(Math.abs(cos(PI*t/B)),3);   // clap peaks on the beat
const TH=[['#7a1230','#ffe6a8'],['#0d4f45','#ffe6a8'],['#3a1a7a','#ffdcec']];
const LY=[[0.3,3.36,0,'0.60 Nagar 1.36 Nandji / 2.38 Na 2.72 Lal'],[3.36,6.85,0,'3.44 Nagar 4.18 Nandji / 5.20 Na 5.54 Lal'],[6.85,11.85,0,'6.96 Raas 8.04 Ramanta / 9.10 Mari 9.80 Nathni 10.86 Khovani'],[11.85,14.62,2,'11.94 Nagar 12.64 Nandji / 13.66 Na 14.02 Lal'],[14.62,18.2,2,'14.74 Nagar 15.44 Nandji / 16.46 Na 16.82 Lal'],
[18.2,23.02,0,'18.26 Raas 19.32 Ramanta / 20.38 Mari 21.06 Nathni 22.12 Khovani'],[23.02,24.15,0,'23.06 Ae 23.36 Kana'],[24.15,29.95,1,'24.22 Jadi 24.84 Hoy 25.20 To / 25.52 Aal 26.14 Kana'],[29.95,35.3,0,'29.98 Raas 30.68 Ramanta / 31.68 Mari 32.74 Nathni 33.44 Khovani']]
 .flatMap(l=>l[0]==24.15?[[24.15,26.68,1,l[3]],[26.68,29.95,1,'26.74 Jadi 27.24 Hoy / 27.58 To 27.94 Aal']]:[l])
 .map(([a,b,c,s])=>({a,b,c,rows:s.split(' / ').map(r=>{const q=r.trim().split(/\s+/),o=[];for(let i=0;i<q.length;i+=2)o.push([+q[i],q[i+1]]);return o})}));
let MW={};
function lyric(t){let hl='',tx='';for(const L of LY){if(t<L.a||t>=L.b)continue;const [f,h]=TH[L.c];L.rows.forEach((r,ri)=>{const g=46,w0=r.reduce((s,w)=>s+MW[w[1]],0),sz=Math.min(190,(900-g*(r.length-1))/w0*100),W=w0*sz/100+g*(r.length-1);let x=540-W/2;r.forEach((w,i)=>{const ww=MW[w[1]]*sz/100,k=pop(w[0]-.05,t,.26);if(k>0){const y=(L.rows.length>1?320:400)+ri*190,rot=(i%2?2:-2.5)+sin(t*2+i)*1.2,tr=`<g transform="translate(${x+ww/2} ${y}) rotate(${rot}) scale(${k})" font-family="Kalam" font-weight="700" font-size="${sz}" text-anchor="middle">`;hl+=tr+`<text stroke="${h}" stroke-width="46" stroke-linejoin="round" fill="${h}">${w[1]}</text></g>`;tx+=tr+`<text fill="${f}">${w[1]}</text></g>`}x+=ww+g})})}return hl+tx}
// shared staging
const notes=(x0,y0,x1,y1,t,n=5)=>{let s='';for(let i=0;i<n;i++){const u=(t*.45+i/n)%1;s+=note(mix(x0,x1,u)+sin(u*9+i)*34,mix(y0,y1,u)-sin(u*PI)*90,.5+.5*sin(u*PI),['#ffe27a','#ff9ac0','#9fe8ff'][i%3])}return s};
const raas=(t,o={})=>{let s=C(540,1310,500,'#ffb02e33',{ry:330})+C(540,1310,500,'none',{s:GOLD,w:12,ry:330});const L=[],n=8,cy=1150;
 for(let i=0;i<n;i++){const a=i/n*2*PI+(o.a||0);L.push([sin(a),540+cos(a)*410,cy+sin(a)*290,i])}L.push([.02,540,1130,-1]);L.sort((p,q)=>p[0]-q[0]);
 for(const [d,x,y,i] of L){const k=.62+.14*d;if(i<0){s+=o.nok?'':kanha(x,y-bob(t,16),.8,{e:'happy',flute:1,t:sway(t,6),p:t/B*PI,ring:o.ring});continue}
  const her=i==0,c=clap(t),q=o.maha&&i%2;if(q){s+=kanha(x,y-50-bob(t,34),k*1.02,{e:'happy',m:'open',t:sway(t,8),p:t/B*PI,l:[mix(-165,-84,c),mix(10,206,c)],r:[mix(165,84,c),mix(10,206,c)]});}
  else s+=gopi(x,y-60-bob(t,34),k,{c:SETS[her?0:1+(i%5)],nath:her&&o.lost?0:1,e:'happy',m:'open',t:sway(t,i%2?9:-9),w:22+10*sin(t*9+i),p:t/B*PI,l:[mix(-165,-84,c),mix(10,206,c)],r:[mix(165,84,c),mix(10,206,c)],sk:her?SK:['#d99565','#e8a878','#f2b98a'][i%3]});
  const px=mix(165,84,c)*k,py=y-60-bob(t,34)+mix(10,206,c)*k,ro=mix(20,-62,c);s+=stick(x-px,py,-ro,k)+stick(x+px,py,ro,k,'#2f9e6b')}
 return s};
const trail=(f,t,n=9)=>{let s='';for(let i=1;i<n;i++){const [x,y]=f(t-i*.045);s+=spark(x+sin(i*9)*14,y+cos(i*7)*14,.34*(1-i/n),'#fff6c8',i*30)}return s};
const hillN=P('M-60 1560 C240 1480 800 1500 1140 1570 L1140 2000 L-60 2000Z',{f:'#2f8f6a'});
const wave=(y,t,c)=>{let s='';for(let i=0;i<4;i++)s+=P(`M${((i*330+t*50)%1400)-200} ${y+(i%2)*70} q50 -20 100 0 t100 0`,{s:c,w:10});return s};
const ground=(f,y=1640)=>P(`M-60 ${y} C300 ${y-50} 800 ${y-40} 1140 ${y+10} L1140 2000 L-60 2000Z`,{f});
const s1=t=>night('#1d1f63','#5a3a9a')+stars(t)+bandhani(540,1040,'#8f8ae8',t,470)+moonRing(540,1040,400+bob(t,8))+G(1010,1700,1,G(-1010,-1700,1,tree(1010,830,1.15)),sway(t/2,1.4))+hillN+P('M-60 1730 C300 1680 760 1690 1140 1740 L1140 2000 L-60 2000Z',{f:'#3f8fd8'})+wave(1810,t,'#bfe3ff')
 +peacock(170,1440-bob(t,14),.72,t)+cow(880,1420+bob(t,8),.95,{r:sway(t,2)})+G(0,sway(t/2,8),1,lotus(300,1850,.8)+lotus(850,1880,.9))+lotus(540,1700,1.5)+kanha(540,1090-bob(t,10),1.42,{e:'shut',flute:1,t:sway(t,6),f:sway(t/2,6)})+notes(760,1060,980,560,t)+petals(t+3,12);
const SC=[[0,s1],
[3.36,t=>{const u=bob(t,1),y=1330-u*170;return night('#f08a2c','#ffc45a')+bandhani(540,1080,'#fff0c8',t,120,13)+ground('#c8643a',1680)   // Nand's beloved boy
 +nand(350,1100,1.42,{m:'open',t:6+sway(t,4),l:[(600-350)/1.42,(y+215-1100)/1.42],r:[(640-350)/1.42,(y+170-1100)/1.42]})+kanha(765,y,1.0,{e:'happy',m:'open',t:sway(t,8),l:[-150,30],r:[150,30],rot:sway(t,6),f:sway(t,8),p:t/B*PI*2})+arm(`M612 ${y+226} Q650 ${y+262} 700 ${y+232}`,'#dca477')+[0,1,2,3,4,5].map(i=>spark([120,960,90,990,200,880][i],[800,760,1240,1260,1540,1560][i],.55*Math.abs(sin(t*4+i)))).join('')}],
[5.14,t=>{let s=night('#1d1f63','#6a3f9f')+stars(t)+bandhani(1080,700,'#8f8ae8',t,300)+moonRing(930,760,190)+ground('#2f8f6a',1560);const u=(t-5.1)*190;   // everyone runs to the flute
 [[0,1,790,1120,.72],[1,2,560,1180,.84],[3,4,330,1300,.9]].forEach(([i,c,x,y,k])=>s+=gopi(x-250+u,y-bob(t+i*.2,46),k,{c:SETS[c],e:'happy',m:'open',rot:9,p:t*13+i,w:16,l:[-170,120],r:[178,80],sk:['#d99565','#e8a878','#f2b98a'][i%3]}));
 return s+gopi(150+u,1440-bob(t,50),1.14,{e:'dot',m:'open',rot:9,p:t*13,w:18,l:[-170,120],r:[180,70]})+notes(1120,720,120,900,t,7)}],
[6.85,t=>{const f=u=>{const q=cl((u-9.8)/.95);return [mix(560,800,q),1330-sin(q*PI)*260+q*q*180]};let s=night('#7a1338','#c2334a')+bandhani(540,1180,'#ffc07a',t,120,13)+raas(t,{a:PI/2-(9.8-t)*.55,lost:t>9.8});
 if(t>9.8){const [x,y]=f(t),q=cl((t-9.8)/.95);s+=trail(f,t)+nath(x,y,mix(.3,2.3,q*q),q*420,q)}return s+petals(t,12)}],
[10.78,t=>{let s=night('#5a0f2c','#8f2240')+bandhani(540,1150,'#e0889a',t*.2,300,11);[[130,1],[950,4]].forEach(([x,c],i)=>s+=gopi(x,1190,.95,{c:SETS[c],e:'wide',m:'o',t:i?-7:7,sk:['#d99565','#e8a878'][i]}));const k=pop(10.8,t,.3);   // gone!
 return s+gopi(540+(t<11.1?sin(t*60)*7:0),1160,1.75*(.9+.1*k),{e:'wide',m:'o',b:-8,nath:0,t:-3,l:[-40,92],r:[150,60]})+[-50,-20,20,50].map((a,i)=>P(`M${540+sin(a/57)*330} ${1130-cos(a/57)*330} L${540+sin(a/57)*(330+70*k)} ${1130-cos(a/57)*(330+70*k)}`,{s:'#ffe6a8',w:18})).join('')}],
[11.85,t=>{const o=sm(13.0,13.35,t),bx=540+sin(t*7)*60*o,by=mix(1330,960,o);let s=night('#0f4a72','#2a86b0')+bandhani(540,900,'#8fd4ee',t,120,8)+P('M-60 1290 C300 1240 760 1250 1140 1300 L1140 2000 L-60 2000Z',{f:'#3f9fd8'})+wave(1400,t,'#c9ecff');   // in a lotus?
 s+=gopi(mix(300,330,o),1130-bob(t,10)-o*14,1.25,{e:o>.5?'wide':'right',m:o>.5?'o':'side',b:-4,nath:0,t:mix(12,-4,o),l:[-120,240],r:[150,mix(190,110,o)]})+P('M-60 1560 C300 1530 760 1540 1140 1570 L1140 2000 L-60 2000Z',{f:'#3f9fd8',s:'none'})+C(mix(300,330,o),1556,210+bob(t,14),'none',{ry:24,s:'#c9ecff',w:10})
 +G(700,1590,2.1,[-62,62,-34,34].map(a=>G(0,0,1,P('M0 0 C-44 -40 -34 -104 0 -132 C34 -104 44 -40 0 0Z',{f:Math.abs(a)>50?'#f26fa0':'#ff8fb8',w:9}),a*mix(.35,1.15,o))).join(''));if(o>0)s+=bee(mix(700,760,o)+sin(t*7)*40*o,mix(1400,1010,o)+cos(t*9)*22,1.25*o,sin(t*9)*14);
 return s+G(700,1590,2.1,G(0,0,1,P('M0 0 C-44 -40 -34 -104 0 -132 C34 -104 44 -40 0 0Z',{f:'#ffc2d8',w:9}),o*12))+lotus(180,1740,1.1)+lotus(930,1800,1)+wave(1790,t+2,'#c9ecff')}],
[14.62,t=>{const o=sm(15.5,15.75,t);let s=night('#b8502a','#f0a050')+bandhani(540,1000,'#ffe0a8',t,120,12)+ground('#8f4a2e',1600);   // in the butter pot?
 s+=gopi(540,mix(1130,1060,o)-bob(t,8),1.35,{e:o>.5?'wide':'shut',m:o>.5?'o':'pout',nath:0,t:o>.5?sway(t,4):0,b:-4,l:[-130,mix(250,290,o)],r:[130,mix(250,290,o)]})+matki(540,1560,1.5);if(o<.5)s+=P('M400 1410 C460 1380 620 1380 680 1410',{s:'#fff8e6',w:10});
 if(o>.5)s+=G(540+sway(t,4),0,1,C(0,1118,34,'#fff8e6',{s:K,w:9,ry:28})+C(-98,1134,20,'#fff8e6',{s:K,w:8})+C(104,1050,18,'#fff8e6',{s:K,w:8}));
 return s+G(980,1290,1,feather(0,0,1.2,-14+sway(t,7)))+matki(1000,1420,.9)}],
[16.4,t=>{const r=sin(t*16)*16*(1-sm(17.4,18,t));let s=night('#2c6a3c','#7fb84a')+bandhani(540,1000,'#d8f09a',t,120,12)+ground('#4a8f3a',1640);   // in the cow's bell?
 s+=G(880,880,1,feather(20,30,1.15,20+sway(t,7)))+tree(1060,760,.95)+cow(700,1120+bob(t,10),1.55,{e:t>17.2?'left':'shut',r:sway(t,2)})+gopi(270,1250-bob(t,8),1.18,{e:'right',m:t>17.2?'pout':'side',nath:0,t:9,b:-5,l:[-120,240],r:[250,130]});
 s+=G(700,1372,1,G(0,0,1,C(0,34,60,GOLD,{ry:56,s:K,w:13})+P('M0 62 l0 40',{w:20})+C(0,106,13)),r)+[-1,1].map(d=>P(`M${700+d*90} ${1380} q${d*24} 30 0 60 M${700+d*124} ${1364} q${d*34} 46 0 92`,{s:'#fff6c8',w:10*Math.abs(Math.cos(t*8))+3})).join('');return s}],
[18.2,t=>{ // what really happened
 const a=20.95,b=22.2,hx=330,kx=780,f=u=>{const q=sm(a,b,u);return [mix(318,862,q),mix(1150,832,q)-sin(q*PI)*210]},L=t>=b,w=t>22.3;let s=night('#3a1a7a','#9a4fb0')+stars(t,30,1000)+bandhani(540,1150,'#d8a8f0',t,120,13)+moonRing(780,1050,330)+ground('#4f3a9a',1640)
 +lotus(hx,1660,1.2)+lotus(kx,1660,1.2);let rb='';for(let k=0;k<=40;k++){const u=k/40;rb+=(k?'L':'M')+(mix(930,120,u)).toFixed(0)+' '+(1230+sin(u*7-t*3)*(70+130*u)).toFixed(0)}s+=P(rb,{s:'#ffe27a88',w:20});
 s+=kanha(kx,1130-bob(t,12),1.18,{e:w?'left':'shut',m:'s',flute:1,t:sway(t,5),f:L?sin((t-b)*16)*14*Math.exp(-(t-b)*3):sway(t/2,5),ring:L?1:0,rs:L?sin((t-b)*13)*22*Math.exp(-(t-b)*2):0,sh:L?pop(b,t):0})
 +gopi(hx,1160-bob(t,46),1.18,{e:'shut',m:'s',nath:t>a?0:1,t:sway(t,13),rot:sway(t,7),w:26+14*sin(t*7),p:t/B*PI,l:[-150,mix(-40,60,bob(t))],r:[150,mix(60,-40,bob(t))]})+(t<a?notes(900,1010,200,800,t,6):'');
 if(t>a&&!L){const [x,y]=f(t);s+=trail(f,t)+nath(x,y,.8,(t-a)*500,.8)}return s+petals(t,10)}],
[23.02,t=>{const k=pop(23.05,t,.3);return night('#c2334a','#f0782c')+[...Array(14)].map((_,i)=>P(`M540 1130 L${540+cos(i*.4488+t*.3)*1500} ${1130+sin(i*.4488+t*.3)*1500}`,{s:'#ffc45a55',w:70})).join('')+gopi(480,1170,1.75*(.85+.15*k),{e:t>23.3?'right':'dot',m:t>23.3?'open':'side',b:8,nath:0,t:5,l:[-74,232],r:[mix(150,262,k),mix(200,40,k)]})+(k>0?G(900,920,k,P('M0 -90 L0 20',{w:60})+P('M0 -90 L0 20',{w:34,s:'#ffe6a8'})+C(0,92,31,K)+C(0,92,18,'#ffe6a8'),12):'')}],
[24.15,t=>{const no=t>25.5&&t<26.6?sin(t*15)*9:0;return night('#0f5f63','#1f8f7c')+bandhani(540,1150,'#8fe0cc',t,120,13)+ground('#f2c27a',1660)+cow(520,1000+bob(t,10),.9,{head:1,e:t>25?'right':'left'})
 +gopi(290,1130-bob(t,10),1.3,{e:'right',m:clap(t)>.4?'open':'side',b:5,nath:0,t:6+sway(t,4),l:[-70,232],r:[190,mix(150,110,clap(t))]})+kanha(770,1150,1.3,{e:t>25.5?'up':'left',m:no?'o':'s',b:1,t:-5+no,f:sway(t,5)+no,ring:1,rs:sway(t,16),sh:Math.abs(sin(t*4)),l:no?[-165,60]:[-60,262],r:no?[165,60]:[60,262]})+(no?'':flute(770,1492,-4,1.05))}],
[26.68,t=>{let s=night('#7a1338','#c2334a')+bandhani(540,1150,'#ffc07a',t,120,13)+ground('#f2c27a',1700);   // everyone can see it
 s+=G(540,0,1,kanha(0,1170-bob(t,8),1.02,{e:'up',m:'side',t:sway(t,3),f:sway(t,5),ring:1.25,rs:sway(t,18),sh:1.1,l:[-60,262],r:[60,262]}))+flute(540,1440,-4,.85);
 [[150,1060,.72,1,1],[930,1060,.72,2,-1],[130,1440,.95,4,1],[950,1440,.95,3,-1]].forEach(([x,y,k,c,d],i)=>s+=gopi(x,y-bob(t+i*.1,16),k,{c:SETS[c],e:d>0?'right':'left',m:'open',t:d*5,l:d>0?[-110,250]:[-190,-10],r:d>0?[190,-10]:[110,250],sk:['#d99565','#e8a878','#f2b98a'][i%3]}));
 return s+peacock(540,1720-bob(t,16),.62,t)+(t>27?[0,1,2,3].map(i=>spark(540+cos(i*1.57+t*2)*190+50,800+sin(i*1.57+t*2)*90,.35)).join(''):'')}],
[28.25,t=>{const d=sm(28.5,28.9,t);return night('#1d3f8f','#3f8fd8')+bandhani(540,1150,'#bfe0ff',t,120,13)+kanha(520,1330,1.85,{e:d>.5?'up':'left',m:d>.6?'open':'s',b:1,t:-4+sway(t,2),f:mix(0,16,d)+sin(t*8)*6,ring:1.3,rs:sin(t*7)*24,sh:1,l:[-90,250],r:d>.6?[104,-60]:[90,250]})}],
[29.95,t=>{const g=sm(30.5,31.2,t);return night('#7a2f8f','#e0709a')+bandhani(540,1150,'#ffd0e4',t,120,13)+ground('#f2c27a',1660)+petals(t,14)   // he gives it back
 +gopi(300,1140-bob(t,8),1.3,{e:g>.5?'dot':'right',m:g>.5?'open':'side',nath:0,t:6,l:[-120,240],r:[170,150]})+kanha(780,1150-bob(t,8),1.3,{e:'left',m:'s',t:-6,f:sway(t,4),l:[mix(-120,-178,g),mix(240,130,g)],r:[90,240]})+(g>.02?nath(548,mix(900,1180,g),.95,sway(t,8),1):'')+(g>.9?[0,1,2,3,4].map(i=>spark(548+cos(i*1.26+t*2)*150,1190+sin(i*1.26+t*2)*130,.4*Math.abs(sin(t*3+i)))).join(''):'')}],
[32.0,t=>{const g=sm(32.3,32.95,t),y=mix(1400,1625,g);return night('#1d1f63','#5a3a9a')+stars(t)+C(640,1160,540+bob(t,20),'#5f46b8')+C(640,1160,400,'#7d60d6')+bandhani(640,1160,'#ffd978',t,450,10)+ground('#2f8f6a',1700)   // she lays it at his feet
 +lotus(690,1740,1.9)+kanha(690,1110,1.4,{e:'shut',flute:1,t:-4+sway(t,2),f:sway(t/2,5)})+gopi(240,mix(1230,1300,g),1.12,{e:'shut',m:'s',nath:0,t:mix(0,13,g),rot:mix(0,9,g),l:[-20,176],r:g<1?[120,mix(150,210,g)]:[24,172]})+nath(mix(380,500,g),y+40,.95,sway(t,5),1)+petals(t,16)}],
[33.9,t=>{const g=Math.pow(cl((t-35.1)/1.55),2.2),x=mix(540,540,g),r=mix(0,2400,g),bg=night('#7a1338','#d0503a')+bandhani(540,1180,'#ffd978',t*2,120,13)+raas(t,{a:t*.75,lost:1,maha:1})+petals(t,16);   // Kanha beside every gopi; the ring opens into the first picture
 if(t<34.7)return bg;const k=pop(34.7,t,.35),R=mix(95*k,1500,g);return bg+`<clipPath id="rg"><circle cx="540" cy="1040" r="${R}"/></clipPath><g clip-path="url(#rg)">${s1(t-DUR)}</g>`+nath(540,1040,R/70,(1-g)*sway(t,8),1-g)}]];
function draw(t,text){let i=0;while(i<SC.length-1&&t>=SC[i+1][0]-1e-6)i++;const T=t-SC[i][0],z=i&&T<.2?1+.14*Math.pow(1-T/.2,2):1,sd=Math.floor(t*7.5)%4+2;
 const F=(id,sc,seed)=>`<filter id="${id}" x="-40" y="-40" width="1160" height="2000" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="${seed}"/><feDisplacementMap in="SourceGraphic" scale="${sc}" xChannelSelector="R" yChannelSelector="G"/></filter>`;
 return `<svg width="1080" height="1920" viewBox="0 0 1080 1920">${F('r',9,sd)}${F('q',5,sd+5)}<g filter="url(#r)"><g transform="translate(540 1000) scale(${z}) translate(-540 -1000)">${SC[i][1](t)}</g></g>${text?`<g filter="url(#q)">${lyric(t)}</g>`:''}</svg>`}
(async()=>{const [out,mode,a,b]=process.argv.slice(2);const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});const ft=fs.readFileSync(process.env.FONTS+'/kalam-latin-700-normal.woff2').toString('base64');
 await p.setContent(`<style>@font-face{font-family:Kalam;font-weight:700;src:url(data:font/woff2;base64,${ft})}body{margin:0;background:#1d1f63;overflow:hidden}</style><div id="d"></div>`);await p.evaluate(()=>document.fonts.load('700 50px Kalam','a'));
 MW=await p.evaluate(ws=>{const c=document.createElement('canvas').getContext('2d');c.font='700 100px Kalam';return Object.fromEntries(ws.map(w=>[w,c.measureText(w).width]))},LY.flatMap(l=>l.rows.flat().map(w=>w[1])));
 const shot=async t=>{await p.evaluate(h=>{document.getElementById('d').innerHTML=h},draw(t,mode!=='clean'));return p.screenshot({type:'jpeg',quality:96})};
 if(mode==='stills'){for(const t of a.split(','))fs.writeFileSync(`${out}_${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t))}
 else for(let i=+a;i<+b;i++)fs.writeFileSync(`${out}/${String(i).padStart(4,'0')}.jpg`,await shot(i/15));
 await br.close()})();
