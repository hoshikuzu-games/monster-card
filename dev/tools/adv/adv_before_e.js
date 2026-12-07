// ══ ほしくず冒険記: オープンワールド・アクションアドベンチャー（three.js r150）══
// 保存: stats.adv。入口は バトル画面の advbanner → ADV.open()
(()=>{
const T=window.THREE;if(!T){window.ADV={open(){const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:99999;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;background:#0b1030;color:#fff;font-size:16px';d.innerHTML='<b>冒険記を読み込めませんでした</b><small>ページを再読み込みしてください</small><button type="button" style="padding:10px 24px;border-radius:12px">もどる</button>';d.querySelector('button').onclick=()=>d.remove();document.body.append(d)},close(){}};return}
const SZ=480,HALF=240,SEG=200,CELL=SZ/SEG,N=SEG+1;
const VIL={x:-135,z:135,r:24},SUM={x:0,z:0,r:14};
const SHR=[
 {n:'花畑の祠',x:-172,z:28,lv:5,bt:'slime',bn:'大スライム・プルル',col:0x7dff9a,el:'wood'},
 {n:'深緑の祠',x:165,z:150,lv:10,bt:'wolf',bn:'森狼の王ガルム',col:0xb57bff,el:'dark'},
 {n:'砂塵の祠',x:165,z:-160,lv:15,bt:'crab',bn:'砂塵の甲殻王',col:0xff9a3d,el:'fire'},
 {n:'氷晶の祠',x:-160,z:-165,lv:20,bt:'golem',bn:'氷晶の巨像',col:0x7fd8ff,el:'water'}];
const FINAL={lv:26,bn:'星喰らい'};
const BIO=['草原','森','砂漠','雪原','星見の山'],BLV=[[1,4],[5,9],[10,14],[15,19],[19,24]];
const SPAWN=[['slime','slime','wolf'],['wolf','wolf','slime'],['crab','crab','slime'],['golem','wolf','golem'],['golem','wisp','wolf']];
const MAGIC={fire:['フレイムボール','🔥'],water:['アクアウェーブ','💧'],wood:['いやしの森','🌿'],light:['スターレイン','🌟'],dark:['シャドウオーブ','🌙']};
const ss=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)},cl=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t;
function hash(i,j){let h=Math.imul(i,374761393)+Math.imul(j,668265263)|0;h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296}
function vn(x,y){const i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),a=hash(i,j),b=hash(i+1,j),c=hash(i,j+1),d=hash(i+1,j+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
function fbm(x,y){let s=0,a=.5,f=1;for(let k=0;k<4;k++){s+=a*vn(x*f,y*f);f*=2;a*=.5}return s/.9375}
function rng(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const warp=(x,z)=>[x+(fbm(x*.008+11,z*.008+3)-.5)*80,z+(fbm(x*.008-5,z*.008+17)-.5)*80];
function bio(x,z){if(Math.hypot(x,z)<60)return 4;const[nx,nz]=warp(x,z);return nx<0?(nz>0?0:3):(nz>0?1:2)}
function rawH(x,z){const[nx,nz]=warp(x,z),sn=ss(-40,40,-nx)*ss(-40,40,-nz),de=ss(-40,40,nx)*ss(-40,40,-nz);
 let h=(fbm(x*.010,z*.010)-.45)*22+(fbm(x*.045+5,z*.045)-.5)*3;h=h*(1-de*.7)+de*(2.6+Math.sin(x*.06+z*.025)*1.6);h+=sn*8;
 const d=Math.hypot(x,z);h+=46*Math.exp(-d*d/(2*36*36));const r=Math.max(Math.abs(x),Math.abs(z));if(r>192)h+=((r-192)/48)**2*55;return h}
const PADS=[{x:VIL.x,z:VIL.z,r:VIL.r,lo:2.2},...SHR.map(s=>({x:s.x,z:s.z,r:13,lo:1.5})),{x:0,z:0,r:SUM.r}];
for(const p of PADS)p.y=Math.max(p.lo??-99,rawH(p.x,p.z));
function H(x,z){let h=rawH(x,z);for(const p of PADS){const d=Math.hypot(x-p.x,z-p.z);if(d<p.r+14){const t=ss(0,1,(d-p.r)/14);h=p.y+(h-p.y)*t}}return h}
const HG=new Float32Array(N*N);for(let j=0;j<N;j++)for(let i=0;i<N;i++)HG[j*N+i]=H(-HALF+i*CELL,-HALF+j*CELL);
function gh(x,z){const fx0=(x+HALF)/CELL,fz0=(z+HALF)/CELL,i=cl(Math.floor(fx0),0,SEG-1),j=cl(Math.floor(fz0),0,SEG-1),fx=cl(fx0-i,0,1),fz=cl(fz0-j,0,1);
 const a=HG[j*N+i],b=HG[j*N+i+1],c=HG[(j+1)*N+i],d=HG[(j+1)*N+i+1];return fx+fz<=1?a+(b-a)*fx+(c-a)*fz:d+(c-d)*(1-fx)+(b-d)*(1-fz)}
const nearPad=(x,z,m)=>PADS.some(p=>Math.hypot(x-p.x,z-p.z)<p.r+m);
// ── 色 ──
const BC=[[0x7aa24a,0x5c8a36],[0x45702e,0x33561f],[0xd8bc8a,0xbf9c6c],[0xeef2f6,0xcdd6df],[0x7f8470,0x60654f]];
function tcol(x,z,h,sl,c){const b=bio(x,z),n=fbm(x*.08,z*.08);let col=BC[b];c.setHex(col[0]).lerp(new T.Color(col[1]),n);if(b<2)c.lerp(new T.Color(b?0x4a5a2a:0x9a9a52),cl((fbm(x*.02+7,z*.02)-.45)*1.6,0,.45));
 if(b!==2&&h<.5)c.setHex(h<-.3?0x5d7f5c:0xdcc994);if(sl>.85&&b!==2)c.lerp(new T.Color(b===3?0xb9c4cf:0x7d7568),cl((sl-.85)*2,0,.85));
 if(h>30)c.lerp(new T.Color(0xf3f6fa),ss(30,40,h));const p=Math.hypot(x-VIL.x,z-VIL.z);if(p<VIL.r-3&&(Math.abs(x-VIL.x)<2.2||Math.abs(z-VIL.z)<2.2))c.setHex(0x9a8060);return c}
// ── 状態 ──
let root=null,R=null,scene,cam,clock,raf=0,run=false,A=null,P=null,world=null,ui={},keys={},joy={x:0,y:0,id:null},camYaw=Math.PI*.75,camPitch=.5,camDist=11.5,camShake=0,hitStop=0,tod=.3,talkQ=null,paused=false,saveT=0,warnT=0,deadT=0,audio=null;
const ens=[],projs=[],fx=[],teles=[],dnums=[],labels=[];let colGrid=new Map();
const today=()=>{const d=new Date();return d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate()};
function ownedCards(){return Object.keys(own).map(Number).filter(i=>own[i]>0&&C[i]&&C[i][3]>0).sort((a,b)=>cpow(b)-cpow(a))}
function card(){const l=ownedCards();return own[A.card]>0&&C[A.card]?A.card:l[0]??0}
const elOf=i=>{try{return elemOf(i)}catch{return 'light'}};
function initSave(){A=stats.adv&&typeof stats.adv==='object'?stats.adv:{};A.lv??=1;A.xp??=0;A.q??=0;A.sh??=[0,0,0,0];A.ch??=[];A.pot??=3;A.kills??=0;A.clear??=0;A.pos??=null;A.qual??=1.5;A.bt??=null;A.card??=ownedCards()[0];if(A.tod!=null)tod=A.tod;stats.adv=A}
function save(){if(!A)return;if(P)A.pos=[+P.x.toFixed(1),+P.z.toFixed(1)];A.tod=+tod.toFixed(3);stats.adv=A;try{saveStats()}catch{}}
const frags=()=>A.sh.reduce((a,b)=>a+(b?1:0),0);
const pAtk=()=>14+A.lv*5+Math.min(40,cpow(card())*.2),pHp=()=>120+A.lv*16+Math.min(80,cpow(card())*.4),need=l=>Math.floor(30*l**1.45);
function givePt(v){stats.pt=(stats.pt||0)+v;try{count('adv',1)}catch{}}
// ── 音（小さな合成音）──
function snd(k){try{if(typeof muted!=='undefined'&&muted)return;audio??=new (window.AudioContext||window.webkitAudioContext)();const a=audio,t=a.currentTime,g=a.createGain();g.connect(a.destination);
 const osc=(type,f1,f2,d,v)=>{const o=a.createOscillator();o.type=type;o.frequency.setValueAtTime(f1,t);o.frequency.exponentialRampToValueAtTime(f2,t+d);const gg=a.createGain();gg.gain.setValueAtTime(v,t);gg.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(gg);gg.connect(g);o.start(t);o.stop(t+d)};
 const noise=(d,v,f)=>{const b=a.createBuffer(1,a.sampleRate*d|0,a.sampleRate),ch=b.getChannelData(0);for(let i=0;i<ch.length;i++)ch[i]=(Math.random()*2-1)*(1-i/ch.length);const s=a.createBufferSource();s.buffer=b;const fl=a.createBiquadFilter();fl.type='bandpass';fl.frequency.value=f;const gg=a.createGain();gg.gain.value=v;s.connect(fl);fl.connect(gg);gg.connect(g);s.start(t)};
 if(k==='swing')noise(.14,.5,2400);else if(k==='hit'){noise(.1,.7,900);osc('square',180,60,.12,.12)}else if(k==='hurt')osc('sawtooth',220,80,.25,.15);
 else if(k==='mag'){osc('sine',500,1400,.3,.15);noise(.3,.3,3000)}else if(k==='lv')[523,659,784,1046].forEach((f,i)=>setTimeout(()=>{try{const o=a.createOscillator(),gg=a.createGain();o.type='triangle';o.frequency.value=f;gg.gain.setValueAtTime(.15,a.currentTime);gg.gain.exponentialRampToValueAtTime(.001,a.currentTime+.3);o.connect(gg);gg.connect(a.destination);o.start();o.stop(a.currentTime+.3)}catch{}},i*90));
 else if(k==='coin'){osc('square',988,988,.08,.08);setTimeout(()=>snd('coin2'),70)}else if(k==='coin2')osc('square',1318,1318,.2,.08);else if(k==='roll')noise(.2,.35,700);else if(k==='boom'){noise(.5,.9,300);osc('sine',90,30,.5,.3)}}catch{}}
// ── 共有の形・材質 ──
const GEO={},MAT={},TEX={},RC=new T.Raycaster();
const SM=(c,r=.8,m=0,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
function mat(c,o={}){return SM(c,.85,0,o)}
// ── 手続き生成テクスチャ ──
function hashP(i,j,P){return hash(((i%P)+P)%P,((j%P)+P)%P)}
function vnP(x,y,P){const i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),a=hashP(i,j,P),b=hashP(i+1,j,P),c=hashP(i,j+1,P),d=hashP(i+1,j+1,P);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
function fbmP(x,y,P,o=5){let s=0,a=.5,f=1;for(let k=0;k<o;k++){s+=a*vnP(x*f,y*f,P*f);f*=2;a*=.5}return s}
function canv(S,fn){const c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d');fn(g,S);return c}
function tex(c,rep=1,srgb=true){const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rep,rep);if(srgb)t.encoding=T.sRGBEncoding;t.anisotropy=8;return t}
function hmap(S,P,fn){const h=new Float32Array(S*S);for(let j=0;j<S;j++)for(let i=0;i<S;i++)h[j*S+i]=fn(i/S*P,j/S*P,P,i,j);return h}
function normTex(h,S,k,rep){return tex(canv(S,(g)=>{const im=g.createImageData(S,S);for(let j=0;j<S;j++)for(let i=0;i<S;i++){const l=h[j*S+(i+S-1)%S],r=h[j*S+(i+1)%S],u=h[((j+S-1)%S)*S+i],d=h[((j+1)%S)*S+i];let nx=(l-r)*k,ny=(u-d)*k,nz=1;const L=Math.hypot(nx,ny,nz),q=(j*S+i)*4;im.data[q]=(nx/L*.5+.5)*255;im.data[q+1]=(ny/L*.5+.5)*255;im.data[q+2]=(nz/L*.5+.5)*255;im.data[q+3]=255}g.putImageData(im,0,0)}),rep,false)}
function grayTex(h,S,lo,hi,rep){return tex(canv(S,(g)=>{const im=g.createImageData(S,S);for(let k=0;k<S*S;k++){const v=(lo+(hi-lo)*h[k])*255;im.data[k*4]=im.data[k*4+1]=im.data[k*4+2]=v;im.data[k*4+3]=255}g.putImageData(im,0,0)}),rep)}
function initTex(){const S=256;
 const gh_=hmap(S,8,(x,y,P)=>fbmP(x,y,P,5)*.7+vnP(x*6,y*6,P*6)*.3);TEX.ground=grayTex(gh_,S,.72,1,110);TEX.groundN=normTex(gh_,S,6,110);
 const wh=hmap(S,6,(x,y,P)=>fbmP(x,y,P,4));TEX.waterN=normTex(wh,S,3,30);
 const rh=hmap(S,4,(x,y,P)=>Math.abs(fbmP(x,y,P,5)-.5)*2);TEX.rock=grayTex(rh,S,.6,1,2);TEX.rockN=normTex(rh,S,9,2);
 TEX.plaster=tex(canv(256,(g,S)=>{g.fillStyle='#e9dfc9';g.fillRect(0,0,S,S);for(let k=0;k<2500;k++){g.fillStyle=`rgba(${Math.random()<.5?'120,100,70':'255,255,255'},${Math.random()*.08})`;g.fillRect(Math.random()*S,Math.random()*S,3+Math.random()*8,2+Math.random()*6)}
  g.fillStyle='#4a3424';for(const x of[0,124,248])g.fillRect(x-4,0,10,S);g.fillRect(0,0,S,10);g.fillRect(0,S-12,S,12);g.fillRect(0,S*.45,S,8);g.save();g.lineWidth=8;g.strokeStyle='#4a3424';g.beginPath();g.moveTo(8,S*.45);g.lineTo(122,10);g.moveTo(132,10);g.lineTo(244,S*.45);g.stroke();g.restore();
  g.fillStyle='#2b1c12';g.fillRect(40,S*.55,44,60);g.fillRect(168,S*.55,44,60);g.fillStyle='#ffcf7a';g.fillRect(44,S*.55+4,16,24);g.fillRect(64,S*.55+4,16,24);g.fillRect(172,S*.55+4,16,24);g.fillRect(192,S*.55+4,16,24)}),1);
 TEX.roof=tex(canv(256,(g,S)=>{g.fillStyle='#fff';g.fillRect(0,0,S,S);for(let y=0;y<S;y+=21)for(let x=-(y/21%2)*16;x<S;x+=32){const gr=g.createLinearGradient(0,y,0,y+21);gr.addColorStop(0,'#fff');gr.addColorStop(1,'#8a8a8a');g.fillStyle=gr;g.beginPath();g.roundRect?g.roundRect(x+1,y,30,22,[0,0,10,10]):g.rect(x+1,y,30,22);g.fill()}
  for(let k=0;k<1500;k++){g.fillStyle=`rgba(0,0,0,${Math.random()*.08})`;g.fillRect(Math.random()*S,Math.random()*S,3,3)}}),1);TEX.roof.repeat.set(3,2);
 TEX.stone=tex(canv(256,(g,S)=>{g.fillStyle='#8f8a80';g.fillRect(0,0,S,S);for(let y=0;y<S;y+=32)for(let x=-(y/32%2)*32;x<S;x+=64){const v=110+Math.random()*50|0;g.fillStyle=`rgb(${v},${v-4},${v-10})`;g.fillRect(x+2,y+2,60,28)}
  for(let k=0;k<4000;k++){g.fillStyle=`rgba(${Math.random()<.5?0:255},${Math.random()<.5?0:255},0,${Math.random()*.05})`;g.fillRect(Math.random()*S,Math.random()*S,2,2)}}),1);
 TEX.wood=tex(canv(256,(g,S)=>{for(let x=0;x<S;x+=32){const v=90+Math.random()*40|0;g.fillStyle=`rgb(${v+40},${v},${v-40})`;g.fillRect(x,0,32,S);g.fillStyle='#0004';g.fillRect(x,0,2,S);for(let k=0;k<30;k++){g.fillStyle=`rgba(40,20,0,${Math.random()*.25})`;g.fillRect(x+Math.random()*32,0,1,S)}}}),1);
 TEX.bark=tex(canv(128,(g,S)=>{g.fillStyle='#5a4030';g.fillRect(0,0,S,S);for(let k=0;k<300;k++){g.fillStyle=`rgba(${Math.random()<.5?20:120},${Math.random()<.5?12:90},0,${Math.random()*.3})`;g.fillRect(Math.random()*S,Math.random()*S,2+Math.random()*3,10+Math.random()*30)}}),1);{const S2=128,h=hmap(S2,8,(x,y,P)=>{let v=0;for(let n=0;n<3;n++){const f=2**n;v+=Math.abs(vnP(x*f*2,y*f*2,P*f*2)-.5)*(1/f)}return 1-v});TEX.leafN=normTex(h,S2,3,3)}}
function initGeo(){initTex();GEO.eye=new T.SphereGeometry(.09,16,12);GEO.box=new T.BoxGeometry(1,1,1);GEO.cone4=new T.ConeGeometry(1,1,4);GEO.cone=new T.ConeGeometry(1,1,12);GEO.cyl=new T.CylinderGeometry(1,1,1,28);GEO.oct=new T.OctahedronGeometry(1,0);GEO.ico=new T.IcosahedronGeometry(1,1);GEO.sph=new T.SphereGeometry(1,40,28);
 GEO.rock=rockGeo(1,11);GEO.rock2=rockGeo(1,29);
 MAT.eye=SM(0x111111,.15,0);MAT.glowY=new T.MeshBasicMaterial({color:0xffe46b});MAT.glowC=new T.MeshBasicMaterial({color:0x8ff0ff});
 const c=canv(64,(g)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(0,0,0,.5)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,64,64)});
 MAT.shadow=new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false});GEO.shadow=new T.PlaneGeometry(1,1).rotateX(-Math.PI/2);
 MAT.dotTex=new T.CanvasTexture(canv(64,(g)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.3,'rgba(255,255,255,.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64)}))}
function rockGeo(r,seed){const g=new T.IcosahedronGeometry(r,2),p=g.attributes.position,v=new T.Vector3();for(let k=0;k<p.count;k++){v.fromBufferAttribute(p,k);const n=fbm(v.x*1.3+seed,v.y*1.3+v.z*1.1-seed);v.multiplyScalar(.75+n*.5);p.setXYZ(k,v.x,v.y*.8,v.z)}g.computeVertexNormals();return mergeV(g)}
// 頂点を共有させて滑らかな法線にする
function mergeV(g){const p=g.attributes.position,map=new Map(),idx=[],pos=[],uv=[],u=g.attributes.uv;for(let k=0;k<p.count;k++){const key=`${p.getX(k).toFixed(3)},${p.getY(k).toFixed(3)},${p.getZ(k).toFixed(3)}`;let i=map.get(key);if(i===undefined){i=pos.length/3;map.set(key,i);pos.push(p.getX(k),p.getY(k),p.getZ(k));if(u)uv.push(u.getX(k),u.getY(k))}idx.push(i)}
 const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(pos,3));if(u)o.setAttribute('uv',new T.Float32BufferAttribute(uv,2));o.setIndex(idx);o.computeVertexNormals();return o}
function blobGeo(r,seed,detail=2){const g=mergeV(new T.IcosahedronGeometry(r,detail)),p=g.attributes.position,v=new T.Vector3();for(let k=0;k<p.count;k++){v.fromBufferAttribute(p,k);const n=fbm(v.x*.9+seed,v.z*.9+v.y*.7+seed*.3);v.multiplyScalar(.82+n*.36);p.setXYZ(k,v.x,v.y,v.z)}g.computeVertexNormals();return g}
// 複数の形を1つにまとめる（色つき）
function mergeG(list){const parts=list.map(([g,col,m])=>{g=g.index?g.toNonIndexed():g.clone();if(m)g.applyMatrix4(m);return[g,new T.Color(col)]});let n=0;for(const[g]of parts)n+=g.attributes.position.count;
 const pos=new Float32Array(n*3),nor=new Float32Array(n*3),col=new Float32Array(n*3),uv=new Float32Array(n*2);let o=0;for(const[g,c]of parts){const k=g.attributes.position.count;pos.set(g.attributes.position.array,o*3);nor.set(g.attributes.normal.array,o*3);if(g.attributes.uv)uv.set(g.attributes.uv.array,o*2);for(let i=0;i<k;i++){col[(o+i)*3]=c.r;col[(o+i)*3+1]=c.g;col[(o+i)*3+2]=c.b}o+=k}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(nor,3));g.setAttribute('color',new T.BufferAttribute(col,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));return g}
const M4=(x,y,z,sx=1,sy=sx,sz=sx,rx=0,ry=0,rz=0)=>new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz)),new T.Vector3(sx,sy,sz));
const part=(geo,m,sx,sy,sz,x,y,z)=>{const o=new T.Mesh(geo,m);o.scale.set(sx,sy,sz);o.position.set(x,y,z);o.castShadow=true;return o};
function blob(s){const m=new T.Mesh(GEO.shadow,MAT.shadow);m.scale.setScalar(s);m.renderOrder=1;m.visible=!QUAL().sh;scene.add(m);return m}
const QUAL=()=>({1:{sh:0,grass:0},1.5:{sh:1024,grass:9000},2:{sh:2048,grass:16000}})[A?.qual]||{sh:1024,grass:9000};
const cast=g=>{g.traverse(o=>{if(o.isMesh&&!o.material?.blending)o.castShadow=true});return g};
// ── 敵の形 ──
const cap=(r,l,m)=>{const o=new T.Mesh(new T.CapsuleGeometry(r,l,10,24),m);o.castShadow=true;return o};
function mkSlime(col){const g=new T.Group(),m=SM(col,.12,0,{transparent:true,opacity:.82}),b=part(GEO.sph,m,.8,.6,.8,0,.6,0),core=part(GEO.sph,SM(0xffffff,.3,0,{emissive:col,emissiveIntensity:.6}),.25,.25,.25,0,.55,0);
 g.add(b,core,part(GEO.eye,MAT.eye,1,1.4,1,-.25,.72,.66),part(GEO.eye,MAT.eye,1,1.4,1,.25,.72,.66));g.userData={body:b,mats:[m],h:1.3};return g}
