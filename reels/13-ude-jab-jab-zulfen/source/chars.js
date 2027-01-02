const K='#1d1a1e';
const P=(d,o={})=>`<path d="${d}" fill="${o.f||'none'}" stroke="${o.s===undefined?K:o.s}" stroke-width="${o.w||15}" stroke-linecap="round" stroke-linejoin="round" ${o.x||''}/>`;
const C=(x,y,r,f=K,o={})=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${o.ry||r}" fill="${f}" stroke="${o.s||'none'}" stroke-width="${o.w||12}"/>`;
const G=(x,y,s,t,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${t}</g>`;
const heart=(f='#ff6f86',w=15)=>P('M0 95 C-60 50 -112 8 -104 -44 C-96 -96 -28 -98 0 -42 C28 -98 96 -96 104 -44 C112 8 60 50 0 95Z',{f,w});
function eye(x,y,k,flip=1){
 if(k=='wink')k=flip>0?'big':'happy';
 if(k=='dot')return C(x,y,15,K,{ry:19})+C(x-4,y-7,5,'#fff');
 if(k=='big')return C(x,y,38,K,{ry:44})+C(x-11,y-15,13,'#fff')+C(x+12,y+14,7,'#fff');
 if(k=='heart')return G(x,y,.42,heart('#ff4d6d',20));
 if(k=='shut')return P(`M${x-24} ${y-4} Q${x} ${y+20} ${x+24} ${y-4}`,{w:11});
 if(k=='happy')return P(`M${x-24} ${y+10} Q${x} ${y-22} ${x+24} ${y+10}`,{w:11});
 if(k=='squeeze')return P(flip>0?`M${x-20} ${y-18} L${x+16} ${y} L${x-20} ${y+18}`:`M${x+20} ${y-18} L${x-16} ${y} L${x+20} ${y+18}`,{w:11});
 return C(x,y,15)}
const lash=(x,y,d)=>P(`M${x+d*22} ${y-14} l${d*18} -12 M${x+d*26} ${y} l${d*20} -2`,{w:8});
const blush=(x,y)=>C(x,y,34,'#ffb3c4',{ry:20});
function mouth(y,k){ if(k=='w')return P(`M-26 ${y} Q-13 ${y+20} 0 ${y} Q13 ${y+20} 26 ${y}`,{w:10});
 if(k=='open')return P(`M-38 ${y} Q0 ${y+10} 38 ${y} Q34 ${y+66} 0 ${y+66} Q-34 ${y+66} -38 ${y}Z`,{f:'#ff8fa6',w:11});
 if(k=='o')return C(0,y+18,17,'#ff8fa6',{ry:22,s:K,w:10}); if(k=='wob')return P(`M-34 ${y+8} q9 -16 17 0 t17 0 t17 0 t17 0`,{w:10});
 if(k=='whistle')return C(0,y+14,12,'#fff',{s:K,w:10}); return P(`M-22 ${y} Q0 ${y+20} 22 ${y}`,{w:10})}
// she: a little village goat. head centred on 0,0
function sheHead(o={}){const e=o.e||'dot';
 return P('M-150 -70 C-190 -215 175 -230 158 -60 C178 40 186 110 150 176 C80 236 -80 236 -150 176 C-186 110 -178 40 -150 -70Z',{f:o.d||'#ff8fb1'})
 +P('M-72 -128 C-96 -190 -84 -218 -58 -232 C-50 -200 -38 -170 -26 -140Z',{f:'#f4d9a6',w:13})+P('M72 -128 C96 -190 84 -218 58 -232 C50 -200 38 -170 26 -140Z',{f:'#f4d9a6',w:13})
 +P('M-118 -36 C-190 -50 -248 -10 -250 42 C-205 62 -150 40 -116 8Z',{f:'#fff'})+P('M118 -36 C190 -50 248 -10 250 42 C205 62 150 40 116 8Z',{f:'#fff'})
 +P('M-215 24 q40 4 76 -22 M215 24 q-40 4 -76 -22',{s:'#ffb3c4',w:16})
 +P('M0 -142 C90 -144 138 -84 132 0 C128 78 78 132 0 132 C-78 132 -128 78 -132 0 C-138 -84 -90 -144 0 -142Z',{f:'#fff'})
 +P('M-18 -140 q-22 34 4 50 M8 -142 q-10 30 14 44',{w:11})+C(0,-62,13,'#e0203c')
 +blush(-84,42)+blush(84,42)+eye(-54,2,e,1)+eye(54,2,e,-1)+(e=='dot'||e=='big'?lash(-60,-4-(e=='big'?22:0),-1)+lash(60,-4-(e=='big'?22:0),1):'')
 +P('M-12 40 L12 40 L0 52Z',{f:K,w:8})+mouth(62,o.m||'w')}
function sheBody(o={}){return P('M-74 120 C-112 190 -124 262 -132 318 C-60 344 60 344 132 318 C124 262 112 190 74 120Z',{f:'#38b6a0'})
 +P('M-128 292 C-60 316 60 316 128 292',{s:'#ffd23e',w:17})+legs(52,336,o.p)+C(0,150,20,'#ffd23e',{s:K,w:10})}
const PAGDI=P('M-150 -56 C-176 -150 -90 -206 4 -202 C104 -204 176 -146 150 -56 C96 -92 -96 -92 -150 -56Z',{f:'#ff9a2e'})
 +P('M-140 -92 C-70 -160 60 -170 132 -116 M-96 -160 C-20 -190 70 -140 148 -76 M-60 -84 C-10 -130 60 -150 110 -168',{w:10})
 +P('M30 -196 C34 -262 84 -282 110 -262 C104 -224 74 -200 50 -190Z',{f:'#ffd23e',w:12});
// he: a street pup in a pagdi
function heHead(o={}){const e=o.e||'dot';
 return P('M0 -120 C100 -124 152 -66 146 14 C142 92 84 134 0 134 C-84 134 -142 92 -146 14 C-152 -66 -100 -124 0 -120Z',{f:'#fff'})
 +P('M30 -44 C62 -70 112 -50 114 0 C112 44 60 56 36 30 C16 8 14 -28 30 -44Z',{f:'#e8b27a',s:'none'})
 +P('M-126 -52 C-190 -60 -214 20 -178 92 C-138 86 -122 30 -122 -6Z',{f:'#b9783f'})+P('M126 -52 C190 -60 214 20 178 92 C138 86 122 30 122 -6Z',{f:'#b9783f'})
 +(o.bare?'':PAGDI)
 +blush(-90,56)+blush(90,56)+eye(-54,8,e,1)+eye(54,8,e,-1)+C(0,44,20,K,{ry:15})+mouth(62,o.m||'w')}
function heBody(o={}){return P('M-78 122 C-98 190 -100 250 -92 306 C-40 326 40 326 92 306 C100 250 98 190 78 122Z',{f:'#4f7be0'})+P('M0 130 L0 314',{w:9})
 +P('M-60 128 C-30 160 30 160 60 128 L40 206 L12 156Z',{f:'#e0203c',w:12})+legs(46,318,o.p)}
const arm=(d,f='#fff')=>P(d,{w:48})+P(d,{w:22,s:f});
function bg(c1,c2,cx=540,cy=1000,T=0){let t=`<rect x="-200" y="-200" width="1480" height="2320" fill="${c1}"/>`;for(let i=0;i<12;i++){const r=(i+T%1)*130+20;let d='';for(let a=0;a<=48;a++){const h=a/48*6.2832,q=r+Math.sin(h*8+(i-Math.floor(T))*1.7)*r*.035;d+=(a?'L':'M')+(cx+Math.cos(h)*q).toFixed(0)+' '+(cy+Math.sin(h)*q).toFixed(0)}t+=P(d,{s:c2,w:Math.min(44,r*.3)})}return t}
function moon(x,y,s,e='dot',m='w'){return G(x,y,s,P('M0 -170 C100 -170 170 -96 170 0 C170 96 96 170 0 170 C-96 170 -170 96 -170 0 C-170 -96 -100 -170 0 -170Z',{f:'#ffe27a'})+C(96,-84,22,'#f2c84f')+C(-104,92,16,'#f2c84f')+blush(-88,40)+blush(88,40)+eye(-52,-6,e,1)+eye(52,-6,e,-1)+mouth(44,m))}

function legs(x,y,p){if(p===undefined)return P(`M${-x} ${y} l-4 42 M${x} ${y} l4 42`,{w:17});const a=Math.max(0,Math.sin(p))*26,b=Math.max(0,-Math.sin(p))*26,c=Math.cos(p)*16;return P(`M${-x} ${y-6} l${c} ${46-a} l16 0 M${x} ${y-6} l${-c} ${46-b} l16 0`,{w:17})}
const arm=(d,f='#fff')=>P(d,{w:48})+P(d,{w:22,s:f});
const hand=(sd,x,y,f)=>{const sx=sd*78,sy=186,mx=(sx+x)/2+sd*34,my=(sy+y)/2+26;return arm(`M${sx} ${sy} Q${mx.toFixed(0)} ${my.toFixed(0)} ${x.toFixed(0)} ${y.toFixed(0)}`,f)};
function she(x,y,s,o={}){return G(x,y,s,G(0,0,1,sheBody(o))+G(0,110,1,G(0,-110,1,sheHead(o)),o.t||0)+(o.l?hand(-1,...o.l):hand(-1,-128,262))+(o.r?hand(1,...o.r):hand(1,128,262)),o.rot||0)}
function he(x,y,s,o={}){return G(x,y,s,heBody(o)+G(0,110,1,G(0,-110,1,heHead(o)),o.t||0)+(o.l?hand(-1,...o.l):hand(-1,-128,262))+(o.r?hand(1,...o.r):hand(1,128,262)),o.rot||0)}
