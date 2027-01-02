// Reel 13, uncut song: every picture is drawn by code. draw(t, text) -> svg for second t. Words: [second, word]; a '/' starts a new row.
const fs=require('fs');const {chromium}=require('playwright');eval(fs.readFileSync(__dirname+'/chars.js','utf8').replace(/^const /gm,'var '));
const BT=JSON.parse(fs.readFileSync(__dirname+'/beats.json'));let NOW=0,CUR=0;const PH=t=>{if(t<=BT[0])return (t-BT[0])/.4425;let i=0;while(i<BT.length-2&&BT[i+1]<t)i++;return i+(t-BT[i])/(BT[i+1]-BT[i])},BEAT=.4425,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=(a,b,t)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)},mix=(a,b,u)=>a+(b-a)*u,sin=Math.sin,cos=Math.cos,PI=Math.PI;
const pop=(t0,t,d=.32)=>{const u=cl((t-t0)/d);if(u<=0)return 0;const v=u-1;return 1+2.7*v*v*v+1.7*v*v};
const bob=(t,a=1)=>Math.abs(sin(PI*(PH(NOW)+(t-CUR)/BEAT)))*a, sway=(t,a=1)=>sin(PI*(PH(NOW)+(t-CUR)/BEAT))*a;   // steps land on the beat of the song
const spark=(x,y,s,f='#ffd23e',r=0)=>G(x,y,s,P('M0 -60 Q8 -8 60 0 Q8 8 0 60 Q-8 8 -60 0 Q-8 -8 0 -60Z',{f,w:10}),r);
const note=(x,y,s,f)=>G(x,y,s,P('M-20 40 L-20 -50 L36 -66 L36 22',{w:14,s:f})+C(-38,42,22,f,{ry:17})+C(18,26,22,f,{ry:17}));
const cloud=(x,y,s,f='#fff')=>G(x,y,s,P('M-190 70 C-280 70 -270 -50 -180 -46 C-170 -140 -40 -160 0 -90 C50 -160 180 -120 170 -36 C260 -40 270 70 190 70Z',{f}));
const house=(x,y,w,h,f,lit='#ffe9a8')=>{let t=P(`M${x} ${y} L${x} ${y-h} L${x+w} ${y-h} L${x+w} ${y}Z`,{f})+P(`M${x-18} ${y-h} L${x+w+18} ${y-h}`,{w:26});for(let j=0;j<Math.floor(h/230);j++)for(let i=0;i<Math.floor(w/130);i++){const a=x+50+i*((w-60)/Math.floor(w/130)),b=y-h+190+j*220;t+=P(`M${a} ${b} L${a} ${b-70} Q${a+34} ${b-120} ${a+68} ${b-70} L${a+68} ${b}Z`,{f:lit,w:12})}return t};
const SHADES=P('M-104 -26 L104 -26 L98 26 C80 50 30 46 20 10 L-20 10 C-30 46 -80 50 -98 26Z',{f:K,w:12})+P('M-78 -6 l20 22 M42 -6 l20 22',{s:'#fff',w:9}),CAP=P('M-118 -76 C-110 -180 110 -180 118 -76 L190 -66 C170 -44 60 -60 -118 -76Z',{f:'#e0203c'}),QUIFF=P('M-70 -124 C-90 -210 20 -230 90 -190 C60 -180 70 -140 40 -122Z',{f:K});
const EARS={cat:f=>P('M-128 -60 C-150 -150 -130 -200 -112 -196 C-88 -180 -64 -150 -50 -124 M128 -60 C150 -150 130 -200 112 -196 C88 -180 64 -150 50 -124',{f}),round:f=>P('M-128 -60 C-170 -150 -120 -190 -96 -180 C-70 -168 -56 -136 -50 -124 M128 -60 C170 -150 120 -190 96 -180 C70 -168 56 -136 50 -124',{f}),bun:f=>P('M-96 -110 C-140 -250 -110 -330 -76 -326 C-40 -310 -30 -220 -36 -126 M96 -110 C140 -250 110 -330 76 -326 C40 -310 30 -220 36 -126',{f})};
const crit=(x,y,s,f,ear,hat,e,m,r=0,o={})=>G(x,y,s,(o.veil?P('M-160 -50 C-190 -220 190 -220 160 -50 C200 120 190 260 180 720 L-180 720 C-190 260 -200 120 -160 -50Z',{f:o.veil}):'')+EARS[ear](f)+P('M0 -130 C100 -132 150 -70 146 20 C146 120 140 260 150 720 L-150 720 C-140 260 -146 120 -146 20 C-150 -70 -100 -132 0 -130Z',{f})+hat+G(o.look||0,0,1,(e?eye(-50,6,e,1)+eye(50,6,e,-1):'')+C(0,38,15,K,{ry:11})+mouth(56,m))+blush(-94,54)+blush(94,54)+(o.veil?C(0,-62,12,'#e0203c'):'')+(o.x||''),r);
const TH=[['#7a1230','#ffd0dc'],['#5a2a8a','#e2d2ff'],['#0d4f45','#bdf0d6'],['#8a3b00','#ffe0a6'],['#12376e','#c9e2ff'],['#a3122f','#ffc4d0']];
const LY=[[0,3.5,4,'0.27 तुझे 0.71 चाँद 1.19 के / 1.43 बहाने 2.51 देखूँ'],[3.5,6.68,1,'3.63 हो 3.83 तुझे 4.29 चाँद / 4.73 के 4.97 बहाने 6.05 देखूँ'],[6.68,10.08,0,'6.73 तू 6.95 छत 7.39 पर / 7.93 आजा 8.31 गोरिये'],[10.08,12.5,3,'10.17 तू 10.39 छत 10.83 पर / 11.35 आजा 11.72 गोरिये'],[12.5,14.2,5,'12.59 जिंद 13.03 मेरिये'],
[14.25,17.5,0,'14.39 अभी 14.75 छेड़ेंगे / 15.43 गली 15.87 के 16.13 सब 16.47 लड़के'],[17.5,20.5,1,'17.67 हो 18.07 अभी 18.29 छेड़ेंगे / 18.99 गली 19.41 के 19.67 सब 20.07 लड़के'],[20.5,23.98,4,'20.63 के 20.99 चाँद 21.41 बैरी / 21.83 छिप 22.27 जाने 22.71 दे'],[23.98,26.48,4,'24.15 के 24.39 चाँद 24.82 बैरी / 25.24 छिप 25.67 जाने 26.11 दे'],[26.48,28.1,5,'26.57 जिंद 26.96 मेरिये'],
[45.5,48.95,2,'45.61 तेरी 46.05 चाल 46.73 है / 46.99 नागिन 47.85 जैसी'],[48.95,52.55,0,'49.01 हो 49.17 तेरी 49.61 चाल 50.30 है / 50.52 नागिन 51.38 जैसी'],[52.55,56.2,3,'52.68 हो 52.95 ओ'],[56.2,59.45,2,'56.25 तेरी 56.69 चाल 57.38 है / 57.62 नागिन 58.48 जैसी'],[59.45,62.62,0,'59.57 हो 59.78 तेरी 60.23 चाल 60.93 है / 61.17 नागिन 62.03 जैसी'],
[62.62,66.08,3,'62.69 रे 62.87 जोगी / 63.31 तुझे 63.77 ले 64.19 जाएँगे'],[66.08,68.45,3,'66.15 रे 66.35 जोगी / 66.79 तुझे 67.24 ले 67.66 जाएँगे'],[68.45,70.05,5,'68.52 जिंद 68.94 मेरिये'],[70.05,73.42,4,'70.24 जाएँ 70.65 कहीं 71.06 भी / 71.34 मगर 71.97 हम 72.41 सजना'],[73.42,76.52,2,'73.53 हो 73.73 जाएँ 74.15 कहीं 74.59 भी / 74.85 मगर 75.47 हम 75.91 सजना'],
[76.52,79.92,5,'76.61 ये 76.81 दिल 77.19 तुझे / 77.65 दे 78.09 जाएँगे'],[79.92,82.3,5,'80.01 ये 80.21 दिल 80.61 तुझे / 81.05 दे 81.51 जाएँगे'],[82.3,83.95,0,'82.39 जिंद 82.81 मेरिये']]
 .map(([a,b,c,s])=>({a,b,c,rows:s.split(' / ').map(r=>{const q=r.trim().split(/\s+/),o=[];for(let i=0;i<q.length;i+=2)o.push([+q[i],q[i+1]]);return o})}));