function mkWolf(col){const g=new T.Group(),m=SM(col,1,0),m2=SM(0x1c1a1e,.9,0),legs=[];
 const body=cap(.36,.9,m);body.rotation.x=Math.PI/2;body.position.set(0,1.0,0);const chest=part(GEO.sph,m,.44,.46,.5,0,1.08,.45),head=new T.Group();head.position.set(0,1.32,.95);
 head.add(part(GEO.sph,m,.3,.27,.33,0,0,0),part(new T.CylinderGeometry(.09,.17,.42,12).rotateX(Math.PI/2),m,1,1,1,0,-.06,.33),part(GEO.sph,m2,.06,.05,.06,0,-.02,.55),part(GEO.cone,m,.09,.24,.09,-.15,.26,-.04),part(GEO.cone,m,.09,.24,.09,.15,.26,-.04),part(GEO.eye,MAT.glowY,.8,.6,.6,-.12,.06,.26),part(GEO.eye,MAT.glowY,.8,.6,.6,.12,.06,.26));
 const tail=cap(.08,.55,m);tail.rotation.x=-.9;tail.position.set(0,1.15,-.95);g.add(body,chest,head,tail);
 for(const[x,z]of[[-.22,.5],[.22,.5],[-.22,-.45],[.22,-.45]]){const l=new T.Group();l.position.set(x,.88,z);const c=cap(.075,.62,m);c.position.y=-.42;l.add(c,part(GEO.sph,m2,.09,.06,.12,0,-.84,.04));legs.push(l);g.add(l)}g.userData={legs,mats:[m,m2],h:1.8};return g}
function mkCrab(col){const g=new T.Group(),m=SM(col,.35,.1),m2=SM(0x5a2e16,.6,0),legs=[];const shell=part(GEO.sph,m,1,.45,.8,0,.78,0);g.add(shell,part(GEO.sph,m,.85,.25,.65,0,.98,-.05));
 for(const s of[-1,1]){const st=part(new T.CylinderGeometry(.04,.05,.4,8),m2,1,1,1,s*.28,1.2,.5);g.add(st,part(GEO.eye,MAT.eye,1.4,1.4,1.4,s*.28,1.42,.5))}
 const claws=[];for(const s of[-1,1]){const c=new T.Group();c.position.set(s*.95,.85,.7);const arm=cap(.11,.45,m);arm.rotation.x=Math.PI/2;arm.position.z=.2;c.add(arm,part(GEO.sph,m,.32,.24,.42,0,0,.62),part(GEO.sph,m,.14,.1,.32,s*-.12,.08,.85));claws.push(c);g.add(c)}
 for(let k=0;k<6;k++){const l=new T.Group(),s=k%2?1:-1;l.position.set(s*.85,.7,-.45+(k>>1)*.4);const c=cap(.05,.6,m2);c.rotation.z=s*-1.1;c.position.set(s*.28,-.18,0);l.add(c);legs.push(l);g.add(l)}g.userData={legs,claws,mats:[m,m2],h:1.6};return g}
function mkGolem(col){const g=new T.Group(),m=SM(col,.9,0,{map:TEX.rock,normalMap:TEX.rockN}),m2=SM(0x9fb3c8,.85,0,{map:TEX.rock,normalMap:TEX.rockN}),gl=SM(0x8ff0ff,.2,0,{emissive:0x5fd8ff,emissiveIntensity:1.6});
 const rk=(s1,s2,s3,x,y,z,mm=m,geo=GEO.rock)=>{const o=new T.Mesh(geo,mm);o.scale.set(s1,s2,s3);o.position.set(x,y,z);o.castShadow=true;return o};
 g.add(rk(.95,.9,.7,0,2.0,0),rk(.48,.42,.45,0,3.05,.05,m2,GEO.rock2),part(GEO.box,gl,.13,.06,.05,-.15,3.08,.43),part(GEO.box,gl,.13,.06,.05,.15,3.08,.43));
 for(let k=0;k<4;k++){const c=part(GEO.oct,gl,.18,.45,.18,(k-1.5)*.35,2.6+(k%2)*.2,-.55);c.rotation.x=-.5;g.add(c)}
 const arms=[];for(const s of[-1,1]){const a=new T.Group();a.position.set(s*1.0,2.45,0);a.add(rk(.36,.75,.36,0,-.7,0,m2,GEO.rock2),rk(.42,.38,.42,0,-1.45,.05));arms.push(a);g.add(a)}
 const legs=[];for(const s of[-1,1]){const l=new T.Group();l.position.set(s*.42,1.1,0);l.add(rk(.38,.6,.38,0,-.6,0,m2,GEO.rock2));legs.push(l);g.add(l)}g.userData={legs,arms,mats:[m,m2],h:3.5};return g}
function mkWisp(col){const g=new T.Group(),m=new T.MeshBasicMaterial({color:col}),core=part(GEO.sph,m,.45,.45,.45,0,1.7,0),halo=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));halo.scale.setScalar(2.4);halo.position.y=1.7;core.castShadow=false;g.add(core,halo,part(GEO.eye,MAT.eye,1,1,1,-.15,1.78,.4),part(GEO.eye,MAT.eye,1,1,1,.15,1.78,.4));g.userData={body:core,mats:[m],h:2.3,basic:1};return g}
function mkFinal(){const g=new T.Group(),m=SM(0x241040,.25,.6,{emissive:0x5a2aa0,emissiveIntensity:1}),core=new T.Mesh(blobGeo(3,4,3),m),rings=[],shards=[];core.position.y=7;core.castShadow=true;g.add(core);
 for(let k=0;k<2;k++){const r=new T.Mesh(new T.TorusGeometry(5+k*1.4,.16,10,80),SM(k?0xffd23d:0xc59bff,.25,.9,{emissive:k?0x6a4a00:0x3a1a6a}));r.position.y=7;rings.push(r);g.add(r)}
 const sm=SM(0xfff0a0,.2,.3,{emissive:0xffd23d,emissiveIntensity:1});for(let k=0;k<6;k++){const s=part(GEO.oct,sm,.6,1,.6,0,7,0);shards.push(s);g.add(s)}
 const eye=part(GEO.sph,new T.MeshBasicMaterial({color:0xffe46b}),.7,.7,.4,0,7,2.8);g.add(eye);const halo=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0x9a5cff,transparent:true,blending:T.AdditiveBlending,depthWrite:false,opacity:.6}));halo.scale.setScalar(16);halo.position.y=7;g.add(halo);
 g.userData={body:core,rings,shards,mats:[m],h:10};return g}
// ── 人型（騎士・村人）──
// ── なめらかな人型：形を距離関数で作り、継ぎ目のない1枚の皮膚にして骨で曲げる ──
const HGEO=new Map();let HMAT=null;
function humanMat(){if(HMAT)return HMAT;HMAT=new T.MeshStandardMaterial({vertexColors:true,roughness:1,metalness:1});
 HMAT.onBeforeCompile=sh=>{sh.vertexShader='attribute vec2 mr;\nvarying vec2 vMR;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvMR=mr;');
  sh.fragmentShader='varying vec2 vMR;\n'+sh.fragmentShader.replace('#include <roughnessmap_fragment>','float roughnessFactor=vMR.y;').replace('#include <metalnessmap_fragment>','float metalnessFactor=vMR.x;')};
 HMAT.customProgramCacheKey=()=>'hmr';return HMAT}
function primD(q,x,y,z){if(q.e){const px=(x-q.a[0])/q.r[0],py=(y-q.a[1])/q.r[1],pz=(z-q.a[2])/q.r[2],k0=Math.hypot(px,py,pz),k1=Math.hypot(px/q.r[0],py/q.r[1],pz/q.r[2]);return k1<1e-9?-Math.min(...q.r):k0*(k0-1)/k1}
 const ax=x-q.a[0],ay=y-q.a[1],az=z-q.a[2],t=cl((ax*q.bx+ay*q.by+az*q.bz)/q.bb,0,1);return Math.hypot(ax-q.bx*t,ay-q.by*t,az-q.bz*t)-(q.r1+(q.r2-q.r1)*t)}
function smin(a,b,k){if(k<=0)return Math.min(a,b);const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25}
function surfNet(prims,h){const sol=prims.filter(q=>!q.paint);let x0=1e9,y0=1e9,z0=1e9,x1=-1e9,y1=-1e9,z1=-1e9;
 for(const q of prims){if(!q.e){q.bx=q.b[0]-q.a[0];q.by=q.b[1]-q.a[1];q.bz=q.b[2]-q.a[2];q.bb=q.bx*q.bx+q.by*q.by+q.bz*q.bz||1e-9}const m=q.e?Math.max(...q.r):Math.max(q.r1,q.r2),pa=q.a,pb=q.e?q.a:q.b,M=m+.06;
  q.lo=[Math.min(pa[0],pb[0])-M,Math.min(pa[1],pb[1])-M,Math.min(pa[2],pb[2])-M];q.hi=[Math.max(pa[0],pb[0])+M,Math.max(pa[1],pb[1])+M,Math.max(pa[2],pb[2])+M];
  if(!q.paint){x0=Math.min(x0,q.lo[0]);y0=Math.min(y0,q.lo[1]);z0=Math.min(z0,q.lo[2]);x1=Math.max(x1,q.hi[0]);y1=Math.max(y1,q.hi[1]);z1=Math.max(z1,q.hi[2])}}
 const f=(x,y,z)=>{let d=1e9;for(const q of sol){if(x<q.lo[0]||y<q.lo[1]||z<q.lo[2]||x>q.hi[0]||y>q.hi[1]||z>q.hi[2])continue;d=smin(d,primD(q,x,y,z),q.k)}return d};
 const nx=Math.ceil((x1-x0)/h),ny=Math.ceil((y1-y0)/h),nz=Math.ceil((z1-z0)/h),X=nx+1,Y=ny+1,F=new Float32Array(X*Y*(nz+1));
 for(let k=0;k<=nz;k++)for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)F[i+X*(j+Y*k)]=f(x0+i*h,y0+j*h,z0+k*h);
 const CV=new Int32Array(nx*ny*nz).fill(-1),pos=[],E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]],cv=new Float32Array(8);
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){let m=0;for(let c=0;c<8;c++){const v=F[(i+(c&1))+X*((j+(c>>1&1))+Y*(k+(c>>2&1)))];cv[c]=v;if(v<0)m|=1<<c}if(m===0||m===255)continue;
  let sx=0,sy=0,sz=0,n=0;for(const[a,b]of E){if((cv[a]<0)===(cv[b]<0))continue;const t=cv[a]/(cv[a]-cv[b]);sx+=(a&1)+((b&1)-(a&1))*t;sy+=(a>>1&1)+((b>>1&1)-(a>>1&1))*t;sz+=(a>>2&1)+((b>>2&1)-(a>>2&1))*t;n++}
  CV[i+nx*(j+ny*k)]=pos.length/3;pos.push(x0+(i+sx/n)*h,y0+(j+sy/n)*h,z0+(k+sz/n)*h)}
 const idx=[],C=(i,j,k)=>CV[i+nx*(j+ny*k)],quad=(a,b,c,d,flip)=>{if(a<0||b<0||c<0||d<0)return;flip?idx.push(a,c,b,a,d,c):idx.push(a,b,c,a,c,d)};
 for(let k=1;k<nz;k++)for(let j=1;j<ny;j++)for(let i=0;i<nx;i++){const a=F[i+X*(j+Y*k)]<0;if(a===(F[i+1+X*(j+Y*k)]<0))continue;quad(C(i,j-1,k-1),C(i,j,k-1),C(i,j,k),C(i,j-1,k),!a)}
 for(let k=1;k<nz;k++)for(let j=0;j<ny;j++)for(let i=1;i<nx;i++){const a=F[i+X*(j+Y*k)]<0;if(a===(F[i+X*(j+1+Y*k)]<0))continue;quad(C(i-1,j,k-1),C(i-1,j,k),C(i,j,k),C(i,j,k-1),!a)}
 for(let k=0;k<nz;k++)for(let j=1;j<ny;j++)for(let i=1;i<nx;i++){const a=F[i+X*(j+Y*k)]<0;if(a===(F[i+X*(j+Y*(k+1))]<0))continue;quad(C(i-1,j-1,k),C(i,j-1,k),C(i,j,k),C(i-1,j,k),!a)}
 // 面の上に寄せて、法線は距離関数の勾配から
 const nv=pos.length/3,nor=new Float32Array(nv*3),e=.004;for(let v=0;v<nv;v++){let x=pos[v*3],y=pos[v*3+1],z=pos[v*3+2],gx=0,gy=0,gz=0;
  for(let it=0;it<3;it++){const d=f(x,y,z);gx=f(x+e,y,z)-f(x-e,y,z);gy=f(x,y+e,z)-f(x,y-e,z);gz=f(x,y,z+e)-f(x,y,z-e);const L2=(gx*gx+gy*gy+gz*gz)/(4*e*e);if(L2<1e-6)break;const s=d/L2/(2*e);if(it<2){x-=gx*s;y-=gy*s;z-=gz*s}}
  const L=Math.hypot(gx,gy,gz)||1;pos[v*3]=x;pos[v*3+1]=y;pos[v*3+2]=z;nor[v*3]=gx/L;nor[v*3+1]=gy/L;nor[v*3+2]=gz/L}
 // 三角の向きをそろえる
 for(let t=0;t<idx.length;t+=3){const[a,b,c]=[idx[t],idx[t+1],idx[t+2]],ux=pos[b*3]-pos[a*3],uy=pos[b*3+1]-pos[a*3+1],uz=pos[b*3+2]-pos[a*3+2],wx=pos[c*3]-pos[a*3],wy=pos[c*3+1]-pos[a*3+1],wz=pos[c*3+2]-pos[a*3+2];
  const fx=uy*wz-uz*wy,fy=uz*wx-ux*wz,fz=ux*wy-uy*wx;if(fx*(nor[a*3]+nor[b*3]+nor[c*3])+fy*(nor[a*3+1]+nor[b*3+1]+nor[c*3+1])+fz*(nor[a*3+2]+nor[b*3+2]+nor[c*3+2])<0){idx[t+1]=c;idx[t+2]=b}}
 // 色・金属感・骨の重み
 const col=new Float32Array(nv*3),mr=new Float32Array(nv*2),si=new Uint16Array(nv*4),sw=new Float32Array(nv*4),cc=new T.Color(),ds=new Float32Array(prims.length);
 for(let v=0;v<nv;v++){const x=pos[v*3],y=pos[v*3+1],z=pos[v*3+2];let dm=1e9,ds0=1e9;for(let p=0;p<prims.length;p++){const d=primD(prims[p],x,y,z);ds[p]=d;if(d<dm)dm=d;if(!prims[p].paint&&d<ds0)ds0=d}
  let W=0,r=0,g=0,b=0,me=0,ro=0;const bw=new Map();for(let p=0;p<prims.length;p++){const q=prims[p],w=Math.exp(-(ds[p]-dm)/.006);if(w>.001){cc.setHex(q.c);r+=cc.r*w;g+=cc.g*w;b+=cc.b*w;me+=q.mt*w;ro+=q.rg*w;W+=w}
   if(!q.paint){const w2=Math.exp(-(ds[p]-ds0)/.014);if(w2>.002)bw.set(q.bone,(bw.get(q.bone)||0)+w2)}}
  const wn=.86+.22*fbm(x*28+y*9,z*28-y*31);col[v*3]=r/W*wn;col[v*3+1]=g/W*wn;col[v*3+2]=b/W*wn;mr[v*2]=me/W;mr[v*2+1]=ro/W;const top=[...bw].sort((a,b)=>b[1]-a[1]).slice(0,4),S=top.reduce((s,a)=>s+a[1],0);top.forEach(([bn,w],n)=>{si[v*4+n]=bn;sw[v*4+n]=w/S})}
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('normal',new T.BufferAttribute(nor,3));geo.setAttribute('color',new T.BufferAttribute(col,3));geo.setAttribute('mr',new T.BufferAttribute(mr,2));
 geo.setAttribute('skinIndex',new T.Uint16BufferAttribute(si,4));geo.setAttribute('skinWeight',new T.BufferAttribute(sw,4));geo.setIndex(idx);geo.computeBoundingSphere();return geo}
