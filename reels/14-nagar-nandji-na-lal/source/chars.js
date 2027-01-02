// Reel 14 drawing kit: our own little Kanha, gopi, cow and peacock. Every shape is code.
const K='#2a1230',sin=Math.sin,cos=Math.cos,PI=Math.PI;
const P=(d,o={})=>`<path d="${d}" fill="${o.f||'none'}" stroke="${o.s===undefined?K:o.s}" stroke-width="${o.w||13}" stroke-linecap="round" stroke-linejoin="round" ${o.x||''}/>`;
const C=(x,y,r,f=K,o={})=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${o.ry||r}" fill="${f}" stroke="${o.s||'none'}" stroke-width="${o.w||11}"/>`;
const G=(x,y,s,t,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${t}</g>`;
const FL=(t)=>`<g transform="scale(-1 1)">${t}</g>`;
const GOLD='#ffc93a',SK='#f2b98a',BL='#7db8f2';
function eye(x,y,k,d=1){ // d=-1 left, 1 right
 if(k=='shut')return P(`M${x-27} ${y-4} Q${x} ${y+22} ${x+27} ${y-4}`,{w:10})+P(`M${x+d*26} ${y-4} l${d*13} -8`,{w:8});
 if(k=='happy')return P(`M${x-26} ${y+10} Q${x} ${y-24} ${x+26} ${y+10}`,{w:10});
 const lx=k=='left'?-11:k=='right'?11:0,o=k=='wide'?1.18:1;
 return P(`M${x-31*o} ${y+4} Q${x} ${y-38*o} ${x+31*o} ${y+4} Q${x} ${y+34*o} ${x-31*o} ${y+4}Z`,{f:'#fff',w:9})+C(x+lx,y,19*o,K,{ry:22*o})+C(x+lx-6,y-9,7,'#fff')+C(x+lx+7,y+8,4,'#fff')+P(`M${x+d*30*o} ${y+2} l${d*16} -10`,{w:9})}
const brow=(x,y,a=0)=>G(x,y,1,P('M-26 6 Q0 -12 26 6',{w:8}),a);
function mouth(y,k){if(k=='open')return P(`M-26 ${y} Q0 ${y+8} 26 ${y} Q22 ${y+44} 0 ${y+44} Q-22 ${y+44} -26 ${y}Z`,{f:'#e8506a',w:9});
 if(k=='o')return C(0,y+13,12,'#e8506a',{ry:16,s:K,w:9});if(k=='side')return P(`M-16 ${y+8} Q6 ${y+18} 24 ${y}`,{w:9});if(k=='pout')return P(`M-16 ${y+12} Q0 ${y-4} 16 ${y+12}`,{w:9});
 return P(`M-24 ${y} Q0 ${y+24} 24 ${y}`,{w:9})}
const blush=(x,y,f)=>C(x,y,26,f,{ry:16});
// the nose ring: hero prop of the film
const nath=(x,y,s,r=0,sh=0)=>G(x,y,s,C(0,0,70,'none',{s:K,w:34})+C(0,0,70,'none',{s:GOLD,w:16})+[150,180,210].map((a,i)=>C(cos(a/57.3+1.57-PI/2)*70*(1),sin(a/57.3-1.57-PI/2)*70*-1,i==1?24:17,i==1?'#e4263f':'#fff6dc',{s:K,w:8})).join('')+[-40,0,40].map(a=>P(`M${sin(a/57.3)*70} ${84} l0 26`,{w:8})+C(sin(a/57.3)*70,116,10,'#fff6dc',{s:K,w:7})).join('')+(sh?G(54,-58,sh,P('M0 -60 Q8 -8 60 0 Q8 8 0 60 Q-8 8 -60 0 Q-8 -8 0 -60Z',{f:'#fff',w:9})):''),r);
const feather=(x,y,s,r=0)=>G(x,y,s,P('M0 0 C-14 -60 -8 -110 0 -150',{w:12,s:'#1f7a4d'})+P('M0 -40 C-60 -90 -74 -190 0 -250 C74 -190 60 -90 0 -40Z',{f:'#2fa866',w:12})+C(0,-165,36,GOLD,{ry:46})+C(0,-160,27,'#1e9fd0',{ry:34})+C(0,-154,15,'#2b2a86',{ry:20})+P('M-42 -120 l16 12 M42 -120 l-16 12 M-30 -86 l14 10 M30 -86 l-14 10',{s:'#1f7a4d',w:7}),r);
const lotus=(x,y,s,f='#ff8fb8')=>G(x,y,s,[-62,62,-34,34,0].map(a=>G(0,0,1,P('M0 0 C-44 -40 -34 -104 0 -132 C34 -104 44 -40 0 0Z',{f:Math.abs(a)>50?'#f26fa0':Math.abs(a)>20?f:'#ffc2d8',w:11}),a)).join(''));
const arm=(d,f)=>P(d,{w:46})+P(d,{w:23,s:f});
const bangle=(x,y,a=0)=>G(x,y,1,P('M-15 0 L15 0',{w:20})+P('M-13 0 L13 0',{w:9,s:GOLD}),a);
const hand=(sd,x,y,f,sl,bx=0)=>{const sx=sd*66,sy=168,mx=(sx+x)/2+sd*(40+bx),my=(sy+y)/2+22,q=`M${sx} ${sy} Q${mx} ${my} ${x} ${y}`;
 const u=.34,hx=(1-u)**2*sx+2*u*(1-u)*mx+u*u*x,hy=(1-u)**2*sy+2*u*(1-u)*my+u*u*y,b=.84,wx=(1-b)**2*sx+2*b*(1-b)*mx+b*b*x,wy=(1-b)**2*sy+2*b*(1-b)*my+b*b*y,an=Math.atan2(y-wy,x-wx)*57.3+90;
 return arm(q,f)+(sl?P(`M${sx} ${sy} Q${(sx+mx)/2} ${(sy+my)/2} ${hx} ${hy}`,{w:58})+P(`M${sx} ${sy} Q${(sx+mx)/2} ${(sy+my)/2} ${hx} ${hy}`,{w:35,s:sl}):'')+bangle(wx,wy,an)};
const feet=(x,y,p,f)=>{const a=p===undefined?0:Math.max(0,sin(p))*30,b=p===undefined?0:Math.max(0,-sin(p))*30;return [[-x,a,-1],[x,b,1]].map(([q,l,d])=>P(`M${q} ${y-30} L${q} ${y+26-l} l${d*20} 4`,{w:42})+P(`M${q} ${y-30} L${q} ${y+26-l} l${d*20} 4`,{w:20,s:f})+P(`M${q-15} ${y+6-l} l30 0`,{w:11,s:GOLD})).join('')};
// Kanha
function kHead(o={}){const e=o.e||'dot';return P('M-118 -20 C-176 20 -170 120 -128 150 C-100 130 -84 110 -80 70Z M118 -20 C176 20 170 120 128 150 C100 130 84 110 80 70Z',{f:'#33205c'})
 +P('M-136 -4 C-150 -130 -70 -164 0 -164 C70 -164 150 -130 136 -4 L110 40 L-110 40Z',{f:'#33205c'})
 +P('M0 -112 C82 -112 124 -62 120 8 C118 78 66 122 0 122 C-66 122 -118 78 -120 8 C-124 -62 -82 -112 0 -112Z',{f:BL})
 +P('M-118 -28 C-104 -104 -50 -116 -14 -96 C-40 -84 -60 -60 -66 -40 C-84 -52 -104 -44 -118 -28Z M118 -28 C104 -104 50 -116 14 -96 C40 -84 60 -60 66 -40 C84 -52 104 -44 118 -28Z',{f:'#33205c',w:9})
 +feather(34,-186,.86,16+(o.f||0))
 +P('M-128 -84 C-90 -124 90 -124 128 -84 L120 -132 C92 -150 78 -142 70 -178 C40 -160 22 -176 0 -214 C-22 -176 -40 -160 -70 -178 C-78 -142 -92 -150 -120 -132Z',{f:GOLD})+C(0,-146,17,'#e4263f',{s:K,w:8})+C(-62,-130,10,'#38b6a0',{s:K,w:7})+C(62,-130,10,'#38b6a0',{s:K,w:7})
 +P('M-11 -72 L-9 -36 Q0 -24 9 -36 L11 -72',{s:'#ffe27a',w:10})+C(0,-46,6,'#e4263f')
 +blush(-76,50,'#f09cc4')+blush(76,50,'#f09cc4')+brow(-50,-34,o.b?-10:0)+brow(50,-34,o.b?10:0)+eye(-50,10,e,-1)+eye(50,10,e,1)+P('M-7 42 Q0 50 8 42',{w:8})+mouth(66,o.m||'s')
 +C(-126,62,15,GOLD,{s:K,w:8})+C(126,62,15,GOLD,{s:K,w:8})}
function kBody(o={}){return feet(40,372,o.p,BL)+P('M-70 118 C-92 170 -88 226 -80 250 L80 250 C88 226 92 170 70 118Z',{f:BL})
 +P('M-84 236 C-112 290 -116 340 -104 364 C-60 380 -20 372 0 352 C20 372 60 380 104 364 C116 340 112 290 84 236Z',{f:GOLD})+P('M0 262 C-10 300 -6 330 0 352 M-44 262 Q-64 320 -58 360 M44 262 Q64 320 58 360',{w:8})
 +P('M-88 238 C-40 262 40 262 88 238',{w:36})+P('M-86 238 C-40 260 40 260 86 238',{w:16,s:'#e4263f'})
 +P('M-62 122 C-64 220 -24 292 0 292 C24 292 64 220 62 122',{w:30})+P('M-62 122 C-64 220 -24 292 0 292 C24 292 64 220 62 122',{w:15,s:'#fff',x:'stroke-dasharray="1 22"'})+C(0,292,15,'#ff7fa8',{s:K,w:8})}
const flute=(x,y,r=0,s=1)=>G(x,y,s,P('M-170 0 L170 0',{w:34})+P('M-170 0 L170 0',{w:15,s:'#e9a24b'})+[-130,-100,100,130].map(q=>P(`M${q} -8 l0 16`,{w:9,s:'#e4263f'})).join('')+[20,46,72].map(q=>C(q,0,5)).join(''),r);
function kanha(x,y,s,o={}){const sl=null;let t=kBody(o)+G(0,108,1,G(0,-108,1,kHead(o)),o.t||0);
 if(o.flute)t+=flute(58,84,-9)+hand(-1,6,112,BL,sl,-10)+hand(1,136,92,BL,sl,-10);
 else t+=(o.l?hand(-1,...o.l,BL,sl):hand(-1,-112,248,BL,sl))+(o.r?hand(1,...o.r,BL,sl):hand(1,112,248,BL,sl));return G(x,y,s,t,o.rot||0)}
// gopi. c = [odhni, skirt, choli]
const SETS=[['#ff5d8f','#e4263f','#38b6a0'],['#ffb02e','#2f9e6b','#e4263f'],['#3fc4b4','#8f3fb0','#ffb02e'],['#b07cf0','#f0782c','#2f7fd0'],['#ff8a5c','#2f6fd0','#e4263f'],['#8fd05a','#d63a8a','#ffb02e']];
function gHead(o={}){const c=o.c||SETS[0],e=o.e||'dot',sk=o.sk||SK;return P('M-132 -30 C-160 -190 160 -190 132 -30 C158 60 168 150 132 200 C70 236 -70 236 -132 200 C-168 150 -158 60 -132 -30Z',{f:c[0]})
 +P('M0 -116 C82 -116 122 -62 118 8 C116 78 66 122 0 122 C-66 122 -116 78 -118 8 C-122 -62 -82 -116 0 -116Z',{f:sk})
 +P('M-118 2 C-124 -76 -76 -120 0 -116 C-16 -72 -66 -36 -118 2Z M118 2 C124 -76 76 -120 0 -116 C16 -72 66 -36 118 2Z',{f:K,w:8})
 +P('M0 -116 L0 -84',{s:GOLD,w:9})+C(0,-70,14,GOLD,{s:K,w:8})+C(0,-38,10,'#e4263f')
 +P('M-130 -24 C-152 -170 152 -170 130 -24',{s:GOLD,w:12})
 +blush(-74,52,'#ff9a8f')+blush(74,52,'#ff9a8f')+brow(-48,-30,o.b||0)+brow(48,-30,-(o.b||0))+eye(-48,12,e,-1)+eye(48,12,e,1)+P('M-8 42 Q0 52 9 42',{w:8})+mouth(70,o.m||'s')
 +(o.nath===0?'':G(-16,52,.3,C(0,0,70,'none',{s:K,w:44})+C(0,0,70,'none',{s:GOLD,w:24})+C(-40,56,24,'#e4263f',{s:K,w:12})))
 +C(-116,78,13,GOLD,{s:K,w:8})+C(116,78,13,GOLD,{s:K,w:8})}
function gBody(o={}){const c=o.c||SETS[0],w=o.w||0;let d=feet(42,400,o.p,o.sk||SK)+P('M-58 126 C-76 170 -70 214 -62 232 L62 232 C70 214 76 170 58 126Z',{f:c[2]});
 d+=P(`M-60 222 C-110 290 ${-172-w} 350 ${-180-w} 392 C-110 430 110 430 ${180+w} 392 C${172+w} 350 110 290 60 222Z`,{f:c[1]})+P(`M${-168-w} 366 C-100 402 100 402 ${168+w} 366`,{s:GOLD,w:18})
 +[-1.5,-.5,.5,1.5].map(q=>P(`M${q*26} 236 L${q*78} 350`,{w:6,s:'#00000033'})).join('')+[-102,-52,0,52,102].map(q=>C(q,312-Math.abs(q)*.1,13,'#e8fbff',{s:K,w:7})).join('')+P('M-62 226 L62 226',{w:24})+P('M-60 226 L60 226',{w:10,s:GOLD});return d}
function gopi(x,y,s,o={}){const c=o.c||SETS[0],sk=o.sk||SK;return G(x,y,s,gBody(o)+G(0,108,1,G(0,-108,1,gHead(o)),o.t||0)+(o.l?hand(-1,...o.l,sk,c[2]):hand(-1,-116,258,sk,c[2]))+(o.r?hand(1,...o.r,sk,c[2]):hand(1,116,258,sk,c[2])),o.rot||0)}
const stick=(x,y,r,s=1,f='#e4263f')=>G(x,y,s,P('M0 -95 L0 45',{w:32})+P('M0 -95 L0 45',{w:14,s:f})+P('M0 -95 L0 45',{w:14,s:GOLD,x:'stroke-dasharray="12 24"'}),r);
const cow=(x,y,s,o={})=>G(x,y,s,(o.head?'':P('M100 30 C240 10 330 40 336 150 L336 300 M130 180 L130 300',{w:60})+P('M100 30 C240 10 330 40 336 150 L336 300 M130 180 L130 300',{w:36,s:'#fff'})+P('M40 20 C180 -20 340 10 350 120 C356 220 200 230 60 200Z',{f:'#fff'})+G(210,110,.8,P('M0 30 C-40 20 -40 -30 -34 -56 M-14 -6 L-14 -66 M8 -6 L8 -66 M30 0 L34 -50',{w:20,s:'#ff8fb1'})+C(0,16,34,'#ff8fb1')))
 +P('M-52 -90 C-110 -120 -116 -190 -76 -214 C-78 -170 -56 -140 -24 -124 M52 -90 C110 -120 116 -190 76 -214 C78 -170 56 -140 24 -124',{f:GOLD})+P('M-78 -50 C-150 -80 -186 -40 -176 -10 C-140 14 -100 4 -76 -14Z M78 -50 C150 -80 186 -40 176 -10 C140 14 100 4 76 -14Z',{f:'#fff'})
 +P('M0 -116 C70 -116 96 -70 84 0 C80 60 74 120 0 122 C-74 120 -80 60 -84 0 C-96 -70 -70 -116 0 -116Z',{f:'#fff'})+P('M-68 54 C-40 30 40 30 68 54 C76 110 40 126 0 126 C-40 126 -76 110 -68 54Z',{f:'#ffc4cf',w:10})+C(-22,76,7)+C(22,76,7)+P('M-20 98 Q0 112 20 98',{w:8})
 +P('M0 -88 L18 -60 L0 -32 L-18 -60Z',{f:'#e4263f',w:8})+eye(-42,-4,o.e||'shut',-1)+eye(42,-4,o.e||'shut',1)+P('M-60 128 Q0 168 60 128',{w:22})+P('M-60 128 Q0 168 60 128',{w:9,s:'#e4263f'})+C(0,166,22,GOLD,{s:K,w:9})+P('M0 168 l0 14',{w:8}),o.r||0);
const peacock=(x,y,s,t=0)=>G(x,y,s,[-70,-47,-23,0,23,47,70].map((a,i)=>feather(0,40,1.15,a+sin(t*2+i)*2)).join('')+P('M0 -60 C50 -60 44 0 40 30 C90 70 70 170 0 170 C-70 170 -90 70 -40 30 C-44 0 -50 -60 0 -60Z',{f:'#2f7fd0'})+C(-16,-20,7)+C(16,-20,7)+P('M-8 -2 L0 14 L8 -2Z',{f:GOLD,w:7})+P('M0 -62 l0 -34 M-10 -62 l-12 -28 M10 -62 l12 -28',{w:8})+P('M-22 170 l0 34 M22 170 l0 34',{w:11}));
const petals=(t,n=16,f=['#ff8fb8','#ffc93a','#ff7a3c'])=>{let s='';for(let i=0;i<n;i++){const u=((t*.16+i*.377)%1);s+=G((i*263)%1080+sin(t*1.6+i)*46,-60+u*2040,.9+(i%3)*.25,P('M0 -24 C22 -8 16 18 0 26 C-16 18 -22 -8 0 -24Z',{f:f[i%3],w:8}),t*70+i*40)}return s};
const stars=(t,n=26,h=900)=>{let s='';for(let i=0;i<n;i++)s+=C((i*397)%1080,(i*263)%h+30,4+3*Math.abs(sin(t*2+i)),'#ffe9a8');return s};
const night=(a,b)=>`<defs><linearGradient id="nt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect x="-200" y="-200" width="1480" height="2320" fill="url(#nt)"/>`;
// bandhani dots in rings, the cloth of Gujarat used as sky
const bandhani=(cx,cy,f,t=0,r0=440,n=9)=>{let s='';for(let k=0;k<n;k++){const r=r0+k*96,m=Math.round(r/17);for(let i=0;i<m;i++){const a=i/m*2*PI+(k%2?1:-1)*t*.05;s+=C(cx+cos(a)*r,cy+sin(a)*r,k%3==1?13:6,k%3==1?'none':f,k%3==1?{s:f,w:5}:{})}}return s};
const moonRing=(x,y,r)=>C(x,y,r+34,'#ffe9a833')+C(x,y,r,'#fff0b8',{s:K,w:14})+C(x,y,r-26,'none',{s:'#ffd978',w:8});
const tree=(x,y,s,m=1)=>G(x,y,s,`<g transform="scale(${m} 1)">`+P('M-60 900 C-20 600 -40 300 -90 120 C-40 200 0 220 30 90 C40 240 60 600 90 900Z',{f:'#7a4630'})+[[-210,60,150],[-60,-70,190],[130,0,170],[20,110,140],[290,110,110]].map(([a,b,r])=>C(a,b,r,'#2f8f5c',{s:K,w:14})).join('')+[[-210,60,110],[-60,-70,150],[130,0,130],[20,110,110]].map(([a,b,r])=>C(a,b,r,'#3da86c')).join('')+[[-230,40],[-120,-110],[10,-90],[130,-60],[190,60],[-40,60],[270,110],[-150,110]].map(([a,b])=>C(a,b,27,'#ffb02e',{s:K,w:8})+C(a,b,10,'#fff0b8')).join('')+'</g>');