let MW={};            // word widths at 100 px, measured in the browser
function lyric(t){let hl='',tx='';for(const L of LY){if(t<L.a||t>=L.b)continue;const [f,h]=TH[L.c];L.rows.forEach((r,ri)=>{const g=54,w0=r.reduce((s,w)=>s+MW[w[1]],0),sz=Math.min(178,(880-g*(r.length-1))/w0*100),W=w0*sz/100+g*(r.length-1);let x=540-W/2;r.forEach((w,i)=>{const ww=MW[w[1]]*sz/100,k=pop(w[0]-.06,t,.26);if(k>0){const y=(L.rows.length>1?330:410)+ri*205,rot=(i%2?2:-2.5)+sin(t*2+i)*1.2,tr=`<g transform="translate(${x+ww/2} ${y}) rotate(${rot}) scale(${k})" font-family="Kalam" font-weight="700" font-size="${sz}" text-anchor="middle">`;hl+=tr+`<text stroke="${h}" stroke-width="${62}" stroke-linejoin="round" stroke-linecap="round" fill="${h}">${w[1]}</text></g>`;tx+=tr+`<text fill="${f}">${w[1]}</text></g>`}x+=ww+g})})}return hl+tx}
function hair(t,len,amp=1){let s='';for(let i=0;i<11;i++){const x0=-120+i*24,y0=-96-60*sin(i/10*PI);let d=`M${x0} ${y0}`,n=14,L=len*(.72+.28*sin(i*2.4+1));for(let k=1;k<=n;k++){const u=k/n;d+=` L${(x0+u*L*.92).toFixed(0)} ${(y0-u*L*(.066*i-.12)+sin(u*7-t*9+i*.55)*70*u*amp).toFixed(0)}`}s+=P(d,{w:56-i})}
 for(let i=0;i<11;i+=3){const x0=-90+i*22,y0=-110-50*sin(i/10*PI);let d=`M${x0} ${y0}`;for(let k=1;k<=9;k++){const u=k/14,L=len*.9;d+=` L${(x0+u*L*.92).toFixed(0)} ${(y0-u*L*(.066*i-.12)+sin(u*7-t*9+i*.55)*70*u*amp).toFixed(0)}`}s+=P(d,{w:9,s:'#7c6f86'})}
 return s+P('M-148 -40 C-176 -150 -90 -200 4 -196 C104 -200 176 -146 148 -40 C120 -86 70 -70 40 -96 C10 -60 -40 -96 -60 -66 C-90 -96 -120 -76 -148 -40Z',{f:K})}