function humanPrims(o,J){const BI=['root','hip','chest','head','ual','fal','uar','far','thl','shl','thr','shr'],bi=b=>BI.indexOf(Object.keys(J).find(k=>J[k]===b)),W=(b,x=0,y=0,z=0)=>b.localToWorld(new T.Vector3(x,y,z)).toArray(),L=[];
 const M={skin:[0xd9a982,0,.55],cloth:[o.cloth??0x5a2030,0,.88],armor:[o.armor??0x868d96,.85,.42],mail:[0x5c626a,.75,.5],leather:[0x3a281c,0,.7],trim:[o.trim??0xc9a24a,.95,.28],dark:[0x070707,.3,.6],plume:[o.plume??0xd03040,0,.8],hair:[o.hair??0x6a4a3a,0,.75],beard:[0xe8e8e8,0,.9]};
 const add=(q,m,bone,k,paint)=>{const mm=M[m];q.c=mm[0];q.mt=mm[1];q.rg=mm[2];q.bone=typeof bone==='number'?bone:bi(bone);q.k=k??.02;q.paint=!!paint;L.push(q)};
 const El=(a,r,m,bone,k,p)=>add({e:1,a,r},m,bone,k,p),Cp=(a,b,r1,r2,m,bone,k,p)=>add({a,b,r1,r2},m,bone,k,p);
 if(!o.robe){El([0,.98,0],[.2,.14,.15],'leather',1,0);Cp([0,1.02,0],[0,1.3,0],.17,.19,'mail',2,.05);El([0,1.43,.02],[.25,.26,.17],'armor',2,.05);El([0,1.45,.16],[.03,.19,.035],'armor',2,.03);El([0,1.2,.02],[.215,.035,.165],'mail',2,0,1);El([0,1.13,.02],[.205,.03,.16],'mail',2,0,1);El([0,1.71,0],[.15,.08,.13],'armor',2,.04);El([0,1.62,.12],[.2,.012,.08],'trim',2,0,1);
  El([0,1.02,0],[.212,.042,.162],'leather',1,.01);El([0,1.02,.16],[.045,.032,.02],'trim',1,.01);Cp([0,.99,0],[0,.84,0],.2,.225,'cloth',1,.03)}
 else{Cp([0,1.5,0],[0,1.0,0],.2,.24,'cloth',2,.05);Cp([0,1.0,0],[0,.04,0],.24,.42,'cloth',1,.06);El([0,1.0,0],[.25,.035,.2],'trim',1,.01)}
 Cp([0,1.6,0],[0,1.74,0],.075,.068,o.helm?'mail':'skin',2,.04);Cp([0,1.74,0],[0,1.86,0],.068,.06,o.helm?'mail':'skin',3,.03);
 if(o.helm){El([0,1.95,0],[.145,.17,.16],'armor',3,.03);El([0,1.79,0],[.12,.05,.12],'armor',3,.03);El([0,1.96,.15],[.11,.014,.06],'dark',3,0,1);for(let q=0;q<3;q++)El([0,1.88-q*.025,.15],[.05,.006,.04],'dark',3,0,1);El([0,2.08,-.01],[.024,.08,.165],'trim',3,.015);Cp([0,2.12,-.06],[0,2.06,-.24],.05,.035,'plume',3,.04);Cp([0,2.06,-.24],[0,1.9,-.33],.035,.015,'plume',3,.03)}
 else{El([0,1.97,.01],[.115,.14,.125],'skin',3,.03);El([0,1.95,.13],[.018,.03,.025],'skin',3,.015);for(const s of[-1,1])El([s*.045,1.99,.112],[.017,.013,.012],'dark',3,0,1);
  El([0,2.03,-.04],[.128,.125,.125],'hair',3,.01);if(o.long)Cp([0,2.0,-.06],[0,1.68,-.1],.12,.09,'hair',3,.03);if(o.beard)Cp([0,1.9,.09],[0,1.68,.07],.075,.02,'beard',3,.03)}
 for(const s of[-1,1]){const k=s<0?'r':'l',ua=J['ua'+k],fa=J['fa'+k],th=J['th'+k],sh=J['sh'+k];
  if(o.robe){El(W(ua,0,-.02),[.11,.09,.11],'cloth',ua,.05);Cp(W(ua,0,-.05),W(fa),.072,.072,'cloth',ua,.03);Cp(W(fa),W(fa,0,-.26),.072,.1,'cloth',fa,.02);El(W(fa,0,-.34),[.045,.065,.04],'skin',fa,.02)}
  else{El(W(ua,0,.03),[.15,.085,.15],'armor',ua,.015);El(W(ua,0,-.05),[.135,.055,.135],'armor',ua,.01);El(W(ua,0,-.015),[.145,.008,.145],'dark',ua,0,1);Cp(W(ua,0,-.05),W(fa),.072,.065,'mail',ua,.02);El(W(fa),[.075,.075,.075],'armor',fa,.01);
   Cp(W(fa,0,-.03),W(fa,0,-.27),.07,.058,'armor',fa,.015);El(W(fa,0,-.25),[.075,.012,.075],'trim',fa,0,1);El(W(fa,0,-.33),[.05,.075,.045],'leather',fa,.02);
   Cp(W(th),W(sh),.118,.095,'mail',th,.03);El(W(th,0,-.22,.035),[.11,.18,.09],'armor',th,.015);El(W(sh,0,0,.05),[.07,.07,.06],'armor',sh,.01);Cp(W(sh,0,-.04),W(sh,0,-.36),.092,.07,'armor',sh,.015);El(W(sh,0,-.33),[.078,.012,.078],'trim',sh,0,1);El(W(sh,0,-.42,.05),[.07,.055,.13],'leather',sh,.03)}}
 return L}
function mkHuman(o={}){const g=new T.Group(),J={},ar=SM(o.armor??0x9aa3ad,.3,.92),cl=SM(o.cloth??0x5a2030,.9,0,{side:T.DoubleSide}),lt=SM(0x3a281c,.7,0),tr=SM(o.trim??0xc9a24a,.28,.95),ad=(p,m,x,y,z)=>{m.position.set(x,y,z);m.castShadow=true;p.add(m);return m},B=()=>new T.Bone();
 J.root=B();J.hip=B();J.hip.position.y=1.0;J.root.add(J.hip);J.chest=B();J.chest.position.y=.1;J.hip.add(J.chest);J.head=B();J.head.position.y=.8;J.chest.add(J.head);
 for(const s of[-1,1]){const k=s<0?'r':'l',ua=B();ua.rotation.order='YXZ';ua.position.set(s*.33,.56,0);ua.rotation.z=s*.3;J.chest.add(ua);const fa=B();fa.position.y=-.36;ua.add(fa);const th=B();th.position.set(s*.13,-.1,0);J.hip.add(th);const sh=B();sh.position.y=-.46;th.add(sh);J['ua'+k]=ua;J['fa'+k]=fa;J['th'+k]=th;J['sh'+k]=sh}
 const bones=['root','hip','chest','head','ual','fal','uar','far','thl','shl','thr','shr'].map(k=>J[k]);J.root.updateMatrixWorld(true);
 const key=JSON.stringify([o.helm,o.robe,o.beard,o.long,o.cloth,o.armor,o.trim,o.plume,o.hair]);let geo=HGEO.get(key);if(!geo){geo=surfNet(humanPrims(o,J),.02);HGEO.set(key,geo)}
 const body=new T.SkinnedMesh(geo,humanMat());body.add(J.root);body.bind(new T.Skeleton(bones));body.castShadow=true;body.receiveShadow=true;body.frustumCulled=false;g.add(body);J.body=body;
 if(o.cape){const cp=new T.Group();cp.position.set(0,.6,-.19);J.chest.add(cp);const cg=new T.PlaneGeometry(.62,1.15,40,16).translate(0,-.57,0),cpp=cg.attributes.position;for(let k=0;k<cpp.count;k++){const x=cpp.getX(k),y=cpp.getY(k),t=-y/1.15;cpp.setX(k,x*(.72+t*.45));cpp.setZ(k,-Math.cos(x/.62*Math.PI)*.07-t*.05+Math.sin(x*34)*(.012+.03*t))}cg.computeVertexNormals();const cm=new T.Mesh(cg,SM(o.cape,.9,0,{side:T.DoubleSide}));cm.castShadow=true;cp.add(cm);J.cape=cp}
 if(o.sword){const s=new T.Group();s.position.y=-.33;J.far.add(s);const bl=SM(0xdfe6ee,.18,1,{emissive:new T.Color(o.glow||'#ffffff'),emissiveIntensity:.25});ad(s,new T.Mesh(new T.BoxGeometry(.065,.018,1.2),bl),0,0,.78);ad(s,new T.Mesh(new T.ConeGeometry(.033,.14,4).rotateX(Math.PI/2),bl),0,0,1.44);ad(s,new T.Mesh(new T.CapsuleGeometry(.025,.3,6,12).rotateZ(Math.PI/2),tr),0,0,.15);{const gp=ad(s,new T.Mesh(GEO.cyl,lt),0,0,0);gp.scale.set(.03,.22,.03);gp.rotation.x=Math.PI/2}ad(s,new T.Mesh(GEO.sph,tr),0,0,-.13).scale.setScalar(.045);J.sword=s}
 if(o.shield){const sh=new T.Group();sh.position.set(.09,-.2,.02);sh.rotation.y=Math.PI/2;J.fal.add(sh);const sg=new T.SphereGeometry(1,48,8,0,Math.PI*2,0,.3).rotateX(Math.PI/2).translate(0,0,-.955);ad(sh,new T.Mesh(sg,ar),0,0,0);ad(sh,new T.Mesh(new T.TorusGeometry(.3,.022,10,48),tr),0,0,.012);
  const em=new T.Mesh(new T.CircleGeometry(.24,40),new T.MeshStandardMaterial({color:0xffffff,roughness:.5}));em.position.z=.05;sh.add(em);J.emblem=em}
 if(o.staff){const st=ad(J.far,new T.Mesh(GEO.cyl,lt),0,-.3,.1);st.scale.set(.03,1.9,.03);st.rotation.x=Math.PI/2*.15;ad(J.far,new T.Mesh(GEO.sph,MAT.glowC),0,.62,.24).scale.setScalar(.1)}
 g.scale.setScalar(o.s||1.15);g.userData={J,mats:[ar,cl]};return g}

function emblem(H,ci){const e=C[ci]?.[1];if(!H.userData.J.emblem||!e||!IMG[e])return;const im=new Image();im.onload=()=>{const c=canv(256,(g,S)=>{g.beginPath();g.arc(S/2,S/2,S/2,0,7);g.clip();const r=Math.max(S/im.width,S/im.height);g.drawImage(im,(S-im.width*r)/2,(S-im.height*r)*.25,im.width*r,im.height*r)}),t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;const m=H.userData.J.emblem.material;m.map=t;m.needsUpdate=true};im.src=IMG[e]}
const ease=u=>u<.5?2*u*u:1-(-2*u+2)**2/2;
function animHuman(H,s){const J=H.userData.J,mv=s.mv||0,ph=s.ph||0,t=s.t||0,sw=Math.sin(ph);
 J.root.rotation.set(0,0,0);J.root.position.set(0,0,0);J.hip.rotation.set(0,0,0);J.hip.position.y=1.0+Math.abs(Math.cos(ph))*.07*mv-.03*mv;J.chest.rotation.set(.1*mv+Math.sin(t*2)*.015,0,0);J.head.rotation.set(-.05*mv,0,0);
 J.thl.rotation.x=-sw*.85*mv;J.thr.rotation.x=sw*.85*mv;J.shl.rotation.x=Math.max(0,Math.sin(ph-1.2))*1.2*mv+.05;J.shr.rotation.x=Math.max(0,-Math.sin(ph-1.2))*1.2*mv+.05;
 J.ual.rotation.set(sw*.6*mv,0,.12);J.uar.rotation.set(-sw*.4*mv-.15,0,-.12);J.fal.rotation.set(-.5-.3*mv,0,0);J.far.rotation.set(-.35-.3*mv,0,0);if(J.cape)J.cape.rotation.x=.12+mv*.55+Math.sin(t*3.1)*.06*(1+mv);
 if(s.air){J.thl.rotation.x=-.9;J.thr.rotation.x=-.3;J.shl.rotation.x=1.3;J.shr.rotation.x=.6}
 if(s.atk){const a=s.atk,u=ease(Math.min(1,a.u/.75));J.chest.rotation.x=.18;J.thl.rotation.x=-.5;J.shl.rotation.x=.4;J.thr.rotation.x=.4;J.far.rotation.x=1.35;
  if(a.i===0){J.uar.rotation.set(-1.45,lerp(-1.3,1.1,u),0);J.chest.rotation.y=lerp(-.6,.7,u)}else if(a.i===1){J.uar.rotation.set(-1.35,lerp(1.1,-1.3,u),0);J.chest.rotation.y=lerp(.7,-.6,u)}else{J.root.rotation.y=-u*Math.PI*2;J.uar.rotation.set(-1.45,-1.35,0);J.ual.rotation.set(-1,0,.6)}}
 if(s.roll>0){const u=1-s.roll;J.hip.position.y=1.0-.5*Math.sin(u*Math.PI);J.hip.rotation.x=u*Math.PI*2;J.thl.rotation.x=J.thr.rotation.x=-1.6;J.shl.rotation.x=J.shr.rotation.x=2.1;J.ual.rotation.x=J.uar.rotation.x=-1.2}
 if(s.hurt>0){J.chest.rotation.x=-.35;J.head.rotation.x=-.3}}

const ET={slime:{n:'スライム',hp:1,atk:.9,spd:2.4,r:.8,rng:1.8,mk:mkSlime,col:[0x6fe08a,0x3fc6ff,0xffb35c,0xbfe6ff,0xb58cff]},
 wolf:{n:'はぐれ狼',hp:1.1,atk:1.15,spd:5.2,r:.9,rng:2.2,mk:mkWolf,col:[0x9a8f86,0x6d6258,0xb29a6e,0xe8eef4,0x55505c]},
 crab:{n:'砂ガニ',hp:1.45,atk:1.1,spd:2.8,r:1.1,rng:2.4,mk:mkCrab,col:[0xe07a4a,0xd0603a,0xe8964e,0xc0d6e6,0x8a5a4a]},
 golem:{n:'ゴーレム',hp:2.1,atk:1.45,spd:1.9,r:1.2,rng:2.6,mk:mkGolem,col:[0x8a9a7a,0x6a7a5a,0xb59a70,0x8fc8ee,0x7a7486]},
 wisp:{n:'影ぼし',hp:.75,atk:1.1,spd:3.2,r:.7,rng:9,ranged:1,mk:mkWisp,col:[0xb08cff,0xb08cff,0xffa070,0x9fe4ff,0xc08cff]}};
// ── 世界づくり ──
function addCol(c){const k=(Math.floor(c.x/10)+60)*1000+Math.floor(c.z/10)+60;let l=colGrid.get(k);if(!l)colGrid.set(k,l=[]);l.push(c)}
function addColR(c){const x0=Math.floor((c.x-c.hx)/10),x1=Math.floor((c.x+c.hx)/10),z0=Math.floor((c.z-c.hz)/10),z1=Math.floor((c.z+c.hz)/10);for(let i=x0;i<=x1;i++)for(let j=z0;j<=z1;j++){const k=(i+60)*1000+j+60;let l=colGrid.get(k);if(!l)colGrid.set(k,l=[]);l.push(c)}}
function collide(o,r){const cx=Math.floor(o.x/10),cz=Math.floor(o.z/10);for(let i=cx-1;i<=cx+1;i++)for(let j=cz-1;j<=cz+1;j++){const l=colGrid.get((i+60)*1000+j+60);if(!l)continue;
 for(const c of l){if(c.hx){const dx=o.x-c.x,dz=o.z-c.z,px=c.hx+r-Math.abs(dx),pz=c.hz+r-Math.abs(dz);if(px>0&&pz>0){if(px<pz)o.x+=Math.sign(dx||1)*px;else o.z+=Math.sign(dz||1)*pz}}
  else{const dx=o.x-c.x,dz=o.z-c.z,d=Math.hypot(dx,dz),m=c.r+r;if(d<m&&d>1e-4){o.x+=dx/d*(m-d);o.z+=dz/d*(m-d)}}}}}
// 木などを 120m 四方の区画ごとに分けて、見えない区画は描かない
function instChunks(geo,m,list,colFn,sh=true){const by=new Map();for(const p of list){const k=Math.floor((p.x+HALF)/120)*10+Math.floor((p.z+HALF)/120);let l=by.get(k);if(!l)by.set(k,l=[]);l.push(p)}
 const o=new T.Object3D(),c=new T.Color(),out=[];for(const[k,l]of by){const g=geo.clone(),cx=-HALF+(Math.floor(k/10)+.5)*120,cz=-HALF+(k%10+.5)*120;g.boundingSphere=new T.Sphere(new T.Vector3(cx,20,cz),100);
  const im=new T.InstancedMesh(g,m,l.length);l.forEach((p,i)=>{o.position.set(p.x,p.y,p.z);o.rotation.set(p.rx||0,p.ry||0,0);o.scale.set(p.sx??p.s,p.sy??p.s,p.sz??p.s);o.updateMatrix();im.setMatrixAt(i,o.matrix);if(colFn){colFn(p,c);im.setColorAt(i,c)}});
  im.instanceMatrix.needsUpdate=true;if(im.instanceColor)im.instanceColor.needsUpdate=true;im.castShadow=sh;im.receiveShadow=true;scene.add(im);out.push(im)}return out}
