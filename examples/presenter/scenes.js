(()=>{
// One independent canvas per scene, 960 x 540 logical pixels. Offline, no network.
'use strict';
const recipes = [
 {
  "id": "TH-025-rise",
  "name": "头后大字",
  "copy": [
   "高级感动效"
  ]
 },
 {
  "id": "TH-025-cover",
  "name": "杂志封面",
  "copy": [
   "STUDIO"
  ]
 },
 {
  "id": "TH-024-deck",
  "name": "卡片环绕",
  "copy": [
   "转写",
   "配乐",
   "剪辑",
   "封面",
   "配音"
  ]
 },
 {
  "id": "TH-037",
  "name": "截图上墙",
  "copy": [
   "能单独提取人声吗？",
   "支持批量导出吗？",
   "哪里能改字幕？",
   "可以保留原画质吗？"
  ]
 },
 {
  "id": "TH-038",
  "name": "身后图表",
  "copy": [
   "本周新增",
   "+328"
  ]
 },
 {
  "id": "TH-039",
  "name": "走进界面",
  "copy": [
   "新建剪辑项目",
   "选择素材"
  ]
 },
 {
  "id": "TH-040",
  "name": "手机样机",
  "copy": [
   "我的剪辑"
  ]
 },
 {
  "id": "TH-041",
  "name": "清单打勾",
  "copy": [
   "录好口播",
   "加上动效",
   "导出成片"
  ]
 },
 {
  "id": "TH-042",
  "name": "标题贴墙",
  "copy": [
   "选题",
   "脚本",
   "画面",
   "录音",
   "灯光",
   "构图",
   "转写",
   "粗剪",
   "包装",
   "校对",
   "导出"
  ]
 },
 {
  "id": "TH-043",
  "name": "手绘描边",
  "copy": []
 },
 {
  "id": "TH-044",
  "name": "剪纸拼贴",
  "copy": []
 },
 {
  "id": "TH-045",
  "name": "一键换景",
  "copy": [
   "素材库",
   "项目文件"
  ]
 },
 {
  "id": "TH-003-flip",
  "name": "总览翻到详情",
  "copy": [
   "剪辑工具箱",
   "智能转写",
   "音频转成文字",
   "按句定位片段"
  ]
 },
 {
  "id": "TH-009-drawer",
  "name": "画面收小与评论区上推",
  "copy": [
   "想看字幕教程"
  ]
 }
];
const W=960,H=540,D=3,pi=Math.PI, tau=2*pi, ink='#18233a',paper='#fffaf0',red='#b72b35';
const clamp=x=>Math.max(0,Math.min(1,x)), mix=(a,b,k)=>a+(b-a)*k;
const progress=(t,a,b)=>clamp((t-a)/(b-a));
function ease(t,a,b){const p=progress(t,a,b);return p*p*(3-2*p)}
function pop(t,a,b){const k=progress(t,a,b)-1;return 1+2.28*k*k*k+1.28*k*k}
function off(t){return 1-ease(t,2.72,3)}
function buffer(w=W,h=H){let el=document.createElement('canvas');el.width=w;el.height=h;return el}
let c, personal=null;
const save=fn=>{c.save();fn();c.restore()};
function at(x,y,r,k,fn){if(k<=0)return;save(()=>{c.translate(x,y);c.rotate(r);c.scale(k,k);fn()})}
function alpha(v,fn){if(v>0)save(()=>{c.globalAlpha*=clamp(v);fn()})}
function shade(b=14,y=6,color='#16294635'){c.shadowBlur=b;c.shadowOffsetY=y;c.shadowColor=color}
function shape(d,fill,stroke,width=1){const p=new Path2D(d);if(fill){c.fillStyle=fill;c.fill(p)}if(stroke){c.lineWidth=width;c.strokeStyle=stroke;c.stroke(p)}}
function box(x,y,w,h,col,r=0,border,sw=1){
 c.beginPath();c.roundRect(x,y,w,h,r);if(col){c.fillStyle=col;c.fill()}if(border){c.strokeStyle=border;c.lineWidth=sw;c.stroke()}
}
function oval(x,y,a,b,col){c.beginPath();c.ellipse(x,y,a,b,0,0,tau);c.fillStyle=col;c.fill()}
function dot(x,y,r,col){oval(x,y,r,r,col)}
function line(x,y,u,v,col,w=2){c.beginPath();c.moveTo(x,y);c.lineTo(u,v);c.strokeStyle=col;c.lineWidth=w;c.stroke()}
const sans='"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans CJK SC",sans-serif';
function text(s,x,y,n,col=ink,weight=650,align='center',max=950,font=sans){
 c.fillStyle=col;c.font=weight+' '+n+'px '+font;c.textAlign=align;c.textBaseline='middle';c.fillText(s,x,y,max)
}
function grad(x,y,u,v,a,b){let g=c.createLinearGradient(x,y,u,v);g.addColorStop(0,a);g.addColorStop(1,b);return g}
function clip(x,y,w,h,r,fn){save(()=>{box(x,y,w,h,null,r);c.clip();fn()})}
function star(x,y,r,col,n=5){let p='';for(let i=0;i<n*2;i++){let a=pi*i/n-pi/2;p+=(i?'L':'M')+(x+Math.cos(a)*r*(i%2?.45:1))+' '+(y+Math.sin(a)*r*(i%2?.45:1))}shape(p+'Z',col)}
function seed(n){let z= Math.sin(128.543*n+7.321)*87235.76;return z-Math.floor(z)}
const memo={};
function layer(key,fn,w=W,h=H){
 if(!memo[key]){let old=c,el=buffer(w,h);c=el.getContext('2d');c.lineJoin=c.lineCap='round';fn();c=old;memo[key]=el}
 return memo[key]
}
function room(){
 c.drawImage(layer('room',()=>{
  box(0,0,W,H,grad(50,0,920,550,'#ddcab2','#af9986'));
  shape('M0 0H430L123 540H0Z','#ffe9c747');shape('M489 0H576L270 540H182Z','#ffe9c73b');
  box(742,251,240,291,'#947867',4);box(744,243,230,9,'#785a4a');
  for(let i=0;i<6;i++)box(779+i*18,160+(i%3)*13,16,85-(i%3)*13,['#9f6250','#f2ddbe','#576371'][i%3],2);
  box(756,272,204,260,'#8c705f');box(729,382,235,12,'#765544');box(806,359,120,22,'#e0c6a1',3);box(817,342,106,16,'#b9a98e',3);
  for(let j=0;j<8;j++){
    let x=75+84*Math.sin(1.6*j),y=298-108*seed(j);
    line(72,402,x,y,'#525f4f',3);at(x,y,.42*j,1,()=>oval(0,0,18,46,j%2?'#6f7760':'#465d50'))
  }
  shape('M16 391H131L112 490H36Z','#d5936f');box(0,470,960,70,'#a97856');
  box(0,0,960,540,'#ffefda24');
 }),0,0)
}
function background(){
 c.drawImage(layer('blur',()=>{c.filter='blur(8px)';c.drawImage(layer('interior',room),-18,-15,996,570)}),0,0)
}
// The foreground is drawn independently from the set. Replace with a transparent
// cutout, or call this function with an aligned matte sequence in production.
function figure(t){
 if(personal){
   let h=444,w=personal.naturalWidth/personal.naturalHeight*h;c.drawImage(personal,-w/2,-110,w,h);return
 }
 const hair='#292332', skin='#f3b088',bg='#245199', light='#ffcc9d';
 const tilt=.025*Math.sin(t*3.2), blink=1-.95*Math.exp(-(((t-1.18)/.055)**2));
 shape('M-93 2 Q-100 -88 -27 -99 Q83 -116 92 -8 Q93 66 120 122 Q145 196 82 211 H-96 Q-135 191 -112 109 Z',hair);
 shape('M-172 350 Q-169 197 -127 172 Q-104 160 -42 145 L40 145 Q135 166 148 199 Q164 228 177 347Z',grad(-90,155,160,330,'#386ac7','#183578'));
 shape('M-34 95L-34 148L-45 153Q-12 210 47 153L34 147L34 98Z',skin);
 shape('M-34 116L-34 143Q12 151 34 128L34 105Z','#cf7360');
 shape('M-48 145Q-6 218 49 145L73 158Q22 234 -75 158Z','#fff0d4');
 line(-116,254,-106,330,bg,5);line(108,258,106,338,bg,5);
 at(0,0,tilt,1,()=>{
  oval(0,-10,93,99,hair);
  for(let i of [-1,1]){oval(78*i,50,16,25,skin);dot(83*i,70,8,'#ffce63')}
  shape('M-76 -15 Q-9 -147 76 -18 L75 54 C69 106 32 129 0 129 C-44 124 -70 90 -75 52Z',grad(0,-20,0,134,'#ffdab1',skin));
  for(let i of [-1,1]){
   oval(i*51,61,14,8,'#ed9078');
   const x=34*i;
   shape('M'+(x-14)+' 12 q16 -9 28 0',null,hair,4);
   oval(x,36,5.4,8.4*blink,hair);
   if(blink>.42)dot(x+1,33,1.6,'white');
   box(x-28,19,55,40,'#e3f2ff12',17,hair,4)
  }
  line(-6,33,6,33,hair,4);
  shape('M0 48L-4 63L3 63',null,'#db8463',3);
  const open=3+9*(1+Math.sin(17*t))*.5;
  shape('M-17 83 Q0 88 17 81 Q2 '+(87+open*2)+' -17 83Z','#8e3d40','#8e3d40',2);
  shape('M-91 31Q-110 -102 -12 -107Q97 -115 91 30Q63 3 33 -46Q-8 -4 -67 -10L-76 36Z',hair);
  shape('M-72 -45Q-49 -87 -2 -83M-49 -40Q-31 -63 -8 -67',null,'#443649',6);
  at(65,-47,.57,1,()=>{box(-13,-6,32,8,'#ff7952',4);box(-12,6,29,6,light,3)})
 });
 at(33,188,-.35,1,()=>{box(-5,-2,11,24,ink,5);dot(0,-5,12,'#16233d');dot(-3,-8,4,'#3c4662')})
}
function person(t,x=480,y=246,k=1,edge=0){
 let el=buffer(480,520),old=c;c=el.getContext('2d');c.lineJoin=c.lineCap='round';c.translate(240,134);figure(t);c=old;
 at(x,y+1.7*Math.sin(4*t),0,k,()=>{
  if(edge){
   let mask=buffer(480,520),m=mask.getContext('2d');m.drawImage(el,0,0);m.globalCompositeOperation='source-in';m.fillStyle=paper;m.fillRect(0,0,480,520);
   for(let i=0;i<22;i++){let a=i*tau/22,r=edge+seed(i+Math.floor(t*8))*(edge>6?3:1.7);c.drawImage(mask,-240+r*Math.cos(a),-134+r*Math.sin(a))}
  }
  c.drawImage(el,-240,-134)
 })
}
function landscape(i,x,y,w,h){
 const colors=[['#ffcab3','#fef2aa','#af5551','#6c3444'],['#a9d6ed','#ffedc4','#54789e','#253d6b'],['#e9dbb9','#ed6e49','#648879','#183e43'],['#cab9e1','#ffce7f','#98638c','#483456']][i%4];
 clip(x,y,w,h,4,()=>{c.translate(x,y);c.scale(w/160,h/100);box(0,0,160,100,colors[0]);dot(47+18*(i%4),36,20,colors[1]);
 shape('M0 68L44 27L83 60L122 35L171 73V109H0Z',colors[2]);shape('M0 72 Q50 55 84 76 T166 53V102H0Z',colors[3])})
}
function win(x,y,w,h,color='#fff'){
 save(()=>{shade(18,6);box(x,y,w,h,color,16)});
 for(let i=0;i<3;i++)dot(x+19+i*13,y+17,4,['#ff786a','#faca63','#71bdad'][i])
}
function head(t,copy,cover){
 background();
 const p=cover?pop(t,.14,.66):ease(t,.24,.54);
 const x=480,y=cover?mix(-100,110,p):mix(176,105,p);
 alpha(off(t)*(cover?1:p),()=>at(x,y,0,1,()=>{
   const s=copy[0],type=cover?'bold 127px Georgia,"Times New Roman",serif':'900 128px '+sans;
   c.font=type;c.textAlign='center';c.textBaseline='middle';c.scale(Math.min(1.65,744/c.measureText(s).width),cover?1.4:1);
   save(()=>{shade(cover?18:12,1,cover?'#ae151b':'#fffbee');c.strokeStyle=cover?'#A60716':'#fff7e9';c.lineWidth=cover?7:11;c.strokeText(s,0,0)});
   c.fillStyle=cover?'#fffdf6':'#a10710';c.fillText(s,0,0);
 }));
 person(t,480,273,1.24)
}
function orbit(t,a){
 background();
 const arr=a.map((s,i)=>{let ang=t*.89+i*tau/a.length+.41;return {s,i,ang,z:Math.sin(ang)}}).sort((u,v)=>u.z-v.z);
 function card({i,z,s,ang}){
  const u=ease(t,.02+i*.025,.32+i*.025)*off(t);
  const x=480+Math.cos(ang)*357, y=301+z*147;
  alpha(u,()=>at(x,y+22*(1-u),.14*Math.cos(ang),(.89+.19*z)*(.9+.1*u),()=>{
   c.scale(.83+.17*Math.abs(z),1);
   save(()=>{shade();box(-65,-78,130,156,['#204249','#faeee0','#9b2630','#203864','#9e3b2a'][i%5],9,'#fff7e5',2)});
   const col=i%5===1?'#204249':'#fff7e5';
   for(let j=0;j<8;j++){at(0,-18,j*pi/4,1,()=>{box(-3,-38,6,20,j%2?col:'#f1bd66',4)})}
   dot(0,-18,9,col);text(s,0,44,24,col,700,'center',114)
  }))
 }
 arr.filter(o=>o.z<0).forEach(card);person(t,480,248,1.02);arr.filter(o=>o.z>=0).forEach(card)
}
function wall(t,a){
 background();
 const pos=[[222,67,-.046],[704,68,.034],[200,153,.03],[748,152,-.045],[122,320,-.13],[805,296,.08],[706,416,-.07]];
 pos.forEach(([x,y,r],i)=>{
  let q=pop(t,.09+i*.105,.37+i*.105);
  alpha(q*off(t),()=>at(x,y,r*q,.82+.18*q,()=>{
   const w=i<4?355:134,h=i<4?69:155;
   save(()=>{shade(10,5);box(-w/2,-h/2,w,h,'#fffdf9',7)});
   if(i<4){
    dot(-145,0,17,['#b0ae9b','#b7cddd','#d39674','#ccafba'][i]);
    box(-112,-21,60,7,'#ddd6cc',5);text(a[i],-112,9,20,ink,560,'left',262)
   }else{
    landscape(i-3,-58,-68,116,99);box(-56,40,88,7,'#abadb9',3);box(-56,54,53,5,'#d9d5cf',3);dot(50,50,6,red)
   }
   box(-36,-h/2-6,72,14,'#f2e1bdab',1)
  }))
 });
 person(t,475,277,1.09)
}
function chart(t,a){
 background();
 alpha(ease(t,.05,.29)*off(t),()=>{
  box(79,44,802,334,'#062940ec',20);
  for(let i=0;i<=10;i++)line(116+i*72,75,116+i*72,341,'#afc6df3f',1);
  for(let i=0;i<=5;i++)line(116,75+i*53,836,75+i*53,'#afc6df57',1);
  text(a[0],118,108,28,'#f8f7f0',620,'left',280);
  const points=[[116,313],[192,284],[266,297],[343,230],[430,213],[530,219],[623,194],[696,152],[743,162],[836,96]];
  const k=progress(t,.34,1.92)*(points.length-1),j=Math.min(Math.floor(k),points.length-2);
  const end=points[j].map((v,l)=>mix(v,points[j+1][l],k-j));
  const path=points.slice(0,j+1).concat([end]);
  let d='M'+path.map(arr=>arr.join(' ')).join('L');
  shape(d+'L'+end[0]+' 342L116 342Z',grad(0,99,0,335,'#fd44445e','#ff625711'));
  save(()=>{shade(13,0,'#ff6258');shape(d,null,'#ff5350',5);shape(d,null,'#fff2ca',1.4);path.forEach(([x,y])=>dot(x,y,4,paper));dot(...end,7,'white')});
  at(753,79,0,pop(t,1.92,2.23),()=>{box(-57,-20,114,40,red,8);text(a[1],0,1,25,paper,700,'center',103)})
 });
 person(t,456,260,1.06)
}
function desktop(t,a){
 background();
 const p=ease(t,.1,.49);save(()=>{
  c.translate(0,-540*(1-p));
  box(0,0,W,H,'#f6f4ee');box(0,0,W,39,'#e7e4df');
  ['#dc6547','#f1bd55','#67b0a0'].forEach((col,i)=>dot(23+18*i,20,5,col));
  text(a[0],480,91,32,ink,700,'center',700);
  save(()=>{shade(24,9,'#22223313');box(110,131,740,199,'white',18,'#dad8d3')});
  for(let i=0;i<5;i++){
   const q=pop(t,.63+i*.2,.92+i*.2);
   if(q>0)at(197+i*141,193+14*(1-q),0,q,()=>{landscape(1+i,-64,-41,128,83)})
  }
  box(146,263,128,42,'#eeeae4',21);text(a[1],210,284,19,ink,580,'center',110);
  dot(796,283,22,ink);shape('M796 294V272M787 281L796 272L805 281',null,paper,3)
 });
 person(t,480,366,.96)
}
function phone(t,a){
 background();
 let q=pop(t,.08,.58),pos=mix(1125,680,q);
 at(pos,267,.088+.013*Math.sin(t*3),1,()=>{
  save(()=>{shade(21,12,'#14223876');box(-122,-231,244,462,'#0c111c',32,'#62606c',4)});
  clip(-113,-222,226,444,24,()=>{
   box(-113,-222,226,444,'#151821');box(-37,-213,74,15,'#050608',10);text(a[0],0,-171,19,paper,620,'center',193);
   const p=ease(t,.63,2.56);
   clip(-106,-145,212,153,4,()=>{c.translate(-p*52,0);landscape(1,-106,-145,270,153)});
   shape('M-7 27L-7 41L7 34Z',paper);
   for(let j=-1;j<6;j++)landscape((j+5)%4,-66+j*61-118*p,64,59,41);
   box(-160,111,330,10,'#de543f',2);
   for(let j=0;j<73;j++){let h=4+seed(j)*21;line(-119+j*5-118*p,143-h/2,-119+j*5-118*p,143+h/2,'#77bef5',2)}
   line(0,54,0,167,'#fffafa',2);dot(0,54,3.5,paper);
   for(let j=0;j<5;j++)box(-90+j*41,179,14,14,j===2?'#f45653':'#8994ab',4);
   box(-42,207,84,4,paper,4)
  })
 });
 person(t,305-13*q,224,1.14)
}
function checklist(t,a){
 background();alpha(ease(t,.03,.21)*off(t),()=>{
  const beats=[.52,1.14,1.76],done=beats.filter(x=>t>=x).length;
  box(222,30,516,227,'#1e2026ed',20);
  const len=beats.reduce((x,b)=>x+ease(t,b,b+.24),0)*134;
  box(252,63,402,5,'#bbb6ae',3);if(len)box(252,63,len,5,'#fe453b',3);
  text(done+'/3',696,65,20,'#fff8e9');
  a.forEach((s,i)=>{
   let y=106+49*i,k=pop(t,beats[i],beats[i]+.22);
   dot(269,y,14,'#eee8df');dot(269,y,12,'#29292e');
   at(269,y,0,k,()=>{dot(0,0,15,'#dd2634');shape('M-7 0L-2 6L8 -6',null,'white',3)});
   text(s,303,y,26,k?'#fffef9':'#e4e2dc',k?700:500,'left',390)
  })
 });
 person(t,519,327,.87)
}
function notes(t,a){
 background();
 const pos=[[185,83],[331,82],[481,86],[630,83],[775,85],[185,197],[328,201],[637,199],[778,202],[184,312],[778,316]];
 pos.forEach(([x,y],i)=>{
  let k=pop(t,.13+.107*i,.38+.107*i);
  alpha(k*off(t),()=>at(x,y-12*(1-k),(seed(11+i)-.5)*.16,.74+.26*k,()=>{
   save(()=>{shade(10,6);box(-65,-51,130,102,['#fffbee','#ffe6b8','#c9ddf2','#e7ebd7'][i%4],2)});
   shape('M46 51L65 33V51Z','#9986712b');text(a[i],0,4,27,i%4===1?red:ink,700,'center',116)
  }))
 });
 person(t,480,277,1.07)
}
function doodle(t){
 background();person(t,480,280,1.13,4*ease(t,.04,.30));
 const strokes=[
 ['M403 139L390 80L439 110L478 55L521 110L563 73L552 140Z',.24,paper],
 ['M241 181C190 141 168 94 204 82Q226 71 243 97Q276 53 296 95C316 132 263 152 241 181Z',.47,'#bd2330'],
 ['M681 91H823V169H754L714 200L720 169H681Z',.59,paper],
 ['M800 242L815 276L848 276L824 297L836 334L800 312L772 330L782 298L754 276L787 276Z',.78,paper],
 ['M232 254L243 316M268 248L274 306',.95,'#bd2330']
 ];
 strokes.forEach(([s,start,col],i)=>{
  let p=ease(t,start,start+.44);if(p>0)save(()=>{
   const j=Math.floor(t*7)+i;c.translate(2*seed(j)-1,2*seed(2*j)-1);
   c.setLineDash([p*[572,424,538,470,160][i],2500]);shape(s,null,col,4)
  })
 });
 for(let i=0;i<3;i++)dot(724+i*25,129,5*ease(t,1.04+i*.09,1.13+i*.09),paper);
 dot(246,334,5*ease(t,1.29,1.4),'#bd2330');dot(277,325,5*ease(t,1.34,1.45),'#bd2330');
 for(let i=0;i<4;i++)at([116,329,649,900][i],[202,64,272,103][i],0,ease(t,1.2,1.6)*(.8+.24*Math.sin(7*t+i)),()=>star(0,0,10,paper,4))
}
function torn(x,y,col){
 let d='M0 575L0 '+y;
 for(let i=0;i<=196;i++)d+='L'+5*i+' '+(y+5*seed(i+x)+5*Math.sin(i*.079));
 shape(d+'L980 575Z',col)
}
function patch(t){
 c.drawImage(layer('kraft',()=>{
  box(0,0,W,H,'#c69a6d');
  for(let i=0;i<28000;i++)box(W*seed(3*i),H*seed(i*17),seed(i)*5,.8,i%2?'#e6dfbf61':'#6e473732')
 }),0,0);
 const sea=layer('paper',()=>{
  box(0,0,W,H,grad(0,0,0,H,'#102442','#184871'));
  for(let i=0;i<18500;i++)box(W*seed(i*5),H*seed(i*13),seed(i)*4,1,'#ffffff14');
  for(let i=0;i<60;i++)dot(955*seed(i),312*seed(i+150),.8+1.5*seed(i*9),paper)
 });
 c.drawImage(sea,0,-H+H*ease(t,.06,.52)+16);
 at(134,110,-.15,pop(t,.37,.71),()=>{
  box(-62,-48,124,96,paper);landscape(2,-55,-42,110,84);box(-24,-54,49,16,'#efd5abaf')
 });
 at(793,114,0,pop(t,.26,.65),()=>{
  dot(0,0,46,'#f3dcb2');clip(-45,-45,90,90,45,()=>{for(let j=0;j<10;j++)line(-48,-26+6*j,40,-26+6*j,'#a1826136',2)})
 });
 for(let i=0;i<10;i++)at(44+89*i,40+125*seed(i*11),.16*i,pop(t,.38+.042*i,.64+.042*i),()=>star(0,0,8+10*seed(i),i%3?paper:'#efb95c'));
 for(let j=0;j<10;j++){
  const q=pop(t,.7+j*.055,1.07+j*.055);
  at(40+j*98,565-156*q-j%3*24,0,1,()=>{
   box(-48,-66,95,231,['#b75042','#20545c','#93403c','#437679'][j%4]);
   shape('M-55 -66L0 -126L55 -66Z','#f4efe2');shape('M-46 -66L0 -113L46 -66Z','#28364c');
   for(let i=0;i<6;i++)box(-30+(i%3)*24,-43+42*Math.floor(i/3),14,22,i%3===1?'#ffe1a9':'#fff3d8')
  })
 }
 torn(4,561-109*ease(t,1.1,1.58),'#c7e4f2');torn(11,575-92*ease(t,1.36,1.82),paper);
 person(t,474,268,1.09,9)
}
function swap(t,a){
 background();
 let k=ease(t,.58,1.22);
 save(()=>{
  let x=-36+1040*k;
  box(0,0,Math.max(0,x),H);c.clip();
  box(0,0,W,H,'#e9e5df');win(75,61,810,376);
  box(76,99,154,321,'#f4f5f8',6);text(a[0],148,129,19,ink,700,'center',140);
  for(let i=0;i<5;i++)box(96,160+i*39,107-i%2*36,9,'#ccd2dd',3);
  text(a[1],265,129,23,ink,650,'left',550);
  for(let i=0;i<8;i++)landscape(i+(i>3?1:0),264+i%4*148,169+117*Math.floor(i/4),132,88);
 });
 if(k>0&&k<1)box(-69+1040*k,0,74,H,grad(-69+1040*k,0,5+1040*k,0,'#fff0','#fff9'));
 person(t,485,252,1.15)
}
function flip(t,a){
 box(0,0,W,H,'#e5dfd2');
 let turn=ease(t,1.34,1.81),kx=Math.abs(Math.cos(pi*turn));
 save(()=>{
  c.translate(480,154);c.scale(kx,1);
  win(-325,-127,650,253);text(a[0],0,-106,18);
  if(turn<.5){
   for(let i=0;i<12;i++){
    const x=-303+(i%6)*103,y=-80+96*Math.floor(i/6);
    box(x,y,92,81,'#edf0f5',6);
    alpha(ease(t,.09+.066*i,.22+.066*i),()=>landscape(i+(i>5?1:0),x,y,92,81));
    if(!i&&t>1.01)box(x-3,y-3,98,87,null,7,red,4)
   }
  }else{
   landscape(0,-297,-73,242,161);
   text(a[1],-21,-39,35,red,760,'left',299);
   text(a[2],-20,14,24,ink,580,'left',298);text(a[3],-20,58,24,ink,580,'left',298)
  }
 });
 person(t,480,367,.81)
}
function drawer(t,a){
 box(0,0,W,H,'#151823');
 const k=ease(t,.15,.66);
 save(()=>{c.translate(W*k*.26,0);c.scale(1-k*.52,1-k*.52);background();person(t,480,230,1.17)});
 save(()=>{
  c.translate(0,540-282*k);box(0,0,960,316,'#fffefa',24);
  box(451,11,58,5,'#dcd9d7',3);text('评论',480,46,22);
  const sent=t>=1.93;
  box(118,189,610,64,'#f1f0ef',32);
  if(!sent)text(a[0].slice(0,Math.floor(a[0].length*ease(t,.77,1.58))),148,222,24,ink,560,'left',546);
  box(748,190,107,62,red,33);text('发送',801,222,23,'#fff');
  if(sent)alpha(ease(t,1.93,2.14),()=>{
   dot(182,104,26,'#d9b891');text(a[0],237,104,26,ink,580,'left',500);text('已发布',771,104,19,'#697284');
   at(682,101,0,pop(t,2.29,2.58),()=>shape('M0 16C-35 -6 -13 -23 0 -10C12 -23 35 -6 0 16Z',red))
  })
 })
}
const scenes=[(t,a)=>head(t,a,false),(t,a)=>head(t,a,true),orbit,wall,chart,desktop,phone,checklist,notes,doodle,patch,swap,flip,drawer];
function draw(canvas,id,t,copy){
 let i=recipes.findIndex(item=>item.id===id);if(i<0)throw Error(id);
 c=canvas.getContext('2d');c.save();c.lineCap=c.lineJoin='round';c.scale(canvas.width/W,canvas.height/H);
 scenes[i](t,copy||recipes[i].copy);c.restore();
}
window.motion={draw,recipes,seconds:D,setSubject:img=>personal=img};


})();