const wind=(t,c='#9fc7e8')=>{let s='';for(let i=0;i<7;i++){const x=((t*1500+i*470)%1900)-500,y=640+i*175;s+=P(`M${x} ${y} q120 -40 240 0 t240 0`,{s:c,w:12})}return s};
const thread=(pts,t)=>{let d=`M${pts[0]} ${pts[1]}`;const n=24;for(let k=1;k<=n;k++){const u=k/n;d+=` L${mix(pts[0],pts[2],u).toFixed(0)} ${(mix(pts[1],pts[3],u)+sin(u*9-t*6)*26*sin(u*PI)).toFixed(0)}`}return P(d,{s:'#ff3d5e',w:12})};
const runHeart=(x,y,s,t,i)=>G(x,y-Math.abs(sin(t*11+i))*40,s,P(`M-30 78 l${sin(t*16+i)*26} 46 M30 78 l${-sin(t*16+i)*26} 46`,{w:13})+heart()+eye(-32,-26,'dot')+eye(32,-26,'dot')+mouth(8,'open'));
let NT=0;
const jogi=(x,y,t,m=1,s=1)=>G(x,y,s,`<g transform="scale(${m} 1)">`+crit(0,0,1.25,'#f0904a','cat',PAGDI+P('M-104 40 C-120 190 -40 270 0 300 C40 270 120 190 104 40 C60 84 -60 84 -104 40Z',{f:'#fff'}),'shut','o',0,{x:P('M-90 330 q90 70 180 0',{w:12,s:'#8a3b00'})})+'</g>',sway(t,6));
const been=(x,y,t,m=1,s=1)=>G(x,y,s,`<g transform="scale(${m} 1)">`+P('M-4 78 L-70 150',{w:40})+P('M-4 78 L-70 150',{w:16,s:'#ffd23e'})+C(-112,196,66,'#e8b27a',{s:K,w:15})+P('M-150 250 L-214 352 M-112 264 L-160 378',{w:38})+P('M-150 250 L-214 352 M-112 264 L-160 378',{w:14,s:'#ffd23e'})+C(-66,262,34,'#f0904a',{s:K,w:14})+C(-40,140,34,'#f0904a',{s:K,w:14})+'</g>',sway(t,6));
const OLD=[
[0,t=>{ // his hair takes over the screen
 const k=.25+.75*sm(.15,1.9,t),p=cl((t-.02)/1.1);return bg('#fff','#ffe9bf',400,1150,t*1.2)+wind(t)+G(330+sway(t,8),1180-bob(t,30),1.75,hair(t,120+860*k,1.1)+heBody()+heHead({bare:1,e:t>1.75?'happy':'big',m:t>1.75?'open':'o'})+hand(-1,-128,262)+hand(1,t>1.75?150:128,t>1.75?60:262),-5)+(p<1?G(330+p*1000,930-p*420-sin(p*PI)*160,1.6,G(0,130,1,PAGDI),p*300):'')}],
[3.28,t=>{ // hearts of all the girls
 const j=sm(4.42,4.75,t),g=[['cat','#fff','#ff8fb1',190,1150],['bun','#ffe3ec','#9b7be8',540,1060],['round','#f6c48a','#38b6a0',890,1150]];let s=bg('#fff','#ffdbe4',540,1100,t*1.2);
 g.forEach((c,i)=>{const b=pop(3.24+i*.1,t);s+=crit(c[3],mix(2100,c[4],b)-bob(t,26),1.28,c[1],c[0],'',t<4.45?'big':'heart',t<4.45?'o':'open',sway(t+i*.2,5),{veil:c[2],x:t<4.5?G(0,190,.5*(1+.14*bob(t)),heart()):P('M-30 160 q30 34 60 0',{w:9,s:'#e0203c'})})});
 if(t>4.4)g.forEach((c,i)=>{const u=cl((t-4.45-i*.08)/.5),q=sm(5.1,6.6,t);s+=runHeart(c[3]+q*(1150)-q*i*60,mix(c[4]+240,1690,u)-sin(u*PI)*420,mix(.5,1.15,u),t,i)});
 return s}],
[6.68,t=>{ // her shining face
 const r=pop(6.66,t,.4);let s=bg('#fff','#e9dcff',540,1150,t);const g=(t-8.2)/1.1;for(let i=0;i<14;i++)s+=P(`M${540+cos(i*.449+t*.3)*560} ${1180+sin(i*.449+t*.3)*560} L${540+cos(i*.449+t*.3)*690} ${1180+sin(i*.449+t*.3)*690}`,{s:'#ffd23e',w:20});
 s+=she(540,1180,2.25*r,{e:t>9.1?'happy':t%1.3<.12?'shut':'big',m:t>9.1?'open':'w',t:sway(t,5),l:[-112,96],r:[112,96]});
 if(g>0&&g<1)s+=G(mix(260,820,g),1160,1,P('M-30 -260 L-90 240 M34 -240 L-20 250',{s:'#fff',w:26})+P('M-30 -260 L-90 240 M34 -240 L-20 250',{s:'#bfe6ff',w:10}));
 [[170,820,0],[930,860,.5],[120,1420,.9],[960,1450,.3],[780,700,.7]].forEach(([x,y,f])=>s+=spark(x,y,.5+.75*Math.abs(sin(t*4+f*6)),'#ffe27a',t*40));return s}],
[10.2,t=>{ // he tries not to look, but cannot
 const a=sm(10.25,10.5,t),pk=sm(11.05,11.3,t),op=sm(11.8,12.05,t),fl=sm(12.7,13.0,t),x=1240-(t-10.2)*250;
 let s=bg('#fff','#ffd9e2',330,1330,t*1.3);s+=she(mix(1180,800,sm(10.2,12,t)),930-bob(t,18),.92,{p:t*9,e:'shut',m:'w',t:sway(t,7),rot:sway(t,3)});
 const o={e:op>.5?'heart':'dot',m:op>.5?'open':'wob',t:mix(-8,12,pk),l:[mix(-128,-58,a)-op*90,mix(262,12,a)+op*70],r:[mix(128,56,a)+pk*(1-op)*60+op*90,mix(262,10,a)+pk*46+op*24],rot:fl*-62};
 if(pk>.5&&op<=.5)o.e='big';s+=he(380-fl*40,1370+fl*130-bob(t,10)*(1-fl),1.72,o);
 if(op>.5)for(let i=0;i<7;i++){const u=((t-11.9)*.8+i/7)%1;s+=G(260+i*100+sin(t*3+i)*30,1250-u*620,.5*(1-u*.4),heart(),sin(t*4+i)*15)}return s}],
[13.9,t=>{ // telescope: moon as the excuse
 const u=sm(16.1,16.5,t),an=mix(-100,-34,u)+sin(t*3)*2;let s=bg('#27336e','#33428a',540,800,t*.6);for(let i=0;i<22;i++)s+=spark((i*397)%1080,(i*263)%1100+40,.12+.08*Math.abs(sin(t*3+i)),'#fff');
 s+=moon(mix(460,360,sm(13.9,14.4,t)),830,1.0,u>.4?'big':'happy',u>.4?'o':'w');
 s+=house(690,1960,460,780,'#e88aa4')+(t>14.9?G(0,0,1,she(900,mix(1380,1020,pop(14.9,t,.45)),.72,{e:u>.4?'happy':'dot',m:'w',t:sway(t,6)})):'')+P('M672 1180 L1160 1180 L1160 1330 L672 1330Z',{f:'#ffc1cf'})+P('M760 1190 l0 130 M860 1190 l0 130 M960 1190 l0 130',{w:11});
 s+=he(330,1500,1.3,{e:u>.4?'heart':'happy',m:u>.4?'open':'w',t:mix(-8,8,u),r:[130,70],l:[60,120]});
 s+=G(440,1540,1.15,P('M-40 -36 L190 -46 L190 46 L-40 36Z',{f:'#ffd23e'})+P('M190 -66 L350 -76 L350 76 L190 66Z',{f:'#ff9a2e'})+P('M350 -76 q34 76 0 152',{f:'#bfe6ff'}),an);return s}],
[16.95,t=>{ // come up to the terrace
 const c=sm(17.9,18.5,t),up=pop(18.5,t,.45);let s=bg('#33408a','#40509f',540,900,t*.6);for(let i=0;i<16;i++)s+=spark((i*397)%1080,(i*263)%900+40,.12+.08*Math.abs(sin(t*3+i)),'#fff');
 let w=moon(900,760,.62,'happy','w')+(t>18.45?she(450,mix(1330,905,up)-bob(t,14)*(t>19),1.15,{e:t>19?'happy':'big',m:t>19?'open':'o',t:sway(t,6),l:[-128,262],r:[t>19?180:110,t>19?40+sway(t*2,24):230]}):'')+house(110,2300,700,1110,'#e88aa4')+P('M80 1190 L840 1190 L840 1370 L80 1370Z',{f:'#ffc1cf'});for(let i=0;i<6;i++)w+=P(`M${150+i*124} 1205 l0 150`,{w:12});
 s+=w;s+=he(860,1560-bob(t,t<18.4?40:16),1.02,{e:t>18.7?'heart':'dot',m:t<18.4?'open':'open',t:-10,l:[-130,t<18.6?20:-40],r:[120,t<18.6?60:-40]});
 for(let i=0;i<4;i++){const u=((t-17)*.9+i/4)%1;s+=G(mix(790,600,u)+sin(u*8)*20,mix(1440,1120,u),.3+.25*u,heart(),sin(t*5+i)*12)}return s}],
[20.42,t=>{ // the boys of the lane
 const sh=t>21.1;let s=bg('#fff','#fff1b8',540,900,t*1.4)+she(540,930+(sh?sin(t*34)*5:-bob(t,10)),1.3,sh?{e:'squeeze',m:'wob',l:[-108,84],r:[108,84]}:{e:'big',m:'o',t:sway(t,8)});
 const b=[[140,1390,1.15,'#cfd6dd','round',QUIFF,'happy','whistle',21.08],[940,1380,1.15,'#f6c48a','round',CAP,'happy','open',21.78],[385,1600,1.2,'#fff','cat',SHADES,'','w',22.46],[740,1640,1.25,'#a9cff0','round',QUIFF,'heart','open',22.86]];
 b.forEach((q,i)=>{const k=pop(q[8],t,.34);if(k>0)s+=crit(q[0],mix(2300,q[1],k)-bob(t+i*.1,22),q[2],q[3],q[4],q[5],q[6],q[7],sway(t+i*.22,7));});
 if(t>21.2)for(let i=0;i<5;i++){const u=((t-21.2)*.9+i/5)%1;s+=i%2?note([110,965,220,860,60][i],1150-u*380,.7*(1-u*.3),'#7a1230'):G([110,965,220,860,1000][i],1150-u*380,.36,heart(),sin(t*5+i)*16)}return s}],
[23.42,t=>{ // the moon gives them away; she covers it
 const cv=sm(24.55,25.0,t),dk=sm(25.0,25.25,t);let s=bg('#27336e','#33428a',540,800,t*.5);
 s+=P('M420 860 L120 1960 L960 1960 L660 860Z',{f:'#fff3b0',s:'none'});
 s+=moon(540,800,1.25+(t<24.5?bob(t,.05):0),cv>.3?'big':(t>24.2?'happy':'dot'),cv>.3?'o':'open');
 const up=sm(24.3,24.6,t);s+=he(330,1500,1.15,{e:dk>.5?'dot':'squeeze',m:'wob',t:-6,l:[-110,60],r:[20,96]});s+=she(740,1480-up*40,1.15,{e:t<24.3?'squeeze':'dot',m:t<24.3?'wob':'w',l:[up>0?-90:-108,mix(84,-250,up)],r:[up>0?90:108,mix(84,-250,up)]});
 s+=G(mix(1500,540,cv),860+sin(t*3)*6,1.75,cloud(0,0,1,'#cfdcff')+cloud(-60,-90,.8,'#e4ecff'));
 if(dk>0){s+=`<rect x="-60" y="-60" width="1200" height="2040" fill="#10142f" opacity="${dk}"/>`;if(dk>.6){const bl=(t>25.95&&t<26.05);const E=(x,y)=>bl?P(`M${x-74} ${y} l44 0 M${x+30} ${y} l44 0`,{s:'#fff',w:12}):C(x-52,y,32,'#fff',{ry:38})+C(x+52,y,32,'#fff',{ry:38})+C(x-52+(x<540?10:-10),y+3,16,K)+C(x+52+(x<540?10:-10),y+3,16,K);s+=E(330,1510)+E(740,1470)+(t>26.05?G(535,1420,.95*pop(26.05,t)*(1+.12*bob(t)),heart('#ff4d6d')+blush(0,0)):'')}}return s}],
[26.84,t=>{ // her graceful walk: the whole lane turns to look
 const T=t-26.84,x=mix(230,800,sm(26.84,30.0,t)),sw=sin(T*2*PI/(BEAT*4));let s=NT?bg('#27336e','#33428a',540,1100,t*.9)+moon(190,800,.6,'heart','w'):bg('#fff','#d9f5df',540,1100,t*.9);for(let i=-1;i<5;i++)s+=house(((i*330-T*190)%1500+1500)%1500-300,1290,250,330+((i*7)%3+3)%3*70,(NT?['#8f7bd6','#6f86d8','#c77bb0']:['#ffe3b8','#ffd0dc','#d8e6ff'])[((i%3)+3)%3]);
 s+=(NT?P('M-50 1290 L1130 1290 L1130 2000 L-50 2000Z',{f:'#46559f'}):P('M-50 1290 L1130 1290',{w:15}));let d='';for(let k=0;k<=30;k++){const u=k/30;d+=(k?'L':'M')+(x-20-u*(x+120)).toFixed(0)+' '+(1275+sin(u*9+T*5)*(20+50*u)).toFixed(0)}
 s+=P(d,{s:'#ff8fb1',w:40})+P(d,{s:'#ffd23e',w:8,x:'stroke-dasharray="1 46"'});
 let v='M70 -40';for(let k=1;k<=12;k++){const u=k/12;v=v+` L${(-60-u*420).toFixed(0)} ${(120+sin(u*6-T*6)*70*u-40*u).toFixed(0)}`}
 s+=G(x,900-Math.abs(sin(T*2*PI/(BEAT*2)))*12,1.25,P(v,{w:96})+P(v,{w:68,s:'#ff8fb1'})+G(sw*-26,0,1,sheBody({p:T*2*PI/(BEAT*2)}),sw*9)+G(sw*26,0,1,sheHead({e:'shut',m:'w'}),sw*-9)+hand(-1,-170+sw*30,230)+hand(1,150+sw*30,150));
 s+=spark(x+210,760,.5*Math.abs(sin(t*4)))+spark(x-230,820,.4*Math.abs(cos(t*4)));
 const lk=cl((x-540)/300,-1,1)*34;s+=crit(130,1690-bob(t,10),1.05,'#cfd6dd','round',QUIFF,'big','o',lk*.3,{look:lk});s+=crit(950,1690-bob(t+.1,10),1.05,'#f6c48a','round',CAP,'big','o',lk*.3,{look:lk});s+=he(540,1660-bob(t,14),1.3,{e:'heart',m:'open',t:lk*.5,l:[-106,92],r:[106,92]});return s}],
[29.95,t=>{ // playful warning: a charmer could take you away
 const u=sm(30.5,33.0,t),J=pop(30.0,t,.45),tug=sin(t*13)*10;let s=bg('#fff','#ffe3b0',860,1200,t*1.5);const sx=mix(420,500,u)+tug*.4,bx=mix(150,215,u)+tug;
 s+=thread([0,0,0,0],t).slice(0,0);s+=jogi(mix(1500,890,J),1180+bob(t,20),t);
 for(let i=0;i<5;i++){const q=((t-30.1)*.7+i/5)%1;if(t>30.3)s+=note(mix(740,420,q),mix(1330,800,q)+sin(q*12+i)*60,.9*(.6+q*.5),['#8a3b00','#e0203c','#0d4f45'][i%3])}
 let d=`M${bx+80} 1480 Q${(bx+sx)/2} ${1440+sin(t*9)*30} ${sx-90} 1260`;
 s+=she(sx,1090-bob(t,12),1.0,{e:'shut',m:'w',t:sway(t,12),rot:6,p:t*9,r:[190,120],l:[-128,262]});s+=P(d,{w:86})+P(d,{w:58,s:'#ff8fb1'});
 s+=he(bx,1400,1.15,{e:t>30.2?'squeeze':'big',m:'open',t:-8,rot:-20,l:[150,70],r:[160,110]})+G(bx-150,1230,1,P('M0 0 q-20 34 0 44 q20 -10 0 -44Z',{f:'#8fd0ff',w:10})+P('M-60 60 q-20 34 0 44 q20 -10 0 -44Z',{f:'#8fd0ff',w:10}))+P(`M${bx-190} 1830 q-50 -20 -80 10 M${bx-120} 1850 q-50 -20 -80 10`,{w:12})+been(mix(1500,890,J),1180+bob(t,20),t);return s}],
[33.42,t=>{ // wherever I go: cart, train, boat, one red thread
 const k=t<34.95?0:t<35.86?1:2,a=[33.42,34.95,35.86][k],T=t-a,x=mix([-100,-60,-40][k],[345,560,640][k],sm(0,.55,T))+T*34,b=Math.abs(sin(t*9))*10;let s;const W=(x,y,r)=>G(x,y,1,C(0,0,r,'#ffd23e',{s:K,w:16})+P(`M${-r} 0 L${r} 0 M0 ${-r} L0 ${r}`,{w:11}),t*260);
 if(k==0){s=bg('#fff','#ffe9bf',540,1100,t)+P('M-60 1520 Q300 1380 620 1500 T1160 1470 L1160 2000 L-60 2000Z',{f:'#bfe7a8'});for(let i=0;i<5;i++)s+=G(((i*310-T*420)%1550+1550)%1550-200,1430,1,P('M0 90 L0 -30',{w:20})+C(0,-90,80,'#7fcf8a',{s:K,w:14}));
  s+=thread([-60,1500,x-170,1290],t)+she(x-60,1060-b,.95,{e:'dot',m:'w',t:sway(t,6),l:[-130,150]})+G(x,1500-b,1,P('M-230 -60 L190 -60 L160 60 L-200 60Z',{f:'#ff9a2e'})+P('M160 0 L330 -10',{w:20}))+W(x-30,1590,92)+G(x+365,1470-b*.6,1,[-95,-50,55,95].map((q,i)=>P(`M${q} 60 L${q+sin(t*12+i*1.6)*22} 142`,{w:20})).join('')+P('M-130 -30 Q-170 20 -150 70',{w:12})+P('M-130 30 C-150 -50 -90 -62 -30 -58 C0 -110 60 -100 66 -56 C120 -50 134 0 126 60 C120 96 -120 96 -130 30Z',{f:'#fff'})+G(120,-90,.62,P('M-70 -70 C-130 -120 -120 -190 -80 -210 M70 -70 C130 -120 120 -190 80 -210',{w:26,s:'#8a5a2b'})+P('M0 -100 C80 -104 104 -50 92 20 C80 110 50 130 0 130 C-50 130 -80 110 -92 20 C-104 -50 -80 -104 0 -100Z',{f:'#fff'})+C(0,92,46,'#ffb3c4',{ry:28})+eye(-40,6,'dot')+eye(40,6,'dot')+C(0,-54,14,'#e0203c')))}
 else if(k==1){s=bg('#fff','#cfe3ff',540,1000,t)+P('M-60 1640 L1160 1640 M-60 1700 L1160 1700',{w:16});for(let i=0;i<9;i++)s+=P(`M${((i*150-T*800)%1350+1350)%1350-100} 1630 l0 80`,{w:20});s+=thread([-60,1330,x-300,1270],t);
  s+=G(x-150,1420-b,1,P('M-250 -210 L210 -210 L210 170 L-250 170Z',{f:'#4f7be0'})+P('M-110 -170 L90 -170 L90 60 L-110 60Z',{f:'#fff3c4'}))+G(x-160,1340-b,.72,sheHead({e:'happy',m:'open'}))+P(`M${x-262} ${1482-b} L${x-58} ${1482-b}`,{w:18})+G(x+230,1420-b,1,P('M-150 -60 L-10 -60 L-10 -210 L60 -210 L60 -60 C190 -60 200 60 200 170 L-150 170Z',{f:'#e0203c'})+C(140,20,24,'#ffe27a',{s:K,w:10}))+W(x-290,1620,56)+W(x-60,1620,56)+W(x+160,1620,56)+W(x+330,1620,56);for(let i=0;i<4;i++){const u=(T*1.3+i/4)%1;s+=C(x+250-u*420,1160-u*260,34+u*60,'#fff',{s:K,w:12})}}
 else{s=bg('#2c3a7e','#3a4a95',540,760,t*.6)+moon(840,790,.72,'happy','w');for(let i=0;i<14;i++)s+=spark((i*397)%1080,(i*263)%900+40,.14,'#fff');s+=thread([-60,1420,x-190,1290],t)+she(x-40,1120+sin(t*4)*10,.95,{e:'big',m:'w',t:sway(t,6),l:[-140,130]})+G(x,1500+sin(t*4)*10,1,P('M-320 -60 Q0 20 320 -60 C260 120 -260 120 -320 -60Z',{f:'#c9783c'}),sin(t*3)*3);for(let j=0;j<4;j++){let d=`M-80 ${1600+j*95}`;for(let q=0;q<9;q++)d+=` q75 ${-40*(q%2?-1:1)*(sin(t*3+j)*.4+.8)} 150 0`;s+=(j?'':P(d+' L1400 2000 L-80 2000Z',{f:'#4f8fe0',s:'none'}))+P(d,{s:j?'#8fc0ff':K,w:14})}}
 return s}],
[36.98,t=>{ // her heart arrives
 const u=cl((t-37.25)/.78),y=mix(-500,1030,u*u),hit=t>38.03?Math.exp(-(t-38.03)*6):0,h=t>38.03;let s=bg('#fff',h?'#ffdbe4':'#dfe6ee',540,1150,t*(h?1.4:.3));
 const q=hit*.3*cos((t-38.03)*22);s+=P('M150 1805 Q540 1775 930 1805',{w:13,s:'#c9ced6'});s+=he(540,1400+hit*50,1.35,{e:h?(t>38.9?'heart':'big'):(t<37.5?'shut':'big'),m:h?'open':(t<37.5?'wob':'o'),t:h?0:-4,l:h?[-150,-150]:[-60,230],r:h?[150,-150]:[120,-62]});
 if(t<38.03)s+=thread([702,1322,560,y+230],t);
 if(t>37.2)s+=G(540,(h?965+hit*60-bob(t,18):y),1,`<g transform="scale(${2.9*(1+q)} ${2.9*(1-q)})">${heart('#ff5c7a',7)+P('M-76 -38 q10 -34 36 -30',{s:'#fff',w:10})}</g>`);
 if(h)for(let i=0;i<10;i++){const a=i/10*6.283,r=mix(300,820,cl((t-38.03)/.9)),z=1-cl((t-38.5)/.9);if(z>0)s+=G(540+cos(a)*r,1000+sin(a)*r,.42*z,heart(),a*57)}return s}],
[40.3,t=>{ // she is back; together
 const u=pop(40.35,t,.5),d=t>42.75,j=bob(t,d?60:22);let s=bg('#fff','#ffdbe4',540,1050,t*1.3)+moon(940,770,.6,'happy','open');
 for(let i=0;i<9;i++){const q=((t-40)*.55+i/9)%1;s+=G((i*263)%1040+20,1750-q*1150,.34,heart(['#ff6f86','#ffb3c4','#ff3d5e'][i%3]),sin(t*4+i)*18)}
 s+=G(545,985-j,2.6*(1+.03*bob(t)),heart('#ff5c7a',8)+P('M-76 -38 q10 -34 36 -30',{s:'#fff',w:10}),d?sway(t,4):0);
 s+=she(mix(-320,275,u),1430-j,1.02,{e:'happy',m:'open',t:sway(t,d?12:5),p:u<.95?t*16:undefined,r:[165,-258],l:[-150,d?-60+sway(t,50):20]})+he(815,1430-j,1.02,{e:d?'happy':'heart',m:'open',t:sway(t,d?-12:-5),l:[-165,-258],r:[150,d?-60-sway(t,50):20]});
 if(t>44.5)s+=wind(t);return s}],
[45.0,t=>{const u=t-45;return bg('#fff','#ffe9bf',400,1150,t*1.2)+wind(t)+G(330+sway(t,8),1180,1.75,heBody()+heHead({e:'big',m:'o',bare:1})+hair(t,120,1)+hand(-1,-128,262)+hand(1,128,262)+G(u*40,-u*60,1,PAGDI,u*24),-5)}]];