function treeGeos(){const bark=0x5a4232,R=rng(3);
 const broad=[];for(let v=0;v<3;v++){const parts=[[new T.CylinderGeometry(.16,.3,3.4,8).translate(0,1.7,0),bark],[new T.CylinderGeometry(.06,.1,1.4,6).translate(0,.7,0),bark,M4(.2,2.4,0,1,1,1,0,0,-.8)]];
  const n=4+v;for(let k=0;k<n;k++){const a=k/n*6.28+R(),r=k?0.9+R()*.4:0,y=k?3.2+R()*1.0:4.1;parts.push([blobGeo(k?1.05+R()*.4:1.55,v*10+k,k?1:2),[0x4f7a2e,0x5d8a34,0x45702a][k%3],M4(Math.cos(a)*r,y,Math.sin(a)*r,1,.85,1)])}broad.push(mergeG(parts))}
 const pine=mergeG([[new T.CylinderGeometry(.14,.26,2.4,8).translate(0,1.2,0),bark],[new T.ConeGeometry(1.7,2.6,11).translate(0,2.5,0),0x2f5a35],[new T.ConeGeometry(1.35,2.3,11).translate(0,3.8,0),0x35633b],[new T.ConeGeometry(.95,2,11).translate(0,5.0,0),0x3a6b40]]);
 const snowPine=mergeG([[new T.CylinderGeometry(.14,.26,2.4,8).translate(0,1.2,0),bark],[new T.ConeGeometry(1.7,2.6,11).translate(0,2.5,0),0x3d5f48],[new T.ConeGeometry(1.36,.5,11).translate(0,3.6,0),0xf2f6fa],[new T.ConeGeometry(1.35,2.3,11).translate(0,3.8,0),0x44694f],[new T.ConeGeometry(.97,1.1,11).translate(0,5.4,0),0xf2f6fa],[new T.ConeGeometry(.95,2,11).translate(0,5.0,0),0x4a7055]]);
 const cact=mergeG([[new T.CapsuleGeometry(.34,2.2,4,10).translate(0,1.4,0),0x4f8a3e],[new T.CapsuleGeometry(.2,.7,4,8),0x4f8a3e,M4(.55,1.6,0,1,1,1,0,0,-.4)],[new T.CapsuleGeometry(.18,.5,4,8),0x4f8a3e,M4(-.5,1.2,0,1,1,1,0,0,.5)],[new T.SphereGeometry(.18,8,6).translate(0,2.75,0),0xff7aa8]]);
 return{broad,pine,snowPine,cact}}
function buildWorld(){world={chests:[],npcs:[],acts:[],beams:[],lamps:[],occ:[],humans:[]};colGrid=new Map();
 // 地面（なめらか・テクスチャつき）
 const pos=new Float32Array(N*N*3),colr=new Float32Array(N*N*3),uv=new Float32Array(N*N*2),c=new T.Color(),idx=[];
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=j*N+i,x=-HALF+i*CELL,z=-HALF+j*CELL,h=HG[k],sl=Math.max(Math.abs((HG[j*N+Math.min(N-1,i+1)]-HG[j*N+Math.max(0,i-1)])/(2*CELL)),Math.abs((HG[Math.min(N-1,j+1)*N+i]-HG[Math.max(0,j-1)*N+i])/(2*CELL)));
  pos[k*3]=x;pos[k*3+1]=h;pos[k*3+2]=z;uv[k*2]=i/SEG;uv[k*2+1]=j/SEG;tcol(x,z,h,sl,c);colr[k*3]=c.r;colr[k*3+1]=c.g;colr[k*3+2]=c.b}
 for(let j=0;j<SEG;j++)for(let i=0;i<SEG;i++){const a=j*N+i,b=a+1,d=a+N,e=d+1;idx.push(a,d,b,b,d,e)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('color',new T.BufferAttribute(colr,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();
 const ground=new T.Mesh(g,SM(0xffffff,.96,0,{vertexColors:true,map:TEX.ground,normalMap:TEX.groundN,normalScale:new T.Vector2(.4,.4)}));ground.receiveShadow=true;scene.add(ground);world.ground=ground;
 const water=new T.Mesh(new T.PlaneGeometry(SZ+400,SZ+400).rotateX(-Math.PI/2),SM(0x1d4a63,.06,.1,{transparent:true,opacity:.86,normalMap:TEX.waterN,normalScale:new T.Vector2(.35,.35)}));water.position.y=-.05;water.receiveShadow=true;scene.add(water);world.water=water;
 // 木・岩・花
 const R=rng(20261207),broad=[],pine=[],spine=[],cact=[],rocks=[],flowers=[];
 for(let n=0;n<24000;n++){const x=(R()-.5)*(SZ-30),z=(R()-.5)*(SZ-30),b=bio(x,z),h=gh(x,z);if(h<.7||nearPad(x,z,6))continue;
  const sl=Math.abs(gh(x+1,z)-gh(x-1,z))+Math.abs(gh(x,z+1)-gh(x,z-1));const dens=[.045,.26,.018,.11,.02][b],rr=R();
  if(rr<dens&&sl<2.2){const s=.85+R()*.55,p={x,y:h-.15,z,s,ry:R()*6,t:R(),v:R()*3|0};if(b===2)cact.push(p);else if(b===3||h>24)spine.push(p);else if(b===4||(b===1&&R()<.3))pine.push(p);else broad.push(p);addCol({x,z,r:.5*s})}
  else if(rr<dens+.012+(b>=3?.02:0)){const s=.5+R()*1.5;rocks.push({x,y:h-.25*s,z,s,sx:s*(1+R()*.6),sy:s*(.6+R()*.5),sz:s*(1+R()*.4),ry:R()*6,t:R(),v:R()<.5});addCol({x,z,r:.9*s})}
  else if(b===0&&rr<dens+.05)flowers.push({x,y:h,z,s:.22+R()*.18,t:R()})}
 const TG=treeGeos(),tm=SM(0xffffff,.88,0,{vertexColors:true,normalMap:TEX.leafN}),bright=(p,c)=>c.setScalar(.8+p.t*.35);
 for(let v=0;v<3;v++)instChunks(TG.broad[v],tm,broad.filter(p=>p.v===v),bright);instChunks(TG.pine,tm,pine,bright);instChunks(TG.snowPine,tm,spine,bright);instChunks(TG.cact,tm,cact,bright);
 const rm=SM(0xffffff,.92,0,{map:TEX.rock,normalMap:TEX.rockN});for(const v of[0,1])instChunks(v?GEO.rock2:GEO.rock,rm,rocks.filter(p=>+p.v===v),(p,c)=>{const b=bio(p.x,p.z);c.setHex(b===2?0xc2a37a:b===3?0xc3cbd2:0x8f8a82).multiplyScalar(.8+p.t*.3)});
 instChunks(new T.ConeGeometry(.5,1,6).translate(0,.5,0),SM(0xffffff,.7,0),flowers,(p,c)=>c.setHex([0xff8fb1,0xffe066,0xffffff,0xb48cff][p.t*4|0]),false);
 initGrass();buildVillage();buildShrines();buildSummit();buildChests();buildSky()}
// ── 草（風でゆれる）──
let grass=null;const grassU={value:0};
function initGrass(){const n=QUAL().grass;if(!n){grass=null;return}const bg=new T.BufferGeometry(),w=.045,h=.42;
 bg.setAttribute('position',new T.Float32BufferAttribute([-w,0,0,w,0,0,-w*.7,h*.5,0,w*.7,h*.5,0,0,h,0],3));bg.setAttribute('normal',new T.Float32BufferAttribute([0,1,.3,0,1,.3,0,1,.3,0,1,.3,0,1,.3],3));
 bg.setAttribute('color',new T.Float32BufferAttribute([.3,.38,.22,.3,.38,.22,.6,.68,.45,.6,.68,.45,.85,.88,.65],3));bg.setIndex([0,1,2,1,3,2,2,3,4]);
 const m=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide});m.onBeforeCompile=sh=>{sh.uniforms.uTime=grassU;sh.vertexShader='uniform float uTime;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvec4 gp=instanceMatrix*vec4(0.,0.,0.,1.);float gw=sin(uTime*1.6+gp.x*.31+gp.z*.23)*.55+sin(uTime*3.3+gp.x*1.1+gp.z*.7)*.18;transformed.x+=gw*position.y*.45;transformed.z+=gw*position.y*.25;');sh.fragmentShader=sh.fragmentShader.replace('#include <normal_fragment_begin>','float faceDirection=gl_FrontFacing?1.0:-1.0;vec3 normal=normalize(vNormal);vec3 geometryNormal=normal;')};
 const im=new T.InstancedMesh(bg,m,n);im.count=0;im.frustumCulled=false;im.receiveShadow=true;im.instanceColor=new T.InstancedBufferAttribute(new Float32Array(n*3),3);scene.add(im);grass={im,n,cx:1e9,cz:1e9}}
function grassUpd(){if(!grass)return;const cx=Math.round(P.x/6)*6,cz=Math.round(P.z/6)*6;if(cx===grass.cx&&cz===grass.cz)return;grass.cx=cx;grass.cz=cz;
 const Rr=26,s=Math.sqrt(Math.PI*Rr*Rr/grass.n)*1.05,o=new T.Object3D(),c=new T.Color(),im=grass.im;let k=0;const i0=Math.floor((cx-Rr)/s),i1=Math.ceil((cx+Rr)/s),j0=Math.floor((cz-Rr)/s),j1=Math.ceil((cz+Rr)/s);
 for(let j=j0;j<=j1&&k<grass.n;j++)for(let i=i0;i<=i1&&k<grass.n;i++){const x=(i+hash(i,j*7+1))*s,z=(j+hash(i*3+5,j))*s;if((x-cx)**2+(z-cz)**2>Rr*Rr)continue;const b=bio(x,z);if(b===2||b===3)continue;const h=gh(x,z);if(h<.35||(b===4&&h>18))continue;
  if(Math.hypot(x-VIL.x,z-VIL.z)<VIL.r-3&&(Math.abs(x-VIL.x)<2.4||Math.abs(z-VIL.z)<2.4))continue;const r=hash(i*13,j*17);o.position.set(x,h-.02,z);o.rotation.set(0,r*6.28,0);const sc=.7+r*.7;o.scale.set(1,sc*(b===1?1.2:1),1);o.updateMatrix();im.setMatrixAt(k,o.matrix);
  c.setHex(b===1?0x4a7a2e:b===4?0x7a8a5a:0x6a9a3a).multiplyScalar(.75+hash(i+9,j+3)*.4);im.setColorAt(k,c);k++}
 im.count=k;im.instanceMatrix.needsUpdate=true;im.instanceColor.needsUpdate=true}
// ── 村 ──
function house(x,z,ry,rc){const y=gh(x,z),g=new T.Group(),wm=SM(0xffffff,.92,0,{map:TEX.plaster}),rm=SM(rc,.75,0,{map:TEX.roof});
 const wall=new T.Mesh(GEO.box,wm);wall.scale.set(5,3.4,5);wall.position.y=1.5;const base=new T.Mesh(GEO.box,SM(0xffffff,.95,0,{map:TEX.stone}));base.scale.set(5.3,.6,5.3);base.position.y=.1;
 const roof=new T.Mesh(new T.ConeGeometry(4.4,2.8,4,1),rm);roof.rotation.y=Math.PI/4;roof.position.y=4.6;const door=new T.Mesh(GEO.box,SM(0xffffff,.8,0,{map:TEX.wood}));door.scale.set(1.2,2.1,.2);door.position.set(0,1.05,2.55);
 const chim=new T.Mesh(GEO.box,SM(0xffffff,.9,0,{map:TEX.stone}));chim.scale.set(.6,1.8,.6);chim.position.set(1.3,5.2,-1);g.add(wall,base,roof,door,chim);cast(g);g.traverse(o=>{if(o.isMesh)o.receiveShadow=true});g.position.set(x,y,z);g.rotation.y=ry;scene.add(g);world.occ.push(g);addColR({x,z,hx:2.8,hz:2.8})}
function lamp(x,z){const y=gh(x,z),pm=SM(0x2a2a2e,.5,.8);const post=part(GEO.cyl,pm,.07,2.6,.07,x,y+1.3,z);const box=part(GEO.box,SM(0xffe0a0,.4,0,{emissive:0xffb050,emissiveIntensity:1}),.28,.34,.28,x,y+2.7,z);const cap_=part(GEO.cone4,pm,.26,.2,.26,x,y+2.97,z);cap_.rotation.y=Math.PI/4;scene.add(post,box,cap_);
 const s=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0xffc070,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));s.position.set(x,y+2.7,z);s.scale.setScalar(2);scene.add(s);world.lamps.push({s,box});addCol({x,z,r:.25})}
function npcHuman(o,x,z,face){const H=mkHuman(o);H.position.set(x,gh(x,z),z);H.rotation.y=face;scene.add(H);world.humans.push(H);return H}
function buildVillage(){const cx=VIL.x,cz=VIL.z;
 [[-12,-12,0,0x9a3a2c],[12,-12,0,0x3a5a8a],[-12,12,Math.PI,0x4a6a3a],[12,12,Math.PI,0x7a3a6a],[-16,0,Math.PI/2,0x8a5a2a],[16,0,-Math.PI/2,0x6a3a2a]].forEach(h=>house(cx+h[0],cz+h[1],h[2],h[3]));
 for(const[a,b]of[[-5,-5],[5,-5],[-5,5],[5,5],[-20,-8],[20,8],[0,-21],[0,21]])lamp(cx+a,cz+b);
 const y=gh(cx,cz);for(let k=0;k<8;k++){const a=k/8*6.28;scene.add(part(GEO.rock,SM(0x777068,.9,0),.32,.22,.32,cx+Math.cos(a)*.9,y+.1,cz+Math.sin(a)*.9))}for(let k=0;k<5;k++){const s=part(GEO.cyl,SM(0x4a3222,.9,0),.09,1.3,.09,cx,y+.35,cz);s.rotation.set(1.1,k*1.25,0);scene.add(s)}
 const fire=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0xff8a2d,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));fire.position.set(cx,y+1,cz);fire.scale.setScalar(2.4);scene.add(fire);world.fire=fire;
 const fl=new T.PointLight(0xff9a40,1.6,22,1.6);fl.position.set(cx,y+1.6,cz);scene.add(fl);world.fireL=fl;addCol({x:cx,z:cz,r:.9});
 world.acts.push({x:cx,z:cz,r:3.2,label:'休む',fn:rest});
 const bx=cx+7,bz=cz+3,by=gh(bx,bz),wd=SM(0xffffff,.85,0,{map:TEX.wood});scene.add(part(GEO.box,wd,.15,1.8,.15,bx-.9,by+.9,bz),part(GEO.box,wd,.15,1.8,.15,bx+.9,by+.9,bz),part(GEO.box,wd,2.2,1.2,.12,bx,by+1.6,bz),part(GEO.box,SM(0xf3e8cc,.9,0),.5,.6,.02,bx-.5,by+1.6,bz+.07),part(GEO.box,SM(0xf3e8cc,.9,0),.5,.5,.02,bx+.4,by+1.65,bz+.07));addColR({x:bx,z:bz,hx:1.1,hz:.3});
 world.acts.push({x:bx,z:bz,r:2.6,label:'依頼を見る',fn:board,name:'討伐依頼の掲示板'});
 const ex=cx-6,ez=cz+4;npcHuman({robe:1,cloth:0x4a3a7a,beard:1,hair:0xcfcfcf,staff:1,s:1.1},ex,ez,Math.PI*.8);addCol({x:ex,z:ez,r:.7});
 world.npcs.push({x:ex,z:ez,y:gh(ex,ez)+2.6,name:'長老ポラリス'});world.acts.push({x:ex,z:ez,r:3,label:'話す',fn:talkElder,name:'長老ポラリス'});
 const mx=cx+5,mz=cz-6,my=gh(mx,mz);scene.add(part(GEO.box,SM(0xffffff,.85,0,{map:TEX.wood}),3,1,1.2,mx,my+.5,mz-.8),part(GEO.box,SM(0xd86a8a,.9,0,{side:T.DoubleSide}),3.4,.1,1.8,mx,my+2.7,mz-.8),part(GEO.cyl,SM(0x4a3222,.8,0),.06,2.7,.06,mx-1.6,my+1.35,mz+.05),part(GEO.cyl,SM(0x4a3222,.8,0),.06,2.7,.06,mx+1.6,my+1.35,mz+.05));
 for(let k=0;k<4;k++)scene.add(part(GEO.sph,SM([0xd84a3a,0x5ad86a,0xffd23d,0x8a5ad8][k],.35,0),.14,.17,.14,mx-1+k*.65,my+1.15,mz-.6));addColR({x:mx,z:mz-.8,hx:1.6,hz:.7});
 npcHuman({cloth:0xd86a8a,hair:0x6a3a2a,robe:1,long:1,s:1.0},mx,mz-1.9,0);world.npcs.push({x:mx,z:mz-1.9,y:my+2.5,name:'よろず屋ミオ'});world.acts.push({x:mx,z:mz+.6,r:3,label:'話す',fn:talkShop,name:'よろず屋ミオ'})}
function crystal(col,x,y,z){const m=SM(col,.1,.2,{emissive:col,emissiveIntensity:1.3,transparent:true,opacity:.92}),c=part(GEO.oct,m,.8,1.4,.8,x,y,z);scene.add(c);const s=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));s.position.set(x,y,z);s.scale.setScalar(5);scene.add(s);return[c,s]}
function beam(col,x,y,z){const b=new T.Mesh(new T.CylinderGeometry(.9,.9,160,10,1,true),new T.MeshBasicMaterial({color:col,transparent:true,opacity:.22,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false}));b.position.set(x,y+80,z);scene.add(b);return b}
function buildShrines(){const st=SM(0xffffff,.9,0,{map:TEX.stone});SHR.forEach((s,i)=>{const y=gh(s.x,s.z);for(let k=0;k<8;k++){const a=k/8*Math.PI*2,px=s.x+Math.cos(a)*9,pz=s.z+Math.sin(a)*9,h=k%3===1?2.6:5.2;const pm=part(GEO.box,st,1.1,h,1.1,px,gh(px,pz)+h/2-.3,pz);pm.receiveShadow=true;scene.add(pm);world.occ.push(pm);if(h>3){const tp=part(GEO.box,st,1.4,.35,1.4,px,gh(px,pz)+h-.15,pz);scene.add(tp)}addCol({x:px,z:pz,r:.8})}
 const alt=part(GEO.cyl,st,2.2,.6,2.2,s.x,y+.3,s.z);alt.receiveShadow=true;scene.add(alt);const[c,sp]=crystal(s.col,s.x,y+2.4,s.z);s.cr=c;s.sp=sp;s.beam=beam(s.col,s.x,y,s.z);s.y=y;addCol({x:s.x,z:s.z,r:2.1})})}
function buildSummit(){const y=gh(0,0);SUM.y=y;const b=new T.Mesh(new T.CylinderGeometry(17,17,30,48,1,true),new T.MeshBasicMaterial({color:0xc59bff,transparent:true,opacity:.16,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));b.position.set(0,y+13,0);scene.add(b);world.barrier=b;
 const st=SM(0xffffff,.9,0,{map:TEX.stone,color:0x9a94b0});for(let k=0;k<4;k++){const a=k/4*Math.PI*2+.4,px=Math.cos(a)*11,pz=Math.sin(a)*11,py=gh(px,pz);scene.add(part(GEO.box,st,1.4,3.5,1.4,px,py+1.6,pz));const[c,s]=crystal(SHR[k].col,px,py+4.4,pz);c.scale.multiplyScalar(.6);s.scale.setScalar(3);world['g'+k]=[c,s];addCol({x:px,z:pz,r:1})}
 world.sumBeam=beam(0xffd23d,0,y,0)}
function buildChests(){const R=rng(777);let n=0;const wd=SM(0xffffff,.8,0,{map:TEX.wood}),gd=SM(0xd8a83a,.3,.95);for(let t=0;t<3000&&n<30;t++){const x=(R()-.5)*(SZ-60),z=(R()-.5)*(SZ-60),h=gh(x,z);if(h<.8||nearPad(x,z,4))continue;if(world.chests.some(c=>Math.hypot(c.x-x,c.z-z)<38))continue;
  const g=new T.Group(),base=part(GEO.box,wd,1.2,.7,.8,0,.35,0),lid=new T.Group();lid.add(part(new T.CylinderGeometry(.42,.42,1.2,14,1,false,0,Math.PI).rotateZ(Math.PI/2),wd,1,1,1,0,0,.42),part(GEO.box,gd,.22,.22,.1,0,-.02,.86));lid.position.set(0,.7,-.42);
  g.add(base,lid,part(GEO.box,gd,1.24,.08,.84,0,.62,0),part(GEO.box,gd,.08,.72,.84,-.45,.35,0),part(GEO.box,gd,.08,.72,.84,.45,.35,0));g.position.set(x,h,z);g.rotation.y=R()*6;scene.add(g);
  const id=n++,c={id,x,z,g,lid,b:bio(x,z)};world.chests.push(c);addCol({x,z,r:.7});if(A.ch.includes(id))lid.rotation.x=-1.9;world.acts.push({x,z,r:2.4,label:'開ける',fn:()=>openChest(c),hide:()=>A.ch.includes(id),name:'宝箱'})}}
// ── 空（太陽つき）と環境光 ──
function buildSky(){const u={top:{value:new T.Color(0x3f7fd0)},bot:{value:new T.Color(0xbcd6ea)},sunDir:{value:new T.Vector3(0,1,0)},sunCol:{value:new T.Color(0xfff0d0)},night:{value:0}};
 const mkSky=()=>new T.Mesh(new T.SphereGeometry(450,32,16),new T.ShaderMaterial({uniforms:u,side:T.BackSide,depthWrite:false,fog:false,vertexShader:'varying vec3 vP;void main(){vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
  fragmentShader:'uniform vec3 top;uniform vec3 bot;uniform vec3 sunDir;uniform vec3 sunCol;uniform float night;varying vec3 vP;void main(){vec3 d=normalize(vP);float h=d.y;float t=clamp(h*1.5+.05,0.,1.);vec3 col=mix(bot,top,pow(t,.6));float s=max(dot(d,sunDir),0.);col+=sunCol*(pow(s,900.)*30.*(1.-night)+pow(s,12.)*.35+pow(s,3.)*.12*(1.-night));col=mix(col,bot*.7,clamp(-h*5.,0.,1.));gl_FragColor=vec4(col,1.);\n#include <tonemapping_fragment>\n#include <encodings_fragment>\n}'}));
 world.sky=mkSky();world.skyU=u;scene.add(world.sky);world.envScene=new T.Scene();world.envScene.add(mkSky());
 const R=rng(5),p=new Float32Array(1500*3);for(let k=0;k<1500;k++){const a=R()*Math.PI*2,b=R()*.48*Math.PI+.05;p[k*3]=Math.cos(a)*Math.cos(b)*420;p[k*3+1]=Math.sin(b)*420;p[k*3+2]=Math.sin(a)*Math.cos(b)*420}
 const sg=new T.BufferGeometry();sg.setAttribute('position',new T.BufferAttribute(p,3));world.stars=new T.Points(sg,new T.PointsMaterial({color:0xffffff,size:1.6,sizeAttenuation:false,transparent:true,opacity:0,fog:false,depthWrite:false}));scene.add(world.stars);
 const moon=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0xfff6d8,transparent:true,fog:false,depthWrite:false}));moon.scale.setScalar(36);scene.add(moon);world.moon=moon}
let pmrem=null,envRT=null,envTod=-1;
function updEnv(force){if(!pmrem)return;if(!force&&Math.abs(tod-envTod)<.012)return;envTod=tod;const rt=pmrem.fromScene(world.envScene,0,.1,1000);if(envRT)envRT.dispose();envRT=rt;scene.environment=rt.texture}
// ── プレイヤー ──
function mkPlayer(){const ci=card(),el=elOf(ci),col=EL?.[el]?.c||'#ffffff',H=mkHuman({helm:1,sword:1,shield:1,cape:new T.Color(col).multiplyScalar(.1).getHex(),plume:new T.Color(col).multiplyScalar(.1).getHex(),cloth:0x2a2a36,glow:col});emblem(H,ci);scene.add(H);
 const sh=blob(1.4);P={g:H,sh,ci,el,col,x:0,y:0,z:0,vy:0,face:0,hp:pHp(),mp:100,st:100,inv:0,roll:0,rdx:0,rdz:0,atk:null,ground:true,bob:0,ph:0,mvS:0,spawn:[VIL.x+2,VIL.z+6],lastHurt:0};
 const p=A.pos&&Math.abs(A.pos[0])<HALF?A.pos:P.spawn;P.x=p[0];P.z=p[1];P.y=gh(P.x,P.z);P.face=Math.PI}

function hurt(d,from){if(P.inv>0||deadT>0)return;if(P.roll>0){dnum(P.x,P.y+2.6,P.z,'回避！','#7ff0ff');return}
 P.hp-=d;P.inv=.7;P.lastHurt=performance.now();camShake=.35;snd('hurt');dnum(P.x,P.y+2.4,P.z,Math.round(d),'#ff6b6b');ui.vig.classList.remove('on');void ui.vig.offsetWidth;ui.vig.classList.add('on');
 if(from){const dx=P.x-from.x,dz=P.z-from.z,l=Math.hypot(dx,dz)||1;P.x+=dx/l*.8;P.z+=dz/l*.8}if(P.hp<=0){P.hp=0;die()}}
function die(){deadT=2.6;ui.dead.hidden=false;snd('boom')}
function respawn(){deadT=0;ui.dead.hidden=true;P.x=P.spawn[0];P.z=P.spawn[1];P.y=gh(P.x,P.z);P.hp=pHp();P.mp=100;for(const e of[...ens])if(e.boss)removeEnemy(e);save()}
function gainXp(v){A.xp+=v;let up=0;while(A.xp>=need(A.lv)){A.xp-=need(A.lv);A.lv++;up=1}if(up){P.hp=pHp();P.mp=100;snd('lv');banner(`<b>レベルアップ！</b><small>Lv ${A.lv}　攻撃 ${Math.round(pAtk())}・HP ${Math.round(pHp())}</small>`,'#d8ff2e');burst(P.x,P.y+1.4,P.z,0xd8ff2e,40,8);save()}}
// ── 敵 ──
function spawnEnemy(type,x,z,lv,boss=0,extra={}){const t=ET[type]||ET.slime,b=bio(x,z),night=isNight(),g=boss==='final'?mkFinal():t.mk(extra.col??t.col[b]);
 const sc=boss==='final'?1:boss?{slime:3.6,wolf:2.6,crab:2.4,golem:2.1}[type]||2.5:1;g.scale.setScalar(sc);if(night&&!boss&&type!=='wisp')for(const m of g.userData.mats)m.color.multiplyScalar(.6);
 scene.add(g);const hp=Math.round((30+lv*20+lv*lv*1.5)*t.hp*(boss==='final'?22:boss?12:1)*(night&&!boss?1.3:1));
 const e={type,t,lv,hp,max:hp,atk:(6+lv*3.2)*t.atk*(boss?1.25:1)*(night&&!boss?1.15:1),g,x,z,y:gh(x,z),hx:x,hz:z,face:Math.random()*6,st:'idle',tm:0,cd:1+Math.random(),boss,sc,r:t.r*sc*(boss==='final'?3:1),spd:t.spd*(boss==='final'?.8:boss?1.15:1),
  flash:0,wx:x,wz:z,kx:0,kz:0,ph:Math.random()*6,stag:0,name:boss?extra.name:t.n,sh:blob(t.r*2.4*sc*(boss==='final'?2:1)),...extra};
 ens.push(e);return e}
function removeEnemy(e){scene.remove(e.g);scene.remove(e.sh);e.g.traverse(o=>{if(o.material&&o.material!==MAT.eye&&!Object.values(MAT).includes(o.material))o.material.dispose?.()});const i=ens.indexOf(e);if(i>=0)ens.splice(i,1);if(e.lab){e.lab.remove();e.lab=null}}
function hitEnemy(e,d,kb=1,col='#fff'){if(e.st==='dead')return;const crit=Math.random()<.1;d*=(crit?1.6:1)*(.9+Math.random()*.2)*cl(1+(A.lv-e.lv)*.04,.5,1.5);d=Math.max(1,Math.round(d));e.hp-=d;e.flash=.12;
 dnum(e.x,e.y+(e.g.userData.h||1.5)*e.sc*(e.boss==='final'?.8:1)+.3,e.z,(crit?'💥':'')+d,crit?'#ffd23d':col);burst(e.x,e.y+1,e.z,0xffffff,8,5);snd('hit');hitStop=Math.max(hitStop,.045);camShake=Math.max(camShake,.12);P.mp=Math.min(100,P.mp+2);
 if(!e.boss){const dx=e.x-P.x,dz=e.z-P.z,l=Math.hypot(dx,dz)||1;e.kx=dx/l*7*kb;e.kz=dz/l*7*kb;if(e.st==='wind'||e.st==='chase'||e.st==='idle'){e.stag=.28;e.st='chase'}}e.aggro=1;
 if(e.hp<=0)kill(e)}
function kill(e){e.st='dead';e.tm=0;e.hp=0;const xp=Math.round((6+e.lv*4)*(e.boss==='final'?40:e.boss?12:1));gainXp(xp);const pt=e.boss?0:2+e.lv;if(pt){givePt(pt)}burst(e.x,e.y+1,e.z,0xffe46b,e.boss?80:18,e.boss?14:7);A.kills++;
 if(!e.boss&&A.bt&&A.bt.d===today()&&A.bt.t===e.type&&A.bt.n<A.bt.g){A.bt.n++;if(A.bt.n>=A.bt.g)banner('<b>討伐依頼 達成！</b><small>村の掲示板で報酬を受け取ろう</small>','#ffd23d')}
 if(e.boss==='shrine')shrineClear(e.si);if(e.boss==='final')finalClear();if(!e.boss)dnum(e.x,e.y+2.2,e.z,`+${xp}EXP +${pt}pt`,'#d8ff2e')}
function shrineClear(i){A.sh[i]=1;const s=SHR[i],r=3000+i*1500;givePt(r);s.cr.visible=false;s.sp.visible=false;s.beam.material.color.setHex(0xffffff);s.beam.material.opacity=.07;snd('lv');flashScreen('#ffffff');
 banner(`<b>星のかけらを手に入れた！</b><small>${s.n}　${frags()}/4　+${r.toLocaleString()}pt</small>`,'#'+s.col.toString(16).padStart(6,'0'),3200);if(frags()>=4)setTimeout(()=>banner('<b>星見の山の封印が解けた…</b><small>中央の山の頂上へ向かおう</small>','#ffd23d',3500),3300);P.spawn=[s.x+3,s.z+12];save()}
function finalClear(){A.clear=1;givePt(10000);save();flashScreen('#ffffff');snd('lv');setTimeout(()=>{talk([['','星喰らいは光の粒になって、夜空へ還っていった。'],['','4つのかけらは一つに集まり、大地の空に新しい星座が生まれた。'],['長老ポラリス','（遠くの村から、たき火の歌が聞こえる…）'],['','── ほしくず冒険記 クリア！　報酬 10,000pt ──'],['','このあとも自由に冒険できます。討伐依頼や宝探しを楽しもう！']])},1200)}
function isNight(){return tod<.22||tod>.78}
// ── 演出 ──
const PCOUNT=700;let pts,pPos,pCol,pV,pL;
function initFx(){const g=new T.BufferGeometry();pPos=new Float32Array(PCOUNT*3);pCol=new Float32Array(PCOUNT*3);pV=new Float32Array(PCOUNT*3);pL=new Float32Array(PCOUNT);pPos.fill(-999);g.setAttribute('position',new T.BufferAttribute(pPos,3));g.setAttribute('color',new T.BufferAttribute(pCol,3));
 pts=new T.Points(g,new T.PointsMaterial({size:.45,vertexColors:true,map:MAT.dotTex,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));pts.frustumCulled=false;scene.add(pts);pts.userData.c=[]}
let pI=0;function burst(x,y,z,col,n,sp){const c=new T.Color(col);for(let k=0;k<n;k++){const i=pI=(pI+1)%PCOUNT;pPos[i*3]=x;pPos[i*3+1]=y;pPos[i*3+2]=z;const a=Math.random()*6.28,b=Math.random()*2-1,s=sp*(.3+Math.random()*.7);pV[i*3]=Math.cos(a)*s*Math.sqrt(1-b*b);pV[i*3+1]=Math.abs(b)*s+2;pV[i*3+2]=Math.sin(a)*s*Math.sqrt(1-b*b);pL[i]=.5+Math.random()*.5;pCol[i*3]=c.r;pCol[i*3+1]=c.g;pCol[i*3+2]=c.b}}
function updFx(dt){for(let i=0;i<PCOUNT;i++){if(pL[i]<=0)continue;pL[i]-=dt;if(pL[i]<=0){pPos[i*3+1]=-999;continue}pV[i*3+1]-=9*dt;pPos[i*3]+=pV[i*3]*dt;pPos[i*3+1]+=pV[i*3+1]*dt;pPos[i*3+2]+=pV[i*3+2]*dt;const f=Math.pow(.05,dt);pCol[i*3]*=f;pCol[i*3+1]*=f;pCol[i*3+2]*=f}
 pts.geometry.attributes.position.needsUpdate=true;pts.geometry.attributes.color.needsUpdate=true;
 for(let k=fx.length-1;k>=0;k--){const f=fx[k];f.t+=dt;const u=f.t/f.d;if(u>=1){scene.remove(f.m);f.m.geometry.dispose?.();fx.splice(k,1);continue}f.up?.(u,f.m)}}
function slash(ang,col,big){const len=big?Math.PI*2:2.1,g=new T.RingGeometry(1.1,big?3.7:3.4,28,1,0,len),m=new T.Mesh(g,new T.MeshBasicMaterial({color:col,transparent:true,opacity:.85,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));
 m.rotation.order='YXZ';m.rotation.y=ang;m.rotation.x=-Math.PI/2;m.rotation.z=Math.PI/2-len/2;m.position.set(P.x,P.y+1.1,P.z);scene.add(m);fx.push({m,t:0,d:.2,up:(u,o)=>{o.material.opacity=.85*(1-u);o.scale.setScalar(1+u*.15)}})}
function ring(x,y,z,col,r1,d){const m=new T.Mesh(new T.RingGeometry(.8,1,40).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));m.position.set(x,y+.2,z);scene.add(m);fx.push({m,t:0,d,up:(u,o)=>{o.scale.setScalar(.5+u*r1);o.material.opacity=1-u}})}
function pillar(x,z,col){const y=gh(x,z),m=new T.Mesh(new T.CylinderGeometry(.5,.5,30,8,1,true),new T.MeshBasicMaterial({color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));m.position.set(x,y+15,z);scene.add(m);fx.push({m,t:0,d:.45,up:(u,o)=>{o.material.opacity=1-u;o.scale.set(1+u*2,1,1+u*2)}})}
function tele(x,z,r,d,cb,col=0xff3b4e){const y=gh(x,z),g=new T.Group(),o=new T.Mesh(new T.RingGeometry(r*.94,r,48).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:col,transparent:true,opacity:.9,depthWrite:false,side:T.DoubleSide})),i=new T.Mesh(new T.CircleGeometry(r,40).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:col,transparent:true,opacity:.28,depthWrite:false,side:T.DoubleSide}));
 g.add(o,i);g.position.set(x,y+.15,z);scene.add(g);teles.push({g,i,t:0,d,cb,x,z,r})}
function updTele(dt){for(let k=teles.length-1;k>=0;k--){const t=teles[k];t.t+=dt;t.i.scale.setScalar(Math.min(1,t.t/t.d));if(t.t>=t.d){scene.remove(t.g);teles.splice(k,1);t.cb?.(t)}}}
function aoeHitsPlayer(t,dmg,from){if(Math.hypot(P.x-t.x,P.z-t.z)<t.r+.4&&P.y<gh(P.x,P.z)+2.5)hurt(dmg,from||t)}
function dnum(x,y,z,txt,col){const d=document.createElement('div');d.className='adn';d.textContent=txt;d.style.color=col;ui.hud.append(d);dnums.push({d,x,y,z,t:0})}
function updDnum(dt){const v=new T.Vector3(),W=R.domElement.clientWidth,Hh=R.domElement.clientHeight;for(let k=dnums.length-1;k>=0;k--){const n=dnums[k];n.t+=dt;if(n.t>.9){n.d.remove();dnums.splice(k,1);continue}v.set(n.x,n.y+n.t*1.4,n.z).project(cam);if(v.z>1){n.d.style.display='none';continue}n.d.style.display='';n.d.style.transform=`translate(${(v.x*.5+.5)*W}px,${(-v.y*.5+.5)*Hh}px) translate(-50%,-50%) scale(${n.t<.12?1+(.12-n.t)*4:1})`;n.d.style.opacity=n.t>.6?(.9-n.t)/.3:1}}
function banner(h,col='#fff',ms=2400){const b=document.createElement('div');b.className='abn';b.style.setProperty('--c',col);b.innerHTML=h;ui.hud.append(b);setTimeout(()=>b.remove(),ms)}
function flashScreen(c){ui.flash.style.background=c;ui.flash.animate([{opacity:.9},{opacity:0}],700)}
// ── 弾 ──
function shoot(o){const m=new T.Mesh(GEO.sph,new T.MeshBasicMaterial({color:o.col}));m.scale.setScalar(o.size||.35);const s=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:o.col,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));s.scale.setScalar(3.2);m.add(s);
 m.position.set(o.x,o.y,o.z);scene.add(m);projs.push({...o,m,life:o.life||3,hit:new Set()})}
function updProj(dt){for(let k=projs.length-1;k>=0;k--){const p=projs[k];p.life-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;if(p.grav)p.vy-=p.grav*dt;p.m.position.set(p.x,p.y,p.z);let end=p.life<=0||p.y<gh(p.x,p.z)-.2;
  if(p.from==='p'){for(const e of ens){if(e.st==='dead'||p.hit.has(e))continue;const hy=e.y+(e.boss==='final'?7:1);if(Math.hypot(e.x-p.x,e.z-p.z)<e.r+.6&&Math.abs(hy-p.y)<(e.boss==='final'?5:2.5)){if(p.pierce){if(!p.tick||p.tk<=0){hitEnemy(e,p.dmg,.2,p.tc);p.hit.add(e);setTimeout(()=>p.hit.delete(e),200)}}else{end=true;break}}}}
  else if(Math.hypot(P.x-p.x,P.z-p.z)<.8&&Math.abs(P.y+1.2-p.y)<1.4){hurt(p.dmg,p);end=true}
  if(end){if(p.aoe){burst(p.x,p.y,p.z,p.col,30,9);ring(p.x,gh(p.x,p.z),p.z,p.col,p.aoe*2,.4);if(p.from==='p'){snd('boom');for(const e of ens)if(e.st!=='dead'&&Math.hypot(e.x-p.x,e.z-p.z)<p.aoe+e.r)hitEnemy(e,p.dmg,1.2,p.tc)}}else burst(p.x,p.y,p.z,p.col,8,4);scene.remove(p.m);projs.splice(k,1)}}}