const confetti=(t,n=26)=>{let s='';for(let i=0;i<n;i++){const y=((t*(260+(i*37)%160)+i*211)%2100)-100,x=(i*263)%1080+sin(t*3+i)*40;s+=G(x,y,1,P('M-16 -9 L16 -9 L16 9 L-16 9Z',{f:['#ff6f86','#ffd23e','#38b6a0','#4f7be0','#ff9a2e'][i%5],w:7}),t*200+i*50)}return s};
const stars=(t,n=18)=>{let s='';for(let i=0;i<n;i++)s+=spark((i*397)%1080,(i*263)%1000+40,.12+.08*Math.abs(sin(t*3+i)),'#fff');return s};
const old=(i,d)=>t=>{const c=CUR;CUR=t+d;const s=OLD[i][1](t+d);CUR=c;return s};
const dhol=(x,y,s,t)=>{const h=sin(PI*PH(NOW))>0;return crit(x,y,s,'#f6c48a','round',PAGDI,'happy','open',sway(t,5),{x:G(0,300,1,P('M-150 -84 C-60 -130 60 -130 150 -84 L150 84 C60 130 -60 130 -150 84Z',{f:'#e0203c'})+P('M-150 -84 L-90 104 L-30 -112 L30 112 L90 -104 L150 84',{s:'#ffd23e',w:11})+C(-152,0,34,'#fff3d6',{ry:86,s:K,w:14})+C(152,0,34,'#fff3d6',{ry:86,s:K,w:14}))+arm(`M-120 190 Q-250 200 ${h?-240:-215} ${h?170:270}`)+P(`M${h?-240:-215} ${h?170:270} L-170 ${h?230:310}`,{w:16})+arm(`M120 190 Q250 200 ${h?215:240} ${h?270:170}`)+P(`M${h?215:240} ${h?270:170} L170 ${h?310:230}`,{w:16})})};
const danceArms=(k,t)=>{const u=sin(PI*PH(NOW)+k)*.5+.5;return{l:[-165,mix(-170,40,u)],r:[165,mix(40,-170,u)]}};
const HEARTC=(x,y,s)=>`M${x} ${y+95*s} C${x-60*s} ${y+50*s} ${x-112*s} ${y+8*s} ${x-104*s} ${y-44*s} C${x-96*s} ${y-96*s} ${x-28*s} ${y-98*s} ${x} ${y-42*s} C${x+28*s} ${y-98*s} ${x+96*s} ${y-96*s} ${x+104*s} ${y-44*s} C${x+112*s} ${y+8*s} ${x+60*s} ${y+50*s} ${x} ${y+95*s}Z`;
const SC=[
[0,old(4,13.85)],
[3.5,t=>{ // through the telescope: the moon slides away, she slides in
 const p=sm(4.6,5.5,t),lk=t>6.0;let s=`<rect x="-200" y="-200" width="1480" height="2320" fill="#171330"/>`+bg('#171330','#221c44',540,1130,t*.6);
 s+=`<clipPath id="ln"><circle cx="540" cy="1140" r="455"/></clipPath><g clip-path="url(#ln)"><rect x="0" y="600" width="1080" height="1100" fill="#3c4ea0"/>${stars(t,26)}`+moon(540-p*1000+sin(t*2)*14,1130,1.35,t>4.4?'big':'happy',t>4.4?'o':'w')+(lk?[0,1,2,3,4,5].map(i=>{const u=((t-6)*1.1+i/6)%1;return G(150+i*156,1500-u*600,.5,heart(),sin(t*5+i)*14)}).join(''):'')+she(540+(1-p)*1000+sin(t*2)*14,1100-bob(t,14),1.45,{e:lk?'happy':'big',m:lk?'open':'w',t:sway(t,6),r:[lk?180:128,lk?20+sway(t,40):262]})+house(40,2100,1000,420,'#e88aa4')+'</g>';
 s+=`<circle cx="540" cy="1140" r="462" fill="none" stroke="${K}" stroke-width="52"/><circle cx="540" cy="1140" r="488" fill="none" stroke="#ff9a2e" stroke-width="34"/>`;return s}],
[6.68,old(5,10.31)],
[10.08,t=>{ // his kite carries the invitation up
 const u=sm(10.2,11.45,t),c=t>11.5,j=t>12.5,kx=mix(980,c?430:470,u)+(c?0:sin(t*7)*30),ky=mix(1640,c?1290:900,Math.sin(u*PI*.5))+(c?0:sin(t*9)*20);let s=bg('#33408a','#40509f',380,1000,t*.6)+stars(t)+moon(900,720,.55,'happy','w');
 s+=house(690,2200,420,640,'#8f7bd6')+he(900,1265-bob(t,16),.78,{e:j?'heart':'big',m:'open',t:-8,l:[-150,c?-60:60],r:[150,c?-60:20]});if(j)for(let i=0;i<7;i++){const q=((t-12.5)*.9+i/7)%1;s+=G(120+i*100,1400-q*620,.42,heart(),sin(t*4+i)*15)}
 s+=she(400,1120-bob(t,j?30:10),1.5,{e:j?'happy':'big',m:c?'open':'o',t:sway(t,6),l:c?[-90,190]:[-140,110+sin(t*8)*14],r:c?[96,190]:[140,40+sin(t*8)*14]});
 s+=P(`M800 1400 Q${(800+kx)/2} ${1500} ${kx} ${ky+70}`,{s:'#fff',w:8})+G(kx,ky,c?1.05:1.3,P('M0 -130 L110 0 L0 130 L-110 0Z',{f:'#ffd23e'})+G(0,-4,.55,heart())+P('M0 130 q-24 30 0 54 q24 24 0 54',{w:11,s:'#e0203c'}),c?sway(t,6):sin(t*8)*16-20);
 if(c)s+=arm('M276 1400 Q250 1460 330 1330')+arm('M522 1400 Q560 1460 528 1330');
 s+=P('M-60 1560 L700 1560 L700 2000 L-60 2000Z',{f:'#ffc1cf'});for(let i=0;i<6;i++)s+=P(`M${40+i*120} 1600 l0 400`,{w:13});
 return s}],
[14.25,old(6,6.41)],
[17.5,t=>{ // a boy in every window
 let s=bg('#fff','#ffe0b8',540,900,t)+P('M30 600 L1050 600 L1050 1500 L30 1500Z',{f:'#ffc98f'})+P('M-20 600 L1100 600',{w:34})+P('M-60 1500 L1140 1500 L1140 2000 L-60 2000Z',{f:'#e9dcc8'});
 [[70,650,'#cfd6dd','round',QUIFF,'happy','whistle',18.0],[570,650,'#f6c48a','round',CAP,'happy','open',18.93],[70,1080,'#fff','cat',SHADES,'','open',19.6],[570,1080,'#a9cff0','round',QUIFF,'heart','whistle',20.0]].forEach((q,i)=>{const k=pop(q[7],t,.3),D=`M${q[0]} ${q[1]+390} L${q[0]} ${q[1]+110} Q${q[0]+220} ${q[1]-60} ${q[0]+440} ${q[1]+110} L${q[0]+440} ${q[1]+390}Z`;
  s+=P(D,{f:'#5b4a86'})+`<clipPath id="w${i}"><path d="${D}"/></clipPath><g clip-path="url(#w${i})">`+(k>0?crit(q[0]+220,mix(q[1]+620,q[1]+240,k)-bob(t+i*.1,18),1.12,q[2],q[3],q[4],q[5],q[6],sway(t+i*.2,7)):'')+'</g>'+P(D)+P(`M${q[0]-14} ${q[1]+392} l468 0`,{w:30});
  if(k>.9){const u=((t-q[7])*1.1)%1;s+=i%2?G(q[0]+220+sin(u*9)*40,q[1]+300+u*280,.4,heart(),sin(t*6)*14):note(q[0]+300,q[1]+230+u*260,.8,'#7a1230')}});
 const x=-180+(t-17.5)*480;return s+she(x,1480-bob(t,20),.98,{p:t*16,e:'squeeze',m:'wob',rot:7,l:[-108,84],r:[108,84]})}],
[20.5,old(7,2.86)],
[23.98,t=>{ // the moon peeps again, so they pull it down
 const c=sm(24.0,24.4,t),d=(sm(25.2,25.4,t)+sm(25.63,25.83,t)+sm(26.05,26.3,t))/3,k=sm(26.0,26.4,t),j=t>26.5;let s=bg(k>.5?'#171c46':'#27336e',k>.5?'#1f2656':'#33428a',540,820,t*.5)+stars(t);
 s+=moon(540,820+d*760,1.3,d>.1?'big':(t>24.7?'happy':'dot'),d>.1?'o':'open')+(c<1?G(540+c*1000,860,1.75,cloud(0,0,1,'#cfdcff')+cloud(-60,-90,.8,'#e4ecff')):'');
 const tug=d>0&&d<1?sin(t*26)*6:0;if(!j)s+=P(`M${400} ${860+d*760} L290 1480 M680 ${860+d*760} L790 1480`,{s:'#ffd23e',w:15});
 s+=P('M-80 1560 Q540 1290 1160 1560 L1160 2040 L-80 2040Z',{f:k>.5?'#2a4a5e':'#3f7a6e'});
 const o=j?{}:{};s+=he(mix(290,345,sm(26.4,26.7,t))+tug,1420+d*20*(1-k)-(j?bob(t,18):0),1.1,j?{e:'heart',m:'open',t:8,r:[120,150],l:[-128,262]}:{e:d>0?'squeeze':'dot',m:d>0?'wob':'o',rot:-8*d,l:[-30,60+d*90],r:[30,80+d*90]});
 s+=she(mix(790,750,sm(26.4,26.7,t))-tug,1410+d*20*(1-k)-(j?bob(t,18):0),1.1,j?{e:'happy',m:'open',t:-8,l:[-120,150],r:[128,262]}:{e:d>0?'squeeze':'dot',m:d>0?'wob':'o',rot:8*d,l:[-30,80+d*90],r:[30,60+d*90]});
 if(j)s+=G(548,1060,1.25*pop(26.5,t)*(1+.1*bob(t)),heart('#ff4d6d',11));return s}],
[28.12,old(0,-28.1)],
[31.72,old(1,-28.4)],
[35.22,t=>{ // bhangra
 let s=bg('#fff','#ffd9a8',540,1150,t*2)+confetti(t,18);const b=[[150,'#cfd6dd','round',QUIFF],[930,'#a9cff0','round',CAP]];b.forEach((q,i)=>s+=crit(q[0],1010-bob(t+.22,50),.95,q[1],q[2],q[3],'happy','open',sway(t,10)));
 s+=he(300,1290-bob(t,70),1.3,{e:'happy',m:'open',t:sway(t,12),rot:sway(t,6),p:PH(NOW)*PI,...danceArms(0,t)})+she(780,1290-bob(t,70),1.3,{e:'happy',m:'open',t:sway(t,-12),rot:sway(t,-6),p:PH(NOW)*PI,...danceArms(PI,t)});return s}],
[38.87,t=>{ // dhol and a moon in shades
 let s=bg('#27336e','#3c4ca0',540,820,t*2)+stars(t)+G(540,800-bob(t,40),1.15,moon(0,0,1,'dot','open')+G(0,-4,.95,SHADES),sway(t,12));
 const g=[['cat','#fff','#ff8fb1',130],['bun','#ffe3ec','#9b7be8',950]];g.forEach((c,i)=>s+=crit(c[3],1290-bob(t+.22,40),1.0,c[1],c[0],'','happy','open',sway(t,i?9:-9),{veil:c[2]}));
 s+=dhol(540,1390-bob(t,30),1.35,t);for(let i=0;i<4;i++){const u=(PH(NOW)/2+i/4)%1;s+=note([200,420,680,900][i]+sin(u*6)*30,1180-u*420,.9,['#ffd23e','#ff8fb1','#8fd0ff','#bdf0d6'][i])}return s}],
[42.49,t=>{ // everybody
 let s=bg('#fff','#ffdbe4',540,1050,t*2)+moon(540,780-bob(t,30),.95,'happy','open');
 [[110,'cat','#fff','','#ff8fb1'],[325,'round','#cfd6dd',QUIFF],[755,'round','#a9cff0',CAP],[970,'bun','#ffe3ec','','#9b7be8']].forEach((q,i)=>s+=crit(q[0],1130-bob(t+(i%2)*.22,55),.86,q[2],q[1],q[3],'happy','open',sway(t,i%2?9:-9),{veil:q[4]}));
 s+=dhol(540,1230-bob(t,26),1.06,t)+he(250,1420-bob(t,80),1.12,{e:'happy',m:'open',t:sway(t,12),p:PH(NOW)*PI,...danceArms(0,t)})+she(830,1420-bob(t,80),1.12,{e:'happy',m:'open',t:sway(t,-12),p:PH(NOW)*PI,...danceArms(PI,t)});return s+confetti(t)}],
[45.5,old(8,-18.46)],
[48.95,t=>{ // her steps: flowers bloom where she walks
 const T=t-48.95,ph=PH(NOW)*PI,sw=sin(ph/2),sp=230;let s=bg('#fff','#ffe3ea',540,1100,t)+P('M-60 1625 L1140 1625 L1140 2000 L-60 2000Z',{f:'#cdeec2'});
 for(let k=-4;k<12;k++){const b=k*.885,x=560-(T-b)*sp+(k%2?60:-60);if(x<-120||T<b&&k>=0)continue;const g=k<0?1:pop(48.95+b,t,.35);s+=G(x,1640+(k%2+2)%2*70,g*1.15,P('M0 0 L0 70',{s:'#2f9a5a',w:15})+[0,72,144,216,288].map(a=>C(cos(a/57.3)*34,-20+sin(a/57.3)*34,25,['#ff8fb1','#ffd23e','#b79bff'][(k+6)%3],{s:K,w:9})).join('')+C(0,-20,17,'#fff3b0',{s:K,w:8}),sin(t*4+k)*8)}
 const lift=sin(ph);let v='M440 1000';for(let k=1;k<=14;k++){const u=k/14;v+=` L${(440-u*600).toFixed(0)} ${(1000+u*260+sin(u*6-T*6)*70*u).toFixed(0)}`}
 s+=P(v,{w:170})+P(v,{w:136,s:'#ff8fb1'});
 const lg=(x,l)=>P(`M${x} 1390 L${x+l*.4} ${1610-Math.max(0,l)*1.1} l58 0`,{w:62})+P(`M${x} 1390 L${x+l*.4} ${1610-Math.max(0,l)*1.1} l58 0`,{w:30,s:'#fff'})+[-34,0,34].map(d=>C(x+l*.38+d,1560-Math.max(0,l)*1.1,15,'#ffd23e',{s:K,w:8})).join('');
 s+=lg(450,lift*80)+lg(590,-lift*80)+G(540,915,1.5,G(0,0,1,sheBody({p:0}).replace(legs(52,336,0),'')+C(-60,240,9,'#ffd23e')+C(0,250,9,'#ffd23e')+C(60,240,9,'#ffd23e'),sw*7)+G(sw*14,0,1,sheHead({e:'shut',m:'w'}),sw*-7)+hand(-1,-170+sw*24,220)+hand(1,160+sw*24,150));
 [0,1,2].forEach(i=>{const u=(T*1.6+i/3)%1;s+=spark(300+i*240,1500-u*160,.4*(1-u))});return s}],
[52.55,t=>{ // he tries the same walk
 const f=sm(55.15,55.4,t),q=PH(NOW)*PI/2,sw=sin(q);let s=bg('#fff','#ffe3b0',540,1100,t)+P('M-60 1710 L1140 1710',{w:15});
 s+=she(mix(620,800,sm(52.5,56,t)),1260-Math.abs(sin(q*2))*10,1.2,{p:q*2,e:f>.5?'happy':'shut',m:f>.5?'open':'w',rot:sw*6,t:-sw*10,l:[-170+sw*30,230],r:[150+sw*30,150]});
 s+=he(mix(230,300,sm(52.5,56,t))-f*20,mix(1275,1400,f)-Math.abs(sin(q*2))*14*(1-f),1.15,{p:f>.5?undefined:q*2,e:f>.5?'squeeze':'shut',m:f>.5?'open':'w',rot:mix(sw*17,78,f),t:-sw*20*(1-f),l:[-170+sw*50,210],r:[150+sw*50,120]});
 if(f>.6)for(let i=0;i<4;i++){const a=t*5+i*1.57;s+=spark(430+cos(a)*140,1330+sin(a)*44,.42)}return s}],
[56.2,t=>{NT=1;const s=`<g transform="translate(1080 0) scale(-1 1)">${old(8,-29.1)(t)}</g>`;NT=0;return s}],
[59.45,t=>{ // one look back, one wink
 const w=t>61.98;let s=bg('#fff','#d9f5df',540,1150,t*1.4);   // flowers and petals drift round her
 for(let i=0;i<16;i++){const a=i*.3927+t*.55,R=440+(i%2)*130,x=540+cos(a)*R,y=1190+sin(a)*(R+150);if(y<640)continue;s+=G(x,y,.85+.15*bob(t+i*.1),[0,72,144,216,288].map(q=>C(cos(q/57.3)*34,sin(q/57.3)*34,25,['#ff8fb1','#ffd23e','#b79bff','#ff9a2e'][i%4],{s:K,w:9})).join('')+C(0,0,17,'#fff3b0',{s:K,w:8}),t*50+i*30)}
 for(let i=0;i<12;i++){const u=(t*.35+i/12)%1;s+=G((i*263)%1080+sin(t*2+i)*40,640+u*1300,1,P('M0 -22 C22 -8 16 18 0 24 C-16 18 -22 -8 0 -22Z',{f:'#ffb3c4',w:8}),t*90+i*40)}
 s+=she(540+sway(t/1,14),1170,1.95,{e:w?'wink':'shut',m:w?'open':'w',t:sin(PH(NOW)*PI/2)*11,rot:sin(PH(NOW)*PI/2)*-5,l:[-150,230],r:w?[120,70]:[150,230]});
 if(w){s+=G(800,1060-(t-62)*260,1.0*pop(62,t),heart(),12);for(let i=0;i<5;i++)s+=spark([150,930,110,960,260][i],[800,760,1400,1480,660][i],.8*Math.abs(sin(t*6+i)))}return s}],
[62.62,old(9,-32.66)],
[66.08,t=>{ // more jogis, until he steps in
 const j=sm(68.4,68.7,t),J=pop(66.1,t,.4),J2=pop(66.75,t,.4);let s=bg('#fff','#ffe3b0',540,1150,t*1.5);const a=[[mix(1500,930,J),1150+j*1300,1,1],[mix(-420,150,J2),1150+j*1300,-1,1]];
 a.forEach(q=>s+=jogi(q[0],q[1]+bob(t,20),t,q[2],.92));
 if(j<.5)for(let i=0;i<6;i++){const q=((t-66)*.7+i/6)%1;s+=note(540+cos(i*1.05+t)*mix(420,170,q),1020+sin(i*1.05+t)*mix(330,150,q),.9,['#8a3b00','#e0203c','#0d4f45'][i%3])}if(j>.5)for(let i=0;i<8;i++){const u=((t-68.5)*.9+i/8)%1;s+=G(120+i*120,1560-u*900,.45,heart(),sin(t*5+i)*16)}
 const k=pop(68.35,t,.35);s+=she(mix(540,690,j),1090-bob(t,16),1.12,{e:j>.5?'happy':'shut',m:j>.5?'open':'w',t:sway(t,j>.5?6:14),rot:j>.5?0:sin(t*3)*8,l:j>.5?[-120,140]:[-170,120],r:j>.5?[128,262]:[170,120]});
 a.forEach(q=>s+=been(q[0],q[1]+bob(t,20),t,q[2],.92));
 if(j<.5)s+=he(540,1640-bob(t,20),.95,{e:'big',m:'wob',t:sin(t*9)*7,l:[-96,90],r:[96,90]});
 if(k>0)s+=he(mix(540,385,j),mix(1640,1110,k)-bob(t,16),1.12,{e:'squeeze',m:'open',t:6,r:[190,150],l:[-128,262]});
 return s}],
[70.05,old(10,-36.05)],
[73.42,t=>{ // all round the world, the thread leads back to him
 const u=sm(73.6,76.3,t),a=mix(.62,5.72,u),cx=540,cy=1290,R=300;let s=bg('#33408a','#40509f',cx,cy,t*.8)+stars(t,26)+moon(930,720,.5,'happy','w');
 const at=(q,f)=>`<g transform="translate(${cx} ${cy}) rotate(${q*57.2958}) translate(0 ${-R-376*.6+6}) scale(.6)">${f}</g>`;
 let d='';for(let k=0;k<=60;k++){const q=mix(.1,a-.06,k/60),r=R+52+sin(k*.9-t*7)*9;d+=(k?'L':'M')+(cx+sin(q)*r).toFixed(0)+' '+(cy-cos(q)*r).toFixed(0)}
 s+=C(cx,cy,R,'#5aa7ee',{s:K,w:17})+`<clipPath id="gl"><circle cx="${cx}" cy="${cy}" r="${R-8}"/></clipPath><g clip-path="url(#gl)"><g transform="rotate(${-u*60} ${cx} ${cy})">`+P('M330 1130 C420 1040 560 1080 540 1190 C530 1280 400 1290 350 1380 C280 1330 250 1210 330 1130Z',{f:'#7fcf8a',w:12})+P('M640 1260 C760 1180 880 1260 840 1380 C800 1500 660 1560 600 1460 C560 1390 580 1310 640 1260Z',{f:'#7fcf8a',w:12})+P('M380 1500 C460 1460 540 1540 480 1610 C420 1650 340 1590 380 1500Z',{f:'#7fcf8a',w:12})+'</g></g>'+P(d,{s:'#ff3d5e',w:13});
 s+=at(0,he(0,0,1,{e:u>.9?'heart':'big',m:u>.9?'open':'w',r:[130,150],t:sway(t,5)}));s+=at(a,she(0,0,1,{p:t*15,e:u>.9?'happy':'dot',m:'open',t:5,l:[-130,150]}));return s}],
[76.52,old(11,-39.56)],
[79.92,old(12,-39.56)]];
function draw(t,text){NOW=t;let i=0;while(i<SC.length-1&&t>=SC[i+1][0]-1e-6)i++;const a=SC[i][0],T=t-a,z=i&&T<.2?1+.16*Math.pow(1-T/.2,2):1;const sd=Math.floor(t*7.5)%4+2;CUR=t;
 const F=(id,sc,seed)=>`<filter id="${id}" x="-40" y="-40" width="1160" height="2000" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="${seed}"/><feDisplacementMap in="SourceGraphic" scale="${sc}" xChannelSelector="R" yChannelSelector="G"/></filter>`;
 let s=`<g transform="translate(540 1000) scale(${z}) translate(-540 -1000)">${run(i,t)}</g>`;
 if(t>83.9){const q=cl((t-83.9)/1.05),h=16*Math.pow(1-q,1.6);s=run(0,t-85.1)+(h>.03?`<clipPath id="ir"><path d="${HEARTC(540,1180,h)}"/></clipPath><g clip-path="url(#ir)">${s}</g>`+P(HEARTC(540,1180,h),{s:'#ff4d6d',w:26}):'')}   // heart closes on the opening picture
 return `<svg width="1080" height="1920" viewBox="0 0 1080 1920">${F('r',14,sd)}${F('q',6,sd+5)}<g filter="url(#r)">${s}</g>${text?`<g filter="url(#q)">${lyric(t)}</g>`:''}</svg>`}