// ── 入力 ──
function press(b){if(paused||deadT>0)return;if(talkQ){nextTalk();return}
 if(b==='atk')attack();else if(b==='dodge')dodge();else if(b==='mag')magic();else if(b==='jump'){if(P.ground&&!P.atk){P.vy=11;P.ground=false}}else if(b==='act'){const a=nearAct();a?.fn()}else if(b==='pot')potion()}
function attack(){if(P.roll>0)return;if(P.atk){if(P.atk.t>P.atk.d*.35&&P.atk.i<2)P.atk.q=1;return}startSwing(0)}
function startSwing(i){const d=[.3,.3,.46][i];P.atk={i,t:0,d,q:0,hit:false};if(P.st>8)P.st-=4;const tg=nearestEnemy(7);if(tg){P.face=Math.atan2(tg.x-P.x,tg.z-P.z);const dd=Math.hypot(tg.x-P.x,tg.z-P.z)-tg.r-1.6;if(dd>0){const s=Math.min(1.4,dd);P.x+=Math.sin(P.face)*s;P.z+=Math.cos(P.face)*s}}snd('swing');slash(P.face,i===2?0xffe46b:0xffffff,i===2)}
function nearestEnemy(r){let b=null,bd=r;for(const e of ens){if(e.st==='dead')continue;const d=Math.hypot(e.x-P.x,e.z-P.z)-e.r;if(d<bd){bd=d;b=e}}return b}
function dodge(){if(P.roll>0||P.st<22)return;P.st-=22;P.atk=null;let dx=Math.sin(P.face),dz=Math.cos(P.face);const mv=moveVec();if(mv){dx=mv[0];dz=mv[1];P.face=Math.atan2(dx,dz)}P.rdx=dx;P.rdz=dz;P.roll=.38;P.inv=Math.max(P.inv,.42);snd('roll')}
function magic(){if(P.mp<35||P.roll>0)return;P.mp-=35;snd('mag');const e=P.el,atk=pAtk(),col=new T.Color(EL?.[e]?.c||'#fff').getHex(),tc=EL?.[e]?.c||'#fff';const tg=nearestEnemy(16);if(tg)P.face=Math.atan2(tg.x-P.x,tg.z-P.z);const fx_=Math.sin(P.face),fz=Math.cos(P.face);
 if(e==='fire')shoot({from:'p',x:P.x+fx_,y:P.y+1.3,z:P.z+fz,vx:fx_*26,vy:tg?(tg.y+1-(P.y+1.3))/Math.max(.3,Math.hypot(tg.x-P.x,tg.z-P.z)/26):0,vz:fz*26,col,dmg:atk*2.3,aoe:3.2,size:.5,tc});
 else if(e==='water'){ring(P.x,P.y,P.z,col,12,.45);burst(P.x,P.y+.5,P.z,col,40,10);for(const en of ens)if(en.st!=='dead'&&Math.hypot(en.x-P.x,en.z-P.z)<6.5+en.r)hitEnemy(en,atk*1.7,2.2,tc)}
 else if(e==='wood'){const h=pHp()*.3;P.hp=Math.min(pHp(),P.hp+h);dnum(P.x,P.y+2.8,P.z,'+'+Math.round(h),'#55d873');ring(P.x,P.y,P.z,col,8,.5);burst(P.x,P.y+1,P.z,col,40,6);for(const en of ens)if(en.st!=='dead'&&Math.hypot(en.x-P.x,en.z-P.z)<4.5+en.r)hitEnemy(en,atk*1.3,1,tc)}
 else if(e==='light'){const l=ens.filter(en=>en.st!=='dead'&&Math.hypot(en.x-P.x,en.z-P.z)<15).sort((a,b)=>Math.hypot(a.x-P.x,a.z-P.z)-Math.hypot(b.x-P.x,b.z-P.z)).slice(0,4);if(!l.length)pillar(P.x+fx_*5,P.z+fz*5,col);l.forEach((en,k)=>setTimeout(()=>{if(en.st==='dead'||!run)return;pillar(en.x,en.z,col);burst(en.x,en.y+1,en.z,col,20,8);hitEnemy(en,atk*1.9,.6,tc)},k*110))}
 else shoot({from:'p',x:P.x+fx_,y:P.y+1.3,z:P.z+fz,vx:fx_*11,vy:0,vz:fz*11,col,dmg:atk*.7,pierce:1,life:1.6,size:.7,tc})}
function potion(){if(A.pot<=0||P.hp>=pHp())return;A.pot--;const h=pHp()*.5;P.hp=Math.min(pHp(),P.hp+h);dnum(P.x,P.y+2.8,P.z,'+'+Math.round(h),'#55d873');burst(P.x,P.y+1,P.z,0x55d873,24,5);snd('coin');save()}
function moveVec(){let x=joy.x,y=joy.y;if(keys.KeyA||keys.ArrowLeft)x-=1;if(keys.KeyD||keys.ArrowRight)x+=1;if(keys.KeyW||keys.ArrowUp)y+=1;if(keys.KeyS||keys.ArrowDown)y-=1;const l=Math.hypot(x,y);if(l<.12)return null;const s=Math.min(1,l);x/=l;y/=l;
 const fx_=-Math.sin(camYaw),fz=-Math.cos(camYaw),rx=Math.cos(camYaw),rz=-Math.sin(camYaw);return[(fx_*y+rx*x)*s,(fz*y+rz*x)*s]}
function nearAct(){let b=null,bd=9;for(const a of world.acts){if(a.hide?.())continue;const d=Math.hypot(a.x-P.x,a.z-P.z);if(d<a.r&&d<bd){bd=d;b=a}}return b}
// ── 会話 ──
function talk(lines,choices){talkQ={lines:[...lines],choices};showTalk()}
function showTalk(){const q=talkQ;if(!q)return;const l=q.lines[0];ui.talk.hidden=false;ui.talk.querySelector('b').textContent=l[0];ui.talk.querySelector('b').hidden=!l[0];ui.talk.querySelector('p').textContent=l[1];const ch=ui.talk.querySelector('.ach');ch.replaceChildren();
 if(q.lines.length===1&&q.choices){for(const[t,fn]of q.choices){const b=document.createElement('button');b.type='button';b.innerHTML=t;b.onclick=ev=>{ev.stopPropagation();talkQ=null;ui.talk.hidden=true;fn?.()};ch.append(b)}}}
function nextTalk(){if(!talkQ)return;if(talkQ.lines.length===1&&talkQ.choices)return;talkQ.lines.shift();if(!talkQ.lines.length){talkQ=null;ui.talk.hidden=true;return}showTalk()}
function talkElder(){const n='長老ポラリス';if(!A.q){A.q=1;save();return talk([[n,'おお、よく来たね。召喚士さん。'],[n,'この大地には、空から落ちた4つの「星のかけら」が眠っておる。'],[n,'だが、かけらの力に引き寄せられて、祠には守護者が棲みついてしまった…'],[n,'4つの祠の守護者を倒して、かけらを取り戻しておくれ。'],[n,'そろえば、中央の「星見の山」の封印が解けるはずじゃ。'],[n,'祠は空へ伸びる光の柱が目印じゃ。☰の地図でも確かめられるよ。'],[n,'おすすめは 花畑→深緑→砂塵→氷晶 の順。夜は魔物が強くなるから気をつけての。']])}
 if(A.clear)return talk([[n,'ありがとう、星の勇者よ。'],[n,'空の新しい星座は、そなたの名で呼ばれておるそうじゃ。'],[n,'掲示板の依頼も、ときどき見ておくれ。']]);
 const f=frags();if(f>=4)return talk([[n,'4つそろったね！'],[n,'星見の山の頂上へ。…何か大きなものが待っておる。準備をしてから行きなさい。']]);
 const nx=SHR.find((s,i)=>!A.sh[i]);talk([[n,`かけらは今 ${f}/4 じゃ。`],[n,`次は「${nx.n}」がよいじゃろう（推奨 Lv${nx.lv}）。`],[n,'たき火で休めば、HPが回復して記録もされるよ。']])}
function talkShop(){const n='よろず屋ミオ';talk([[n,`いらっしゃいませ！ 回復薬（HP50%回復）は1つ 100pt です。（所持 ${A.pot}/10・${(stats.pt||0).toLocaleString()}pt）`]],[['1つ買う（100pt）',()=>buyPot(1)],['5つ買う（500pt）',()=>buyPot(5)],['やめる',null]])}
function buyPot(n){n=Math.min(n,10-A.pot);if(n<=0)return talk([['よろず屋ミオ','もう持ちきれないみたいです！（最大10個）']]);if((stats.pt||0)<n*100)return talk([['よろず屋ミオ','ptが足りないみたいです…']]);stats.pt-=n*100;A.pot+=n;snd('coin');save();talk([['よろず屋ミオ',`まいどあり！ 回復薬 ${A.pot}個になりました。`]])}
function board(){const d=today();if(!A.bt||A.bt.d!==d){const ks=['slime','wolf','crab','golem'],l=A.lv,t=l<6?'slime':l<11?ks[Math.random()*2|0]:l<16?ks[Math.random()*3|0]:ks[Math.random()*4|0];A.bt={d,t,n:0,g:8,r:150+A.lv*30,got:0};save()}
 const b=A.bt,nm=ET[b.t].n;if(b.got)return talk([['掲示板','今日の依頼はもう完了しています。また明日！']]);
 if(b.n>=b.g)return talk([['掲示板',`【達成】${nm}を${b.g}体たおした！ 報酬 ${b.r}pt`]],[[`報酬を受け取る`,()=>{b.got=1;givePt(b.r);snd('coin');save();banner(`<b>依頼報酬 +${b.r}pt</b>`,'#ffd23d')}]]);
 talk([['掲示板',`【今日の討伐依頼】${nm}を${b.g}体たおす（${b.n}/${b.g}）　報酬 ${b.r}pt`]])}
function rest(){talk([['たき火','あたたかい火だ。ひと休みしよう。']],[['休む（回復＆記録）',()=>{P.hp=pHp();P.mp=100;P.spawn=[VIL.x+2,VIL.z+6];save();banner('<b>HPが回復した</b><small>記録しました</small>','#55d873')}],[isNight()?'朝まで休む':'夜まで休む',()=>{tod=isNight()?.3:.82;P.hp=pHp();P.mp=100;save();flashScreen('#000')}],['やめる',null]])}
function openChest(c){if(A.ch.includes(c.id))return;A.ch.push(c.id);c.lid.rotation.x=-1.9;const v=[120,260,420,650,900][c.b]+Math.round(Math.random()*80),pot=Math.random()<.35&&A.pot<10;givePt(v);if(pot)A.pot++;snd('coin');burst(c.x,gh(c.x,c.z)+1,c.z,0xffd23d,30,6);
 banner(`<b>宝箱 +${v}pt${pot?'・回復薬':''}</b><small>宝箱 ${A.ch.length}/${world.chests.length}</small>`,'#ffd23d');save()}
// ── 1フレーム ──
function step(dt){if(world.fire){world.fire.scale.setScalar(2.2+Math.sin(performance.now()*.02)*.3)}
 tod=(tod+dt/480)%1;dayNight();if(deadT>0){deadT-=dt;if(deadT<=0)respawn();return}
 const mv=talkQ?null:moveVec();P.inv=Math.max(0,P.inv-dt);P.st=Math.min(100,P.st+dt*(P.roll>0?0:26));P.mp=Math.min(100,P.mp+dt*4);
 let sp=0;if(P.roll>0){P.roll-=dt;sp=15;P.x+=P.rdx*sp*dt;P.z+=P.rdz*sp*dt}
 else if(P.atk){const a=P.atk;a.t+=dt;if(!a.hit&&a.t>a.d*.35){a.hit=true;const rr=a.i===2?3.9:3.4,arc=a.i===2?7:1.05;for(const e of ens){if(e.st==='dead')continue;const dx=e.x-P.x,dz=e.z-P.z,d=Math.hypot(dx,dz);if(d>rr+e.r)continue;let da=Math.atan2(dx,dz)-P.face;da=Math.atan2(Math.sin(da),Math.cos(da));if(Math.abs(da)<arc||d<e.r+.6)hitEnemy(e,pAtk()*[1,1.1,1.7][a.i],a.i===2?1.6:.8)}}
  if(a.t>=a.d){if(a.q)startSwing(a.i+1);else P.atk=null}else if(mv){P.x+=mv[0]*1.2*dt;P.z+=mv[1]*1.2*dt}}
 else if(mv){sp=7.2;P.x+=mv[0]*sp*dt;P.z+=mv[1]*sp*dt;const tf=Math.atan2(mv[0],mv[1]);let da=tf-P.face;da=Math.atan2(Math.sin(da),Math.cos(da));P.face+=da*Math.min(1,dt*14)}
 // 地形
 const g0=gh(P.x,P.z);if(g0<-1.1||Math.abs(P.x)>HALF-12||Math.abs(P.z)>HALF-12){const px=P.x,pz=P.z;P.x=P.px??P.x;P.z=P.pz??P.z;if(g0<-1.1&&Math.hypot(px-P.x,pz-P.z)>0&&warnT<=0){dnum(P.x,P.y+2.6,P.z,'深い水…','#7fd8ff');warnT=2}}
 collide(P,.45);if(!A.clear&&frags()<4){const d=Math.hypot(P.x,P.z);if(d<17.5){P.x*=17.6/d;P.z*=17.6/d;if(warnT<=0){banner(`<b>封印されている…</b><small>星のかけら ${frags()}/4</small>`,'#c59bff');warnT=3}}}warnT-=dt;
 const gy=gh(P.x,P.z);if(P.y>gy+.05||P.vy>0){P.vy-=30*dt;P.y+=P.vy*dt;P.ground=false;if(P.y<=gy){P.y=gy;P.vy=0;P.ground=true}}else{P.y=gy;P.vy=0;P.ground=true}P.px=P.x;P.pz=P.z;
 // 見た目
 P.mvS=lerp(P.mvS,sp>3&&!P.roll?1:0,Math.min(1,dt*10));P.ph+=dt*11*P.mvS;const H=P.g;H.position.set(P.x,P.y,P.z);H.rotation.y=P.face;P.sh.position.set(P.x,gy+.06,P.z);H.visible=!(P.inv>.5&&!(P.roll>0)&&(P.inv*20|0)%2);
 animHuman(H,{mv:P.mvS,ph:P.ph,t:performance.now()/1000,air:!P.ground,atk:P.atk?{i:P.atk.i,u:P.atk.t/P.atk.d}:null,roll:P.roll>0?P.roll/.38:0,hurt:P.inv-.6});
 grassU.value=performance.now()/1000;grassUpd();const wn=world.water.material.normalMap;if(wn)wn.offset.set(grassU.value*.012,grassU.value*.007);
 for(const h of world.humans)animHuman(h,{t:grassU.value});
 // 敵の出現と消去
 spawnLoop(dt);updEnemies(dt);updProj(dt);updTele(dt);updFx(dt);
 // 祠と山
 SHR.forEach((s,i)=>{if(s.cr.visible){s.cr.rotation.y+=dt;s.cr.position.y=s.y+2.4+Math.sin(performance.now()*.002+i)*.25}s.beam.visible=!A.sh[i];
  if(!A.sh[i]&&!s.boss&&deadT<=0&&Math.hypot(P.x-s.x,P.z-s.z)<15){s.boss=spawnEnemy(s.bt,s.x,s.z-5,s.lv,'shrine',{name:s.bn,si:i,col:s.col,el:s.el});banner(`<b>${s.bn}</b><small>${s.n}の守護者　Lv${s.lv}</small>`,'#ff3b4e',2600);snd('boom')}
  if(s.boss&&(s.boss.st==='dead'||!ens.includes(s.boss)))s.boss=null;
  if(s.boss&&Math.hypot(P.x-s.x,P.z-s.z)>48){removeEnemy(s.boss);s.boss=null}});
 const open=frags()>=4;world.barrier.visible=!open&&!A.clear;world.sumBeam.visible=open&&!A.clear;for(let k=0;k<4;k++){const[c,s]=world['g'+k];c.visible=s.visible=!!A.sh[k];c.rotation.y+=dt}
 if(open&&!A.clear&&!world.fin&&deadT<=0&&Math.hypot(P.x,P.z)<12){world.fin=spawnEnemy('wisp',0,-4,FINAL.lv,'final',{name:FINAL.bn,r:3.2});banner(`<b>${FINAL.bn}</b><small>星を喰らう災厄　Lv${FINAL.lv}</small>`,'#c59bff',3000);snd('boom');flashScreen('#9a5cff')}
 if(world.fin&&(!ens.includes(world.fin)||world.fin.st==='dead'))world.fin=null;if(world.fin&&Math.hypot(P.x,P.z)>40){removeEnemy(world.fin);world.fin=null}
 // 行動ボタン
 const a=nearAct();ui.act.hidden=!a||!!talkQ;if(a)ui.act.textContent=a.label;
 saveT+=dt;if(saveT>25){saveT=0;save()}}
function daylight(){return ss(.18,.32,tod)*(1-ss(.7,.84,tod))}
const SKY={day:[0x2f6fc8,0xb8d2e8],dusk:[0x30387a,0xff9a5e],night:[0x02040c,0x0a1028]};
const _sd=new T.Vector3(),_md=new T.Vector3(),_c1=new T.Color(),_c2=new T.Color();
function dayNight(){const L=daylight(),dusk=Math.max(0,1-Math.abs(tod-.76)/.07,1-Math.abs(tod-.24)/.07),top=_c1.setHex(SKY.night[0]).lerp(new T.Color(SKY.day[0]),L),bot=_c2.setHex(SKY.night[1]).lerp(new T.Color(SKY.day[1]),L);
 if(dusk>0){top.lerp(new T.Color(SKY.dusk[0]),dusk*.6);bot.lerp(new T.Color(SKY.dusk[1]),dusk*.8)}const u=world.skyU;u.top.value.copy(top);u.bot.value.copy(bot);scene.fog.color.copy(bot);scene.fog.density=.0042+(1-L)*.003;
 const a=tod*Math.PI*2-Math.PI/2,up=Math.sin(a),sd=_sd.set(Math.cos(a)*.85,up,.45).normalize(),md=_md.set(-sd.x,Math.max(.35,-sd.y),sd.z).normalize(),day=up>0.02,dir=day?sd:md;
 u.sunDir.value.copy(dir);u.night.value=1-L;u.sunCol.value.setHex(dusk>.2?0xffa060:day?0xfff2d8:0x8fa0d0);
 const sun=world.sun;sun.position.set(P.x+dir.x*90,P.y+dir.y*90,P.z+dir.z*90);sun.target.position.set(P.x,P.y,P.z);sun.target.updateMatrixWorld();
 sun.intensity=day?.25+2.6*ss(.02,.25,up):.32;sun.color.setHex(day?(dusk>.2?0xffb070:0xfff0dc):0x9fb4ff);
 world.hemi.intensity=.18+L*.5;world.hemi.color.setHex(L>.5?0xcfe3ff:0x6a7ab0);R.toneMappingExposure=.75+L*.35;
 world.stars.material.opacity=(1-L);world.moon.material.opacity=day?0:(1-L)*.95;world.moon.position.set(cam.position.x+md.x*300,cam.position.y+md.y*300,cam.position.z+md.z*300);world.sky.position.copy(cam.position);world.stars.position.copy(cam.position);
 const nt=1-L,fl=Math.sin(performance.now()*.013)*.15+Math.sin(performance.now()*.031)*.1;for(const l of world.lamps){l.s.material.opacity=.15+nt*.85;l.box.material.emissiveIntensity=.3+nt*2}if(world.fireL)world.fireL.intensity=(1.2+nt*2.2)*(1+fl);
 world.water.material.color.setHex(L>.5?0x1d4a63:0x0c1a33);updEnv()}
function applyQual(){if(!R)return;const q=QUAL();R.setPixelRatio(Math.min(devicePixelRatio||1,A.qual));R.shadowMap.enabled=!!q.sh;const s=world.sun;s.castShadow=!!q.sh;if(q.sh&&s.shadow.mapSize.x!==q.sh){s.shadow.mapSize.set(q.sh,q.sh);s.shadow.map?.dispose();s.shadow.map=null}
 scene.traverse(o=>{if(o.material){for(const m of[].concat(o.material))m.needsUpdate=true}});if(P?.sh)P.sh.visible=!q.sh;for(const e of ens)if(e.sh)e.sh.visible=!q.sh;
 if(grass){scene.remove(grass.im);grass.im.geometry.dispose();grass=null}initGrass();resize()}

function spawnLoop(dt){world.spT=(world.spT||0)-dt;for(const e of[...ens]){if(!e.boss&&Math.hypot(e.x-P.x,e.z-P.z)>85)removeEnemy(e)}
 const cap=isNight()?16:13;if(world.spT>0||ens.filter(e=>!e.boss).length>=cap)return;world.spT=.6;
 for(let t=0;t<6;t++){const a=Math.random()*Math.PI*2,d=28+Math.random()*30,x=P.x+Math.cos(a)*d,z=P.z+Math.sin(a)*d;if(Math.abs(x)>HALF-20||Math.abs(z)>HALF-20)continue;const h=gh(x,z);if(h<.3||nearPad(x,z,10)||Math.hypot(x-VIL.x,z-VIL.z)<VIL.r+20)continue;
  const b=bio(x,z),tb=SPAWN[b],type=isNight()&&Math.random()<.3?'wisp':tb[Math.random()*tb.length|0],[lo,hi]=BLV[b],lv=lo+(Math.random()*(hi-lo+1)|0);const n=type==='wisp'?1:1+(Math.random()*2|0);for(let k=0;k<n;k++)spawnEnemy(type,x+k*2,z+k*1.5,lv);break}}
function updEnemies(dt){const now=performance.now()/1000;for(let k=ens.length-1;k>=0;k--){const e=ens[k];if(!ens.includes(e))continue;const g=e.g,u=g.userData,dx=P.x-e.x,dz=P.z-e.z,d=Math.hypot(dx,dz);e.tm+=dt;
 if(e.st==='dead'){g.scale.setScalar(e.sc*Math.max(.01,1-e.tm*2.5));if(e.tm>.45)removeEnemy(e);continue}
 e.flash=Math.max(0,e.flash-dt);for(const m of u.mats){if(m.emissive)m.emissive.setHex(e.flash>0?0xffffff:e.st==='wind'?0x661010:(e.boss==='final'?0x5a2aa0:0))}
 if(e.stag>0){e.stag-=dt}e.x+=e.kx*dt;e.z+=e.kz*dt;e.kx*=Math.pow(.02,dt);e.kz*=Math.pow(.02,dt);
 if(e.boss)bossAI(e,dt,d,dx,dz);else if(e.stag<=0)mobAI(e,dt,d,dx,dz);
 if(e.boss!=='final'){const o={x:e.x,z:e.z};collide(o,e.r*.7);e.x=o.x;e.z=o.z;if(gh(e.x,e.z)<-.6){e.x-=e.kx*dt*2;e.z-=e.kz*dt*2}}
 if(!e.jump)e.y=gh(e.x,e.z);g.position.set(e.x,e.y,e.z);let da=e.face-g.rotation.y;da=Math.atan2(Math.sin(da),Math.cos(da));g.rotation.y+=da*Math.min(1,dt*8);e.sh.position.set(e.x,gh(e.x,e.z)+.07,e.z);
 // 動き
 const mv=e.mv||0;e.ph+=dt*(4+mv*8);if(u.legs)u.legs.forEach((l,i)=>l.rotation.x=Math.sin(e.ph+(i%2?Math.PI:0))*.6*mv);if(u.body&&e.type==='slime')u.body.scale.set(.8+Math.sin(e.ph*1.4)*.06,.6-Math.sin(e.ph*1.4)*.06,.8+Math.sin(e.ph*1.4)*.06);
 if(e.type==='wisp'&&e.boss!=='final')u.body.position.y=1.7+Math.sin(e.ph)*.25;if(u.arms)u.arms.forEach((a,i)=>a.rotation.x=e.st==='wind'?-2.2:Math.sin(e.ph+(i?Math.PI:0))*.4*mv);if(u.claws)u.claws.forEach(c=>c.rotation.y=e.st==='wind'?.6:0);
 if(u.rings){u.rings[0].rotation.x=now*.7;u.rings[0].rotation.y=now*.4;u.rings[1].rotation.z=now*.6;u.rings[1].rotation.x=1+now*.3;u.shards.forEach((s,i)=>{const a=now*1.2+i/6*Math.PI*2;s.position.set(Math.cos(a)*6.5,7+Math.sin(now*2+i)*1.2,Math.sin(a)*6.5);s.rotation.y=now*3});u.body.rotation.y=now*.3;u.body.rotation.x=now*.2}
 if(e.st==='wind'&&!e.boss)g.scale.setScalar(e.sc*(1+Math.sin(e.tm*40)*.04))}}
function mobAI(e,dt,d,dx,dz){const t=e.t,night=isNight(),aggroR=(night?20:15);e.mv=0;
 if(!e.aggro&&d<aggroR&&deadT<=0)e.aggro=1;if(e.aggro&&(d>40||deadT>0))e.aggro=0;
 if(!e.aggro){if(Math.hypot(e.wx-e.x,e.wz-e.z)<1||e.tm>6){e.wx=e.hx+(Math.random()-.5)*16;e.wz=e.hz+(Math.random()-.5)*16;e.tm=0}const wx=e.wx-e.x,wz=e.wz-e.z,l=Math.hypot(wx,wz);if(l>1){e.x+=wx/l*t.spd*.35*dt;e.z+=wz/l*t.spd*.35*dt;e.face=Math.atan2(wx,wz);e.mv=.4}return}
 e.cd-=dt;if(e.st==='wind'){e.face=Math.atan2(dx,dz);if(e.tm>=.55){e.st='chase';e.cd=1.2+Math.random()*.8;if(t.ranged){shoot({from:'e',x:e.x,y:e.y+1.7,z:e.z,vx:dx/d*12,vy:(P.y+1.2-(e.y+1.7))/(d/12),vz:dz/d*12,col:0xb08cff,dmg:e.atk,size:.35})}
  else{let da=Math.atan2(dx,dz)-e.face;if(d<t.rng+.9)hurt(e.atk*(.85+Math.random()*.3),e);if(e.type==='wolf'){e.kx=dx/d*9;e.kz=dz/d*9}}}return}
 e.face=Math.atan2(dx,dz);const want=t.ranged?8:t.rng*.8;if(d>want){e.x+=dx/d*t.spd*dt;e.z+=dz/d*t.spd*dt;e.mv=1}else if(t.ranged&&d<5){e.x-=dx/d*t.spd*.7*dt;e.z-=dz/d*t.spd*.7*dt;e.mv=.6}
 if(d<(t.ranged?14:t.rng+.6)&&e.cd<=0){e.st='wind';e.tm=0}}
function bossAI(e,dt,d,dx,dz){e.mv=0;if(deadT>0)return;e.face=Math.atan2(dx,dz);e.cd-=dt;const fin=e.boss==='final',hpR=e.hp/e.max,spd=e.spd*(hpR<.5?1.25:1);
 if(e.jump){e.jt+=dt;const u=e.jt/e.jd;e.x=lerp(e.jx0,e.jx1,u);e.z=lerp(e.jz0,e.jz1,u);e.y=lerp(gh(e.jx0,e.jz0),gh(e.jx1,e.jz1),u)+Math.sin(u*Math.PI)*8;if(u>=1){e.jump=0;e.y=gh(e.x,e.z);camShake=.5;snd('boom');burst(e.x,e.y+.5,e.z,0xffffff,40,10)}return}
 if(e.dash>0){e.dash-=dt;e.x+=e.ddx*24*dt;e.z+=e.ddz*24*dt;e.mv=1.4;if(d<e.r+1&&!e.dhit){e.dhit=1;hurt(e.atk*1.2,e)}return}
 if(e.busy>0){e.busy-=dt;return}
 if(!fin&&d>e.r+2.2){e.x+=dx/d*spd*dt;e.z+=dz/d*spd*dt;e.mv=1}
 if(fin){const ty=Math.hypot(e.x,e.z)>6?-.5:0;e.x+=(-e.x*.3)*dt*ty;e.z+=(-e.z*.3)*dt*ty}
 if(e.cd>0)return;const T_=e.type,r=Math.random();e.cd=(fin?2.2:2.6)*(hpR<.5?.75:1);
 if(fin){if(r<.35){for(let k=0;k<(hpR<.5?24:16);k++){const a=k/(hpR<.5?24:16)*Math.PI*2+Math.random()*.2;shoot({from:'e',x:e.x,y:e.y+6,z:e.z,vx:Math.cos(a)*10,vy:-2.2,vz:Math.sin(a)*10,col:0xc59bff,dmg:e.atk*.6,size:.45,life:4})}}
  else if(r<.7){for(let k=0;k<5;k++){const x=P.x+(Math.random()-.5)*10,z=P.z+(Math.random()-.5)*10;setTimeout(()=>tele(x,z,2.6,1.1,t=>{pillar(t.x,t.z,0xffd23d);burst(t.x,gh(t.x,t.z)+.5,t.z,0xffd23d,20,8);aoeHitsPlayer(t,e.atk*1.1)},0xffd23d),k*180)}}
  else if(r<.85){tele(e.x,e.z,11,1.5,t=>{ring(t.x,gh(t.x,t.z),t.z,0xc59bff,22,.5);camShake=.6;snd('boom');if(d<11)hurt(e.atk*1.3,e)},0xc59bff);e.busy=1.5}
  else{for(let k=0;k<3;k++){const a=Math.random()*6.28;spawnEnemy('wisp',e.x+Math.cos(a)*8,e.z+Math.sin(a)*8,e.lv-6)}banner('<b>影ぼしが呼び出された！</b>','#c59bff',1500)}return}
 if(T_==='slime'){if(r<.5){e.jump=1;e.jt=0;e.jd=1.1;e.jx0=e.x;e.jz0=e.z;e.jx1=P.x;e.jz1=P.z;tele(P.x,P.z,5,1.1,t=>aoeHitsPlayer(t,e.atk*1.3,e))}else if(r<.75){for(let k=0;k<2;k++)spawnEnemy('slime',e.x+(k?3:-3),e.z+2,Math.max(1,e.lv-3))}else{tele(e.x,e.z,4.5,.8,t=>{ring(t.x,gh(t.x,t.z),t.z,0x7dff9a,9,.4);aoeHitsPlayer(t,e.atk,e)});e.busy=.8}}
 else if(T_==='wolf'){if(r<.5){e.busy=.75;const ddx=dx/d,ddz=dz/d;const ln=new T.Mesh(new T.PlaneGeometry(2.4,20).rotateX(-Math.PI/2).translate(0,0,10),new T.MeshBasicMaterial({color:0xff3b4e,transparent:true,opacity:.35,depthWrite:false}));ln.position.set(e.x,e.y+.2,e.z);ln.rotation.y=Math.atan2(ddx,ddz);scene.add(ln);fx.push({m:ln,t:0,d:.75});setTimeout(()=>{e.dash=.75;e.dhit=0;e.ddx=ddx;e.ddz=ddz},750)}
  else if(r<.7&&hpR<.7){for(let k=0;k<2;k++)spawnEnemy('wolf',e.x+(k?4:-4),e.z,Math.max(1,e.lv-3));banner('<b>遠吠え！ 狼が集まってきた</b>','#b57bff',1500)}else{tele(e.x+dx/d*3,e.z+dz/d*3,3.6,.7,t=>{burst(t.x,gh(t.x,t.z)+.5,t.z,0xb57bff,20,7);aoeHitsPlayer(t,e.atk*1.1,e)});e.busy=.7}}
 else if(T_==='crab'){if(r<.5){for(let k=0;k<3;k++)setTimeout(()=>{if(!run)return;tele(P.x,P.z,3,.9,t=>{burst(t.x,gh(t.x,t.z)+.5,t.z,0xecd28e,25,9);aoeHitsPlayer(t,e.atk,e)},0xff9a3d)},k*450)}else{tele(e.x+dx/d*4,e.z+dz/d*4,4.5,.8,t=>{camShake=.4;burst(t.x,gh(t.x,t.z)+.5,t.z,0xff9a3d,25,8);aoeHitsPlayer(t,e.atk*1.3,e)});e.busy=.8}}
 else{if(r<.45){tele(e.x,e.z,7.5,1.1,t=>{camShake=.6;snd('boom');ring(t.x,gh(t.x,t.z),t.z,0x8ff0ff,15,.5);aoeHitsPlayer(t,e.atk*1.35,e)},0x7fd8ff);e.busy=1.1}else{for(let k=-2;k<=2;k++){const a=Math.atan2(dx,dz)+k*.22;shoot({from:'e',x:e.x,y:e.y+3,z:e.z,vx:Math.sin(a)*15,vy:-1,vz:Math.cos(a)*15,col:0x8ff0ff,dmg:e.atk*.8,size:.4})}}}}
// ── 描画まわり ──
function updCam(dt){const tx=P.x,ty=P.y+1.7,tz=P.z,cp=Math.cos(camPitch),bn=ens.some(e=>e.boss&&e.st!=='dead'&&Math.hypot(e.x-P.x,e.z-P.z)<30);world.cd=lerp(world.cd??camDist,camDist+(bn?5:0),Math.min(1,dt*2));let dist=world.cd;if(world.occ.length){const dir=new T.Vector3(Math.sin(camYaw)*cp,Math.sin(camPitch),Math.cos(camYaw)*cp);RC.set(new T.Vector3(tx,ty,tz),dir);RC.far=dist;const near=world.occ.filter(o=>Math.hypot(o.position.x-tx,o.position.z-tz)<dist+6);const h=near.length?RC.intersectObjects(near,true)[0]:null;if(h)dist=Math.max(2.2,h.distance-.4)}let x=tx+Math.sin(camYaw)*cp*dist,y=ty+Math.sin(camPitch)*dist,z=tz+Math.cos(camYaw)*cp*dist;const gy=gh(x,z)+1;if(y<gy)y=gy;
 cam.position.x+=(x-cam.position.x)*Math.min(1,dt*12);cam.position.y+=(y-cam.position.y)*Math.min(1,dt*12);cam.position.z+=(z-cam.position.z)*Math.min(1,dt*12);if(camShake>0){camShake=Math.max(0,camShake-dt);cam.position.x+=(Math.random()-.5)*camShake;cam.position.y+=(Math.random()-.5)*camShake}cam.lookAt(tx,ty,tz)}
function labelsUpd(){const v=new T.Vector3(),W=R.domElement.clientWidth,Hh=R.domElement.clientHeight;
 for(const e of ens){const show=e.st!=='dead'&&!e.boss&&Math.hypot(e.x-P.x,e.z-P.z)<22;if(!show){if(e.lab){e.lab.remove();e.lab=null}continue}
  if(!e.lab){e.lab=document.createElement('div');e.lab.className='alab';e.lab.innerHTML=`<small>Lv${e.lv} ${e.name}</small><i><i></i></i>`;ui.hud.append(e.lab)}v.set(e.x,e.y+(e.g.userData.h||1.5)*e.sc+.4,e.z).project(cam);if(v.z>1){e.lab.style.display='none';continue}
  e.lab.style.display='';e.lab.style.transform=`translate(${(v.x*.5+.5)*W}px,${(-v.y*.5+.5)*Hh}px) translate(-50%,-100%)`;e.lab.firstChild.style.color=e.lv>A.lv+4?'#ff6b6b':e.lv<A.lv-4?'#aaa':'#fff';e.lab.querySelector('i i').style.width=e.hp/e.max*100+'%';e.lab.classList.toggle('full',e.hp>=e.max)}
 for(const n of world.npcs){if(!n.lab){n.lab=document.createElement('div');n.lab.className='alab npc';n.lab.innerHTML=`<small>${n.name}</small>`;ui.hud.append(n.lab)}const d=Math.hypot(n.x-P.x,n.z-P.z);v.set(n.x,n.y,n.z).project(cam);if(d>26||v.z>1){n.lab.style.display='none';continue}n.lab.style.display='';n.lab.style.transform=`translate(${(v.x*.5+.5)*W}px,${(-v.y*.5+.5)*Hh}px) translate(-50%,-100%)`}}
let mapImg=null;function mkMap(){const c=document.createElement('canvas'),S=240;c.width=c.height=S;const g=c.getContext('2d'),im=g.createImageData(S,S),col=new T.Color();for(let j=0;j<S;j++)for(let i=0;i<S;i++){const x=-HALF+(i+.5)*SZ/S,z=-HALF+(j+.5)*SZ/S,h=gh(x,z);tcol(x,z,h,0,col);if(h<-.05)col.setHex(0x3f87c8);const sh=cl(1+(gh(x-2,z-2)-h)*-.08,.7,1.2),k=(j*S+i)*4;im.data[k]=cl(col.r*255*sh,0,255);im.data[k+1]=cl(col.g*255*sh,0,255);im.data[k+2]=cl(col.b*255*sh,0,255);im.data[k+3]=255}g.putImageData(im,0,0);mapImg=c}
const w2m=(v,S)=>(v+HALF)/SZ*S;
function marks(g,S,ox,oy,sc){const M=(x,z)=>[ox+w2m(x,S)*sc,oy+w2m(z,S)*sc];g.font=`bold ${Math.max(10,S*sc/26)}px sans-serif`;g.textAlign='center';g.textBaseline='middle';
 let[x,y]=M(VIL.x,VIL.z);g.fillText('🏠',x,y);SHR.forEach((s,i)=>{[x,y]=M(s.x,s.z);g.globalAlpha=A.sh[i]?.45:1;g.fillText(A.sh[i]?'✅':'⛩️',x,y);g.globalAlpha=1});[x,y]=M(0,0);g.fillText(A.clear?'⭐':frags()>=4?'🌟':'🔒',x,y)}