function run(i,t){return SC[i][1](t)}
(async()=>{const [out,mode,a,b]=process.argv.slice(2);const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});const FD=process.env.FONTS,ft=f=>fs.readFileSync(FD+'/'+f).toString('base64');
 await p.setContent(`<style>@font-face{font-family:Kalam;font-weight:700;src:url(data:font/woff2;base64,${ft('kalam-devanagari-700-normal.woff2')})}body{margin:0;background:#fff;overflow:hidden}</style><div id="d"></div>`);await p.evaluate(()=>document.fonts.load('700 50px Kalam','अ'));
 MW=await p.evaluate(ws=>{const c=document.createElement('canvas').getContext('2d');c.font='700 100px Kalam';return Object.fromEntries(ws.map(w=>[w,c.measureText(w).width]))},LY.flatMap(l=>l.rows.flat().map(w=>w[1])));
 const shot=async t=>{await p.evaluate(h=>{document.getElementById('d').innerHTML=h},draw(t,mode!=='clean'));return p.screenshot({type:'jpeg',quality:96})};
 if(mode==='stills'){for(const t of a.split(','))fs.writeFileSync(`${out}_${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t))}
 else for(let i=+a;i<+b;i++)fs.writeFileSync(`${out}/${String(i).padStart(4,'0')}.jpg`,await shot(i/15));
 await br.close()})();