function drawMini(){const c=ui.mini,g=c.getContext('2d'),S=c.width,span=110,sc=SZ/span;g.save();g.clearRect(0,0,S,S);g.beginPath();g.arc(S/2,S/2,S/2-2,0,7);g.clip();g.fillStyle='#123';g.fillRect(0,0,S,S);
 const ox=S/2-w2m(P.x,S*sc),oy=S/2-w2m(P.z,S*sc);g.imageSmoothingEnabled=false;g.drawImage(mapImg,ox,oy,S*sc,S*sc);marks(g,S,ox,oy,sc);
 for(const ch of world.chests){if(A.ch.includes(ch.id)||Math.hypot(ch.x-P.x,ch.z-P.z)>30)continue;g.fillStyle='#ffd23d';g.fillRect(ox+w2m(ch.x,S*sc)-3,oy+w2m(ch.z,S*sc)-3,6,6)}
 for(const e of ens){if(e.st==='dead')continue;g.fillStyle=e.boss?'#ff2a3c':'#ff6b6b';g.beginPath();g.arc(ox+w2m(e.x,S*sc),oy+w2m(e.z,S*sc),e.boss?6:3,0,7);g.fill()}
 g.translate(S/2,S/2);g.rotate(-P.face+Math.PI);g.fillStyle='#fff';g.strokeStyle='#000';g.lineWidth=2;g.beginPath();g.moveTo(0,-9);g.lineTo(6,7);g.lineTo(0,3);g.lineTo(-6,7);g.closePath();g.stroke();g.fill();g.restore();
 g.save();g.translate(S/2,S/2);g.strokeStyle='#ffffff88';g.lineWidth=2;g.beginPath();g.arc(0,0,S/2-2,0,7);g.stroke();const a=-camYaw;g.fillStyle='#ffffffaa';g.font='bold 18px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('N',0,-S/2+14);g.restore()}
function hud(){const mh=pHp();ui.hp.style.width=P.hp/mh*100+'%';ui.hpt.textContent=`${Math.ceil(P.hp)} / ${Math.round(mh)}`;ui.mp.style.width=P.mp+'%';ui.stb.style.width=P.st+'%';ui.lv.textContent='Lv '+A.lv;ui.xp.style.width=A.xp/need(A.lv)*100+'%';ui.pot.innerHTML=`🧪<small>${A.pot}</small>`;ui.mag.classList.toggle('off',P.mp<35);ui.dodge.classList.toggle('off',P.st<22);
 const f=frags(),nx=SHR.findIndex((s,i)=>!A.sh[i]);ui.quest.innerHTML=!A.q?'📜 村の<b>長老</b>に話しかけよう':A.clear?`⭐ クリア！ 宝箱 ${A.ch.length}/${world.chests.length}`+(A.bt&&A.bt.d===today()&&!A.bt.got?`<br>📋 ${ET[A.bt.t].n} ${A.bt.n}/${A.bt.g}`:''):f>=4?'🌟 <b>星見の山</b>の頂上へ':`💠 星のかけら ${f}/4<br><small>次: ${SHR[nx].n}（推奨Lv${SHR[nx].lv}）</small>`;
 const b=ens.find(e=>e.boss&&e.st!=='dead'&&Math.hypot(e.x-P.x,e.z-P.z)<45);ui.boss.hidden=!b;if(b){ui.bossN.textContent=`${b.name}　Lv${b.lv}`;ui.bossB.style.width=b.hp/b.max*100+'%'}
 ui.clock.textContent=isNight()?'🌙':tod<.3||tod>.7?'🌅':'☀️';drawMini()}
function loop(){if(!run)return;raf=requestAnimationFrame(loop);try{let dt=Math.min(.05,clock.getDelta());if(hitStop>0){hitStop-=dt;dt*=.1}if(!paused)step(dt);updCam(dt);labelsUpd();updDnum(dt);hud();R.render(scene,cam)}catch(e){console.error('adv',e)}}
// ── UI ──
function mkUI(){root.innerHTML=`<canvas class="avc"></canvas><div class="ahud"><div class="avig"></div><div class="aflash"></div>
 <div class="atop"><div class="abars"><div class="alv"><b>Lv 1</b><i><i></i></i></div><div class="abar hp"><i></i><span></span></div><div class="abar mp"><i></i></div><div class="abar st"><i></i></div></div>
 <div class="aright"><canvas class="amini" width="240" height="240"></canvas><div class="aclock"></div></div></div>
 <div class="aquest"></div><button class="amenu" type="button">☰</button>
 <div class="aboss" hidden><b></b><div><i></i></div></div>
 <div class="ajoy"><i></i></div>
 <div class="abtns"><button data-b="atk" class="b-atk">⚔️</button><button data-b="dodge" class="b-dodge">回避</button><button data-b="mag" class="b-mag"></button><button data-b="jump" class="b-jump">⤒</button><button data-b="pot" class="b-pot"></button><button data-b="act" class="b-act" hidden>調べる</button></div>
 <div class="atalk" hidden><b></b><p></p><div class="ach"></div><small>▼ タップ</small></div>
 <div class="adead" hidden><b>力尽きた…</b><small>村のたき火で目を覚ます</small></div></div>`;
 const q=s=>root.querySelector(s);ui={hud:q('.ahud'),hp:q('.hp i'),hpt:q('.hp span'),mp:q('.mp i'),stb:q('.st i'),lv:q('.alv b'),xp:q('.alv i i'),mini:q('.amini'),quest:q('.aquest'),boss:q('.aboss'),bossN:q('.aboss b'),bossB:q('.aboss i'),talk:q('.atalk'),act:q('.b-act'),pot:q('.b-pot'),mag:q('.b-mag'),dodge:q('.b-dodge'),vig:q('.avig'),flash:q('.aflash'),dead:q('.adead'),clock:q('.aclock'),joy:q('.ajoy')};
 ui.mag.innerHTML=`${MAGIC[P.el]?.[1]||'✨'}<small>魔法</small>`;
 for(const b of root.querySelectorAll('.abtns button')){b.addEventListener('pointerdown',ev=>{ev.preventDefault();ev.stopPropagation();b.classList.add('on');press(b.dataset.b)});b.addEventListener('pointerup',()=>b.classList.remove('on'));b.addEventListener('pointerleave',()=>b.classList.remove('on'))}
 ui.talk.addEventListener('pointerdown',ev=>{ev.stopPropagation();if(!ev.target.closest('button'))nextTalk()});q('.amenu').onclick=ev=>{ev.stopPropagation();menu()};
 // 移動スティックとカメラ
 const hud_=ui.hud,drag=new Map();
 hud_.addEventListener('pointerdown',ev=>{if(ev.target.closest('button,.atalk,.amenu,.amodal'))return;const w=hud_.clientWidth;if(ev.clientX<w*.45&&joy.id==null){joy.id=ev.pointerId;joy.ox=ev.clientX;joy.oy=ev.clientY;ui.joy.style.display='block';ui.joy.style.left=ev.clientX+'px';ui.joy.style.top=ev.clientY+'px';ui.joy.firstChild.style.transform=''}else drag.set(ev.pointerId,[ev.clientX,ev.clientY]);try{hud_.setPointerCapture(ev.pointerId)}catch{}});
 hud_.addEventListener('pointermove',ev=>{if(ev.pointerId===joy.id){let dx=ev.clientX-joy.ox,dy=ev.clientY-joy.oy;const l=Math.hypot(dx,dy),m=52;if(l>m){dx*=m/l;dy*=m/l}joy.x=dx/m;joy.y=-dy/m;ui.joy.firstChild.style.transform=`translate(${dx}px,${dy}px)`}else if(drag.has(ev.pointerId)){const p=drag.get(ev.pointerId);camYaw-=(ev.clientX-p[0])*.008;camPitch=cl(camPitch+(ev.clientY-p[1])*.005,.05,1.2);drag.set(ev.pointerId,[ev.clientX,ev.clientY])}});
 const up=ev=>{if(ev.pointerId===joy.id){joy.id=null;joy.x=joy.y=0;ui.joy.style.display='none'}drag.delete(ev.pointerId)};hud_.addEventListener('pointerup',up);hud_.addEventListener('pointercancel',up);
 hud_.addEventListener('wheel',ev=>{camDist=cl(camDist+ev.deltaY*.01,5,16)},{passive:true})}
function onKey(ev){if(!root)return;const down=ev.type==='keydown';keys[ev.code]=down;if(!down)return;const m={KeyJ:'atk',KeyK:'dodge',ShiftLeft:'dodge',KeyL:'mag',Space:'jump',KeyE:'act',KeyQ:'pot',Enter:'act'};if(ev.code==='Escape'){menu();return}if(m[ev.code]){ev.preventDefault();press(m[ev.code])}}
function modal(html){root.querySelector('.amodal')?.remove();const o=document.createElement('div');o.className='amodal';o.innerHTML=`<div class="abox">${html}</div>`;root.append(o);o.addEventListener('pointerdown',ev=>ev.stopPropagation());return o}
function menu(){if(talkQ)return;paused=true;const ws=[['村（たき火）',VIL.x+2,VIL.z+6,1],...SHR.map((s,i)=>[s.n,s.x+3,s.z+12,A.sh[i]])].filter(w=>w[3]);
 const o=modal(`<h3>☰ メニュー</h3><canvas class="amap" width="480" height="480"></canvas><p class="asmall">⛩️ 祠　✅ 取り戻した祠　🔒/🌟 星見の山　🏠 村</p>
 <div class="awarp"><small>ワープ（訪れた場所）</small>${ws.map((w,k)=>`<button type="button" data-w="${k}">${w[0]}</button>`).join('')}</div>
 <div class="arow"><button type="button" data-a="char">🎴 キャラ変更</button><button type="button" data-a="help">❓ 操作</button></div>
 <div class="arow"><small>画質</small>${[[1,'軽い（影なし）'],[1.5,'ふつう（影・草）'],[2,'きれい（高画質）']].map(q=>`<button type="button" data-q="${q[0]}" class="${A.qual==q[0]?'on':''}">${q[1]}</button>`).join('')}</div>
 <p class="asmall">Lv ${A.lv}　EXP ${A.xp}/${need(A.lv)}　攻撃 ${Math.round(pAtk())}　HP ${Math.round(pHp())}　たおした数 ${A.kills}　所持 ${(stats.pt||0).toLocaleString()}pt</p>
 <button type="button" class="abig" data-a="back">▶ 冒険にもどる</button><button type="button" class="aquit" data-a="quit">セーブして終わる</button>`);
 const mc=o.querySelector('.amap'),g=mc.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(mapImg,0,0,480,480);marks(g,480,0,0,1);for(const ch of world.chests)if(A.ch.includes(ch.id)){g.fillStyle='#8886';g.fillRect(w2m(ch.x,480)-2,w2m(ch.z,480)-2,4,4)}
 g.save();g.translate(w2m(P.x,480),w2m(P.z,480));g.rotate(-P.face+Math.PI);g.fillStyle='#ff3b4e';g.strokeStyle='#fff';g.lineWidth=2;g.beginPath();g.moveTo(0,-11);g.lineTo(8,9);g.lineTo(0,4);g.lineTo(-8,9);g.closePath();g.stroke();g.fill();g.restore();
 o.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;if(b.dataset.w){const w=ws[+b.dataset.w];P.x=w[1];P.z=w[2];P.y=gh(P.x,P.z);for(const e of[...ens])removeEnemy(e);SHR.forEach(s=>s.boss=null);world.fin=null;o.remove();paused=false;flashScreen('#fff');save();return}
  if(b.dataset.q){A.qual=+b.dataset.q;applyQual();save();o.remove();menu();return}const a=b.dataset.a;
  if(a==='back'){o.remove();paused=false}else if(a==='quit'){save();close()}else if(a==='help')modal(`<h3>❓ 操作</h3><p class="ahelp">・左半分をなぞる：移動<br>・右半分をなぞる：カメラ<br>・⚔️：攻撃（連打で3連撃）<br>・回避：ころがって攻撃をよける（スタミナ）<br>・魔法：カードの属性で変わる（MP）<br>・⤒：ジャンプ　🧪：回復薬<br>・近くに人や宝箱があると「話す」「開ける」が出ます<br><br>PC：WASD移動／J攻撃／K回避／L魔法／Space跳ぶ／E調べる／Q回復薬</p><p class="ahelp">敵は地域ごとに強さが違います（草原→森→砂漠→雪原→山）。夜は魔物が強くなり「影ぼし」が現れます。</p><button type="button" class="abig" data-x>もどる</button>`).onclick=ev=>{if(ev.target.closest('[data-x]')){root.querySelector('.amodal').remove();menu()}};
  else if(a==='char')pickChar(()=>{menu()})}}
function pickChar(done){const l=ownedCards().slice(0,80);const o=modal(`<h3>🎴 冒険するキャラ</h3><p class="asmall">カードの力が攻撃とHPに少し加わります。属性で魔法が変わります。</p><div class="achars">${l.map(i=>{const e=elOf(i);return `<button type="button" data-i="${i}" class="${i===card()?'on':''}"><img src="${IMG[C[i][1]]||''}" alt=""><b>${C[i][0]}</b><small>${C[i][2]}・力${cpow(i)}・${EL?.[e]?.i||''}${MAGIC[e]?.[0]||''}</small></button>`}).join('')}</div><button type="button" class="abig" data-x>もどる</button>`);
 o.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;if(b.dataset.i){A.card=+b.dataset.i;save();const p=[P.x,P.z],hp=P.hp/pHp();scene.remove(P.g);scene.remove(P.sh);mkPlayer();P.x=p[0];P.z=p[1];P.hp=pHp()*hp;ui.mag.innerHTML=`${MAGIC[P.el]?.[1]||'✨'}<small>魔法</small>`}o.remove();done?.()}}
function title(){paused=true;const ci=card(),e=elOf(ci),has=!!(A.q||A.lv>1);const o=modal(`<div class="atitle"><small>ほしくず召喚録</small><h2>ほしくず冒険記</h2><p>地図の、その先へ。</p></div>
 <div class="acur"><img src="${IMG[C[ci]?.[1]]||''}" alt=""><span><b>${C[ci]?.[0]||''}</b><small>${EL?.[e]?.i||''} 魔法：${MAGIC[e]?.[0]||''}<br>Lv ${A.lv}・星のかけら ${frags()}/4${A.clear?'・クリア済み':''}</small></span><button type="button" data-a="char">変更</button></div>
 <button type="button" class="abig" data-a="go">${has?'▶ 冒険のつづき':'▶ 冒険をはじめる'}</button><button type="button" data-a="help2" class="aquit">❓ 操作</button><button type="button" class="aquit" data-a="quit">もどる</button>`);
 o.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;const a=b.dataset.a;if(a==='go'){o.remove();paused=false;if(!A.q)setTimeout(()=>banner('<b>ほしくず村</b><small>まずは村の長老に話しかけよう</small>','#ffd23d',3200),400)}else if(a==='quit')close();else if(a==='char')pickChar(title);else if(a==='help2'){o.remove();menu();root.querySelector('[data-a=help]')?.click()}}}
// ── 開く・閉じる ──
function open(){if(root)close();initSave();const noCard=!ownedCards().length;
 root=document.createElement('div');root.id='adv';document.body.append(root);document.documentElement.classList.add('advon');try{const m=document.querySelector('meta[name=viewport]');if(m){m.dataset.ao=m.content;m.content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'}}catch{}
 if(noCard){root.innerHTML='<div class="aload"><b>カードが必要です</b><small>カードを1枚以上持つと冒険できます</small><button type="button" onclick="ADV.close()">もどる</button></div>';return}
 root.innerHTML='<div class="aload"><b>ほしくず冒険記</b><small>大地を生成中…</small></div>';
 setTimeout(()=>{try{start()}catch(e){console.error(e);root.innerHTML=`<div class="aload"><b>読み込みに失敗しました</b><small>${String(e.message||e)}</small><button type="button" onclick="ADV.close()">もどる</button></div>`}},60)}
function start(){T.ColorManagement.enabled=true;scene=new T.Scene();scene.fog=new T.FogExp2(0xb8d2e8,.0045);cam=new T.PerspectiveCamera(60,1,.1,900);clock=new T.Clock();
 if(!GEO.box)initGeo();const hem=new T.HemisphereLight(0xcfe3ff,0x4a5a3a,.6),sun=new T.DirectionalLight(0xfff0dc,2.4),q=QUAL();sun.shadow.mapSize.set(q.sh||1024,q.sh||1024);{const c=sun.shadow.camera;c.left=c.bottom=-42;c.right=c.top=42;c.near=1;c.far=240}sun.shadow.bias=-.0004;sun.shadow.normalBias=.05;sun.castShadow=!!q.sh;scene.add(hem,sun,sun.target);
 for(const k of[ens,projs,fx,teles,dnums])k.length=0;buildWorld();world.hemi=hem;world.sun=sun;initFx();mkPlayer();if(!mapImg)mkMap();
 mkUI();R=new T.WebGLRenderer({canvas:root.querySelector('.avc'),antialias:true,powerPreference:'high-performance'});R.setPixelRatio(Math.min(devicePixelRatio||1,A.qual));R.outputEncoding=T.sRGBEncoding;R.toneMapping=T.ACESFilmicToneMapping;R.shadowMap.enabled=!!q.sh;R.shadowMap.type=T.PCFSoftShadowMap;pmrem=new T.PMREMGenerator(R);envTod=-1;resize();
 addEventListener('resize',resize);addEventListener('keydown',onKey);addEventListener('keyup',onKey);document.addEventListener('visibilitychange',vis);run=true;clock.getDelta();loop();title()}
function vis(){if(document.hidden&&run)save()}
function resize(){if(!R||!root)return;const w=root.clientWidth||innerWidth,h=root.clientHeight||innerHeight;R.setSize(w,h,false);cam.aspect=w/h;cam.fov=w<h?72:58;cam.updateProjectionMatrix()}
function close(){if(A&&P)save();run=false;cancelAnimationFrame(raf);removeEventListener('resize',resize);removeEventListener('keydown',onKey);removeEventListener('keyup',onKey);document.removeEventListener('visibilitychange',vis);
 try{envRT?.dispose();pmrem?.dispose();envRT=pmrem=null;grass=null;R?.dispose();R?.forceContextLoss?.()}catch{}R=null;scene?.traverse(o=>{o.geometry?.dispose?.()});scene=null;world=null;P=null;ens.length=0;SHR.forEach(s=>{s.boss=null});root?.remove();root=null;document.documentElement.classList.remove('advon');
 try{const m=document.querySelector('meta[name=viewport]');if(m&&m.dataset.ao!==undefined){m.content=m.dataset.ao;delete m.dataset.ao}}catch{}try{showModes?.()}catch{}}
window.ADV={open,close,get state(){return{P,A,ens,world,tod,paused,talkQ}},set tod(v){tod=v},debug:{spawnEnemy,gh,hurt,kill,press,SHR,frags,set dist(v){camDist=v},set yaw(v){camYaw=v},set pitch(v){camPitch=v}}};
})();
