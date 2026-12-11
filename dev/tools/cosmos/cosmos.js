// ═══ ほしくず天球儀 ─ 宇宙をぜんぶ集める 3Dインクリメンタル ═══
(()=>{
const T=window.THREE;
if(!T){window.COSMOS={open(){alert('3Dを読み込めませんでした')}};return}
const KEY='hoshi_cosmos',NT=6,OFF_CAP=8*3600;
// ── 数の表示 ──
const SUF=['','K','M','B','T','Qa','Qi','Sx','Sp','Oc','No','Dc'];
const fmt=n=>{if(!isFinite(n))return'∞';if(n<1e3)return n<10?(Math.round(n*100)/100).toString():n<100?(Math.round(n*10)/10).toString():String(Math.floor(n));let e=Math.floor(Math.log10(n)/3);if(e<SUF.length){let v=n/Math.pow(1e3,e);if(v>=999.5&&e+1<SUF.length){e++;v/=1000}return(v<10?v.toFixed(2):v<100?v.toFixed(1):v.toFixed(0))+SUF[e]}const x=Math.floor(Math.log10(n));return(n/Math.pow(10,x)).toFixed(2)+'e'+x};
const pct=f=>f>=1?'100%':f<=0?'0%':f<1e-4?(f*100).toExponential(1)+'%':(f*100).toFixed(f<.1?2:1)+'%';
const dur=s=>{s=Math.floor(s);const d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);return d?`${d}日${h}時間`:h?`${h}時間${m}分`:m?`${m}分${s%60}秒`:`${s}秒`};
// ── データ ──
const TI=[
 {n:'惑星',ic:'🪐',c:'#7fd8ff',unit:'個',types:[['岩石惑星',.40,'#c9a27a'],['巨大ガス惑星',.20,'#e8b66a'],['氷の惑星',.15,'#bfe6ff'],['海洋惑星',.08,'#3d8bff'],['溶岩惑星',.07,'#ff6a3d'],['衛星',.06,'#d8d8e0'],['環のある惑星',.035,'#ffe08a'],['生命の星',.005,'#6dff9a']],gens:['探査ドローン','小型観測船','惑星ハンター','軌道採集ステーション','恒星系スキャナー']},
 {n:'恒星',ic:'⭐',c:'#ffe27a',unit:'個',types:[['赤色矮星',.66,'#ff7a5a'],['黄色矮星',.09,'#ffe27a'],['連星',.08,'#ffd0a0'],['赤色巨星',.06,'#ff9a4a'],['白色矮星',.06,'#f0f4ff'],['青色巨星',.005,'#7aa8ff'],['中性子星',.008,'#9affff'],['パルサー',.003,'#c79aff'],['ブラックホール',.004,'#b050ff']],gens:['星間探査機','恒星ハンター船','ワープ艦隊','ダイソン採集網','恒星間ゲート']},
 {n:'銀河',ic:'🌀',c:'#c79aff',unit:'個',types:[['渦巻銀河',.58,'#9ac4ff'],['楕円銀河',.25,'#ffd08a'],['レンズ状銀河',.08,'#ffe9c8'],['不規則銀河',.06,'#ff9ae6'],['衝突銀河',.025,'#ff7a7a'],['クエーサー',.005,'#ffffff']],gens:['銀河探査艦','超光速観測網','銀河ハンター艦隊','銀河間ワームホール','銀河コレクター']},
 {n:'銀河団',ic:'🌌',c:'#7aa8ff',unit:'団',types:[['小規模銀河群',.62,'#7aa8ff'],['中規模銀河団',.28,'#9a8aff'],['大規模銀河団',.08,'#ff9ae6'],['超巨大銀河団',.02,'#ffe27a']],gens:['団探査網','重力レンズ観測所','銀河団ハンター','大規模ワープ網','団コレクター']},
 {n:'宇宙の網',ic:'🕸️',c:'#6dffc8',unit:'本',types:[['フィラメント',.5,'#6dffc8'],['超銀河団',.3,'#7aa8ff'],['ボイド',.15,'#3a4a7a'],['グレートウォール',.05,'#ffe27a']],gens:['暗黒物質ソナー','網の測量艦','宇宙規模ハンター','時空の糸車','網コレクター']},
 {n:'宇宙',ic:'🫧',c:'#ff9ae6',unit:'つ',types:[['泡宇宙',.6,'#ff9ae6'],['暗黒の宇宙',.2,'#5a4a9a'],['反物質宇宙',.1,'#ffffff'],['時間逆行宇宙',.07,'#6dffc8'],['結晶の宇宙',.03,'#ffe27a']],gens:['次元探針','多元宇宙レーダー','宇宙ハンター','バブルの捕虫網','宇宙コレクター']}
];
TI.forEach((t,i)=>{t.V=5*Math.pow(10,2.4*i);t.N=Math.round(1e9*Math.pow(10,3.6*i));t.Cb=t.V*8*Math.pow(10,1.3*i);t.gk=1.2+.02*i;t.cum=0;let a=0;t.types.forEach(y=>{a+=y[1];y.cum=a})});
const GR=[.4,4,40,400,4000],GC=k=>Math.pow(10,1.35*k);
const NAMEA=['ケプラー','グリーゼ','ほしくず','ミオ','アルファ','ルキ','オリオン','ヘラクレス','カシオペア','ペガスス','ナナ','ルナ','ソラ','ミライ','ヒカリ','アクア'],NAMEB=['b','c','d','e','f','Ⅱ','Ⅲ','Ⅳ','改','β','γ','星','の涙','の庭','の船'];
const rname=()=>NAMEA[Math.floor(Math.random()*NAMEA.length)]+'-'+(Math.floor(Math.random()*9000)+100)+NAMEB[Math.floor(Math.random()*NAMEB.length)];
// ── 状態 ──
const fresh=()=>({v:1,dust:50,run:0,col:Array(NT).fill(0),life:Array(NT).fill(0),gen:TI.map(()=>[0,0,0,0,0]),up:TI.map(()=>[0,0,0]),done:Array(NT).fill(0),dm:0,dmAll:0,dmu:[0,0,0],reb:0,t:Date.now(),play:0,seen:{},tap:0,tier:0});
let S=null;
const load=()=>{try{const j=JSON.parse(localStorage.getItem(KEY)||'null');if(j&&j.v===1){const f=fresh();S={...f,...j};['col','life','done'].forEach(k=>{while(S[k].length<NT)S[k].push(0)});return}}catch{}S=fresh()};
const save=()=>{if(!S)return;S.t=Date.now();try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}};
// ── 計算 ──
const unlocked=t=>t===0||S.col[t-1]>=TI[t-1].N*.3||S.done[t]||S.life[t]>0;
const doneN=()=>S.done.reduce((a,b)=>a+b,0);
const G=()=>(1+.15*S.dm)*Math.pow(1.3,S.dmu[1])*Math.pow(3,doneN());
const genCost=(t,k)=>TI[t].Cb*GC(k)*Math.pow(TI[t].gk,S.gen[t][k]);
const upCost=(t,j)=>TI[t].V*[60,30,400][j]*Math.pow([3.2,2.5,4][j],S.up[t][j]);
const mR=t=>Math.pow(1.6,S.up[t][0]),mT=t=>Math.pow(2,S.up[t][1])*Math.pow(2,S.dmu[2]),mV=t=>Math.pow(1.5,S.up[t][2]);
const valueOf=t=>TI[t].V*mV(t);
const rawRate=t=>{let r=0;for(let k=0;k<5;k++)r+=S.gen[t][k]*GR[k];return r*mR(t)*G()};
const eff=t=>Math.max(.0004,1-S.col[t]/TI[t].N);
const rateOf=t=>S.col[t]>=TI[t].N?0:rawRate(t)*eff(t);
const tapOf=t=>(1+rawRate(t)*.03)*mT(t);
const dustRate=()=>{let d=0;for(let t=0;t<NT;t++)d+=rateOf(t)*valueOf(t);return d};
const dmGain=()=>Math.floor(Math.pow(Math.max(0,S.run)/1e11,.5));
// ── 収集 ──
function collect(t,amt){if(amt<=0)return 0;const rem=TI[t].N-S.col[t];amt=Math.min(amt,rem);if(amt<=0)return 0;S.col[t]+=amt;S.life[t]+=amt;const g=amt*valueOf(t);S.dust+=g;S.run+=g;
 if(S.col[t]>=TI[t].N-.5&&!S.done[t]){S.done[t]=1;S.col[t]=TI[t].N;toast(`🎉 ${TI[t].n}をぜんぶ集めた！ 全体の収集 ×3`,'#ffe27a');try{se('super',1)}catch{}}
 return g}
function bulk(dt){for(let t=0;t<NT;t++){if(!unlocked(t))continue;const r=rateOf(t);if(r>0)collect(t,r*dt)}}
// ── 画面 ──
let root=null,rdr=null,scene=null,cam=null,raf=0,last=0,cur=0,lit=-1,cvs=null,sc=null,theta=0.6,phi=.35,dragging=null,pings=[],acc=0,saveT=0,uiT=0,tab='gen',toastT=0,flash=0;
const css=`#cos{position:fixed;inset:0;z-index:100060;background:#03030c;color:#fff;font-family:inherit;display:flex;flex-direction:column;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;touch-action:manipulation;overflow:hidden}
#cos *{box-sizing:border-box}#cos button{font-family:inherit;color:#fff;-webkit-tap-highlight-color:transparent}
#cos .ct{display:flex;align-items:center;gap:8px;padding:calc(env(safe-area-inset-top) + 6px) 10px 4px}#cos .ct button{height:36px;padding:0 12px;border-radius:12px;border:1px solid #fff4;background:#ffffff14;font-size:.8rem}#cos .ct b{flex:1;text-align:center;letter-spacing:.22em;font-size:.78rem;background:linear-gradient(90deg,#7fd8ff,#ff9ae6,#ffe27a);-webkit-background-clip:text;background-clip:text;color:transparent}
#cos .hud{text-align:center;padding:0 10px}#cos .hud b{display:block;font-size:2rem;line-height:1.1;text-shadow:0 0 20px #7fd8ffaa}#cos .hud small{display:block;font-size:.7rem;opacity:.75;margin-top:2px}
#cos .tiers{display:flex;gap:6px;overflow-x:auto;padding:8px 10px 4px;scrollbar-width:none}#cos .tiers::-webkit-scrollbar{display:none}
#cos .tr{flex:none;min-width:62px;padding:5px 6px;border-radius:12px;border:1px solid #ffffff2a;background:#ffffff0d;text-align:center;font-size:.64rem;line-height:1.3}#cos .tr i{display:block;font-style:normal;font-size:1.1rem}#cos .tr.on{border-color:var(--c);background:color-mix(in srgb,var(--c) 22%,#0000);box-shadow:0 0 14px color-mix(in srgb,var(--c) 55%,#0000)}#cos .tr.lock{opacity:.4}#cos .tr.dn{border-color:#ffe27a}
#cos .view{position:relative;flex:none;height:36vh;min-height:230px;margin:0 8px;border-radius:18px;overflow:hidden;border:1px solid #ffffff22;background:radial-gradient(80% 80% at 50% 50%,#0d1235,#02020a)}#cos canvas{position:absolute;inset:0;width:100%;height:100%;touch-action:none}
#cos .vt{position:absolute;left:10px;top:8px;right:10px;pointer-events:none;font-size:.72rem;text-shadow:0 1px 4px #000}#cos .vt b{font-size:.95rem;display:block}#cos .bar{height:6px;border-radius:9px;background:#ffffff22;margin-top:5px;overflow:hidden}#cos .bar i{display:block;height:100%;background:linear-gradient(90deg,#7fd8ff,#ff9ae6);width:0}
#cos .vh{position:absolute;left:0;right:0;bottom:6px;text-align:center;font-size:.66rem;opacity:.7;pointer-events:none}
#cos .pop{position:absolute;pointer-events:none;font-weight:900;font-size:.9rem;color:#ffe27a;text-shadow:0 0 8px #000;animation:cosup .9s ease-out forwards;white-space:nowrap}@keyframes cosup{to{transform:translateY(-46px);opacity:0}}
#cos .tst{position:absolute;left:50%;top:60px;transform:translateX(-50%);max-width:90%;padding:7px 12px;border-radius:99px;background:#000b;border:1px solid var(--c,#fff6);font-size:.74rem;opacity:0;transition:opacity .3s;pointer-events:none;text-align:center;z-index:5}#cos .tst.s{opacity:1}
#cos .tabs{display:flex;gap:6px;padding:8px 10px 4px}#cos .tabs button{flex:1;padding:8px 2px;border-radius:12px;border:1px solid #ffffff2a;background:#ffffff0d;font-size:.74rem}#cos .tabs button.on{background:linear-gradient(135deg,#2a4a9acc,#7a2a8acc);border-color:#8eefff}
#cos .pn{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:4px 10px calc(env(safe-area-inset-bottom) + 18px)}
#cos .it{display:flex;align-items:center;gap:10px;padding:9px 10px;margin:6px 0;border-radius:14px;background:linear-gradient(120deg,#ffffff14,#ffffff06);border:1px solid #ffffff22}#cos .it>span{flex:1;min-width:0;font-size:.78rem;line-height:1.35}#cos .it small{display:block;opacity:.7;font-size:.64rem}#cos .it i{font-style:normal;font-size:1.4rem}
#cos .by{flex:none;min-width:96px;padding:9px 8px;border-radius:12px;border:0;background:linear-gradient(90deg,#ffd23d,#ff8ac2);color:#241200!important;font-weight:900;font-size:.74rem}#cos .by:disabled{background:#ffffff22;color:#fff8!important}
#cos h4{margin:12px 0 4px;font-size:.8rem;color:#8eefff;letter-spacing:.1em}#cos p.nt{font-size:.68rem;opacity:.75;line-height:1.55;margin:4px 0}
#cos .cg{display:grid;grid-template-columns:1fr 1fr;gap:6px}#cos .cc{padding:8px;border-radius:12px;background:#ffffff0d;border:1px solid #ffffff1f;font-size:.7rem}#cos .cc b{display:block;font-size:.76rem}#cos .cc em{font-style:normal;opacity:.7;font-size:.62rem}#cos .cc.un{opacity:.45}
#cos .rb{width:100%;padding:12px;border-radius:14px;border:1px solid #fff6;background:linear-gradient(135deg,#3a1a7acc,#a02a8acc);font-weight:900;font-size:.85rem}#cos .rb:disabled{opacity:.4}`;
function el(t,c,h){const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e}
function toast(m,c){if(!root)return;const e=root.querySelector('.tst');e.style.setProperty('--c',c||'#fff6');e.textContent=m;e.classList.add('s');clearTimeout(toastT);toastT=setTimeout(()=>e.classList.remove('s'),2600)}
// ── 3D ──
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
function tex(){const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),r=g.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'#fff');r.addColorStop(.25,'#ffffffcc');r.addColorStop(1,'#fff0');g.fillStyle=r;g.fillRect(0,0,64,64);return new T.CanvasTexture(c)}
let TEX=null;
const dim=new T.Color(.22,.27,.42);
function mkPoints(pos,types,tier,size){const N=pos.length/3,col=new Float32Array(N*3),g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('color',new T.BufferAttribute(col,3));
 const m=new T.PointsMaterial({size,map:TEX,vertexColors:true,transparent:true,depthWrite:false,blending:T.AdditiveBlending,sizeAttenuation:true});const p=new T.Points(g,m);p.frustumCulled=false;return{p,N,types,col}}
function typeColors(N,tier,r){const ty=TI[tier].types,arr=[];for(let i=0;i<N;i++){const x=r();let k=0;while(k<ty.length-1&&x>ty[k].cum)k++;arr.push(new T.Color(ty[k][2]))}return arr}
function build(tier){const r=rng(1000+tier*77),g=new T.Group(),extra=[];let pos,size=.5,N;
 const gauss=()=>(r()+r()+r()+r()-2)*.9;
 if(tier===0){N=3200;pos=new Float32Array(N*3);for(let i=0;i<N;i++){const belt=i<2400,a=r()*6.283,rad=belt?9+r()*5:4+r()*20;pos[i*3]=Math.cos(a)*rad;pos[i*3+1]=(r()-.5)*(belt?.8:6);pos[i*3+2]=Math.sin(a)*rad}size=.32;
  const sun=new T.Sprite(new T.SpriteMaterial({map:TEX,color:0xffe9a0,blending:T.AdditiveBlending,depthWrite:false}));sun.scale.set(5,5,1);g.add(sun);
  for(let i=0;i<9;i++){const rr=2+i*.95,pl=new T.Mesh(new T.SphereGeometry(.2+.1*(i%4),14,10),new T.MeshBasicMaterial({color:new T.Color(TI[0].types[i%8][2])}));pl.userData={rad:rr,sp:.55/Math.sqrt(rr)+.1,ph:r()*6.28};g.add(pl);extra.push(pl);
   const ring=new T.Mesh(new T.RingGeometry(rr-.015,rr+.015,64),new T.MeshBasicMaterial({color:0x4466aa,transparent:true,opacity:.25,side:T.DoubleSide}));ring.rotation.x=Math.PI/2;g.add(ring)}}
 else if(tier===1){N=6000;pos=new Float32Array(N*3);for(let i=0;i<N;i++){const halo=r()<.25,rad=halo?8+r()*14:Math.abs(gauss())*9;const a=r()*6.283,b=Math.acos(2*r()-1);const f=halo?1:.25;pos[i*3]=Math.sin(b)*Math.cos(a)*rad;pos[i*3+1]=Math.cos(b)*rad*f;pos[i*3+2]=Math.sin(b)*Math.sin(a)*rad}size=.38}
 else if(tier===2){N=8000;pos=new Float32Array(N*3);for(let i=0;i<N;i++){const bulge=r()<.22;let x,y,z;if(bulge){x=gauss()*2.6;y=gauss()*1.6;z=gauss()*2.6}else{const arm=i%3,d=Math.pow(r(),.7)*17+1.5,ang=d*.38+arm*2.094+gauss()*.28;x=Math.cos(ang)*d+gauss()*.5;z=Math.sin(ang)*d+gauss()*.5;y=gauss()*.45}pos[i*3]=x;pos[i*3+1]=y;pos[i*3+2]=z}size=.3}
 else if(tier===3){N=7200;pos=new Float32Array(N*3);const cs=[];for(let c=0;c<40;c++)cs.push([gauss()*14,gauss()*10,gauss()*14,.8+r()*1.6]);for(let i=0;i<N;i++){const c=cs[i%40];pos[i*3]=c[0]+gauss()*c[3];pos[i*3+1]=c[1]+gauss()*c[3];pos[i*3+2]=c[2]+gauss()*c[3]}size=.36}
 else if(tier===4){N=7000;pos=new Float32Array(N*3);const nd=[];for(let i=0;i<70;i++)nd.push([(r()-.5)*34,(r()-.5)*24,(r()-.5)*34]);const ed=[];for(let i=0;i<70;i++){const d=nd.map((q,j)=>[(q[0]-nd[i][0])**2+(q[1]-nd[i][1])**2+(q[2]-nd[i][2])**2,j]).sort((a,b)=>a[0]-b[0]);for(let k=1;k<=2;k++)ed.push([i,d[k][1]])}
  for(let i=0;i<N;i++){const e=ed[i%ed.length],t=r(),a=nd[e[0]],b=nd[e[1]];pos[i*3]=a[0]+(b[0]-a[0])*t+gauss()*.5;pos[i*3+1]=a[1]+(b[1]-a[1])*t+gauss()*.5;pos[i*3+2]=a[2]+(b[2]-a[2])*t+gauss()*.5}size=.36}
 else{N=7200;pos=new Float32Array(N*3);const bs=[];for(let c=0;c<36;c++)bs.push([(r()-.5)*34,(r()-.5)*22,(r()-.5)*34,1.6+r()*2.6]);for(let i=0;i<N;i++){const c=bs[i%36],a=r()*6.283,b=Math.acos(2*r()-1);pos[i*3]=c[0]+Math.sin(b)*Math.cos(a)*c[3];pos[i*3+1]=c[1]+Math.cos(b)*c[3];pos[i*3+2]=c[2]+Math.sin(b)*Math.sin(a)*c[3]}size=.34;
  bs.forEach((c,i)=>{const m=new T.Mesh(new T.IcosahedronGeometry(c[3],1),new T.MeshBasicMaterial({color:new T.Color(TI[5].types[i%5][2]),wireframe:true,transparent:true,opacity:.14}));m.position.set(c[0],c[1],c[2]);g.add(m)})}
 const P=mkPoints(pos,null,tier,size);P.cols=typeColors(N,tier,rng(tier*31+5));g.add(P.p);return{g,P,extra,tier}}
function setLit(force){const t=cur,f=Math.min(1,S.col[t]/TI[t].N),k=Math.floor(f*sc.P.N+(f>0?1:0)),kk=Math.min(sc.P.N,k);if(!force&&kk===lit)return;lit=kk;const c=sc.P.col,cs=sc.P.cols;for(let i=0;i<sc.P.N;i++){const q=i<kk?cs[i]:dim;const s=i<kk?1:.55;c[i*3]=q.r*s;c[i*3+1]=q.g*s;c[i*3+2]=q.b*s}sc.P.p.geometry.attributes.color.needsUpdate=true}
function showTier(t){cur=t;S.tier=t;if(sc){scene.remove(sc.g);sc.g.traverse(o=>{o.geometry&&o.geometry.dispose&&o.geometry.dispose()})}sc=build(t);scene.add(sc.g);lit=-1;setLit(true);cam.userData.rad=[27,34,38,40,42,46][t];refresh()}
function ping(){if(!sc)return;const i=Math.floor(Math.random()*sc.P.N),a=sc.P.p.geometry.attributes.position.array;const m=new T.Sprite(new T.SpriteMaterial({map:TEX,color:new T.Color(TI[cur].c),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));m.position.set(a[i*3],a[i*3+1],a[i*3+2]);m.scale.set(1.2,1.2,1);m.userData={t:0,from:m.position.clone()};scene.add(m);pings.push(m);if(pings.length>40){const o=pings.shift();scene.remove(o);o.material.dispose()}}
function stepPings(dt){const tgt=new T.Vector3();cam.getWorldDirection(tgt);tgt.multiplyScalar(2).add(cam.position);for(let i=pings.length-1;i>=0;i--){const m=pings[i];m.userData.t+=dt*1.6;const k=m.userData.t;if(k>=1){scene.remove(m);m.material.dispose();pings.splice(i,1);continue}m.position.lerpVectors(m.userData.from,tgt,k*k);m.material.opacity=1-k*.6;m.scale.setScalar(1.2*(1-k*.7))}}
function loop(now){raf=requestAnimationFrame(loop);const dt=Math.min(.1,(now-last)/1000||0);last=now;if(!root)return;
 const dt2=dt;bulk(dt2);
 // 画面
 if(!dragging)theta+=dt*.12;const R=cam.userData.rad;cam.position.set(Math.sin(theta)*Math.cos(phi)*R,Math.sin(phi)*R,Math.cos(theta)*Math.cos(phi)*R);cam.lookAt(0,0,0);
 if(sc.extra.length)for(const p of sc.extra){p.userData.ph+=dt*p.userData.sp;p.position.set(Math.cos(p.userData.ph)*p.userData.rad,0,Math.sin(p.userData.ph)*p.userData.rad)}
 acc+=dt;const r=rateOf(cur);if(r>0&&acc>Math.max(.12,1/Math.min(8,r))){acc=0;ping()}
 stepPings(dt);saveT+=dt;uiT+=dt;
 if(uiT>.25){uiT=0;setLit();refresh();}
 if(saveT>5){saveT=0;save()}
 rdr.render(scene,cam)}
function resize(){if(!root||!rdr)return;const v=root.querySelector('.view'),w=v.clientWidth,h=v.clientHeight;rdr.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
// ── UI ──
function refresh(){if(!root)return;const q=s=>root.querySelector(s);
 q('.hud b').textContent='✦ '+fmt(S.dust);q('.hud small').textContent=`毎秒 +${fmt(dustRate())} ✦　全体倍率 ×${fmt(G())}`;
 root.querySelectorAll('.tr').forEach((b,i)=>{const t=i,u=unlocked(t);b.classList.toggle('on',t===cur);b.classList.toggle('lock',!u);b.classList.toggle('dn',!!S.done[t]);b.querySelector('em').textContent=u?(S.done[t]?'完全収集':pct(S.col[t]/TI[t].N)):'🔒'});
 const T_=TI[cur],f=S.col[cur]/T_.N;q('.vt b').innerHTML=`${T_.ic} ${T_.n}　<span style="color:${T_.c}">${fmt(S.col[cur])} / ${fmt(T_.N)}${T_.unit}</span>`;q('.vt span.s').textContent=`収集 ${pct(f)}　1回のタップ +${fmt(tapOf(cur))}　毎秒 ${fmt(rateOf(cur))}${T_.unit}`;q('.bar i').style.width=Math.max(f>0?1:0,f*100)+'%';
 paintPanel(false)}
let pk='';
function paintPanel(force){const box=root.querySelector('.pn');let sig=tab+cur+'|';
 if(tab==='gen'){const t=cur;sig+=S.gen[t].join()+Math.floor(Math.log10(S.dust+1)*4)}else if(tab==='up'){sig+=S.up[cur].join()+Math.floor(Math.log10(S.dust+1)*4)}else if(tab==='dex'){sig+=S.life.map(x=>Math.floor(x)).join().length+':'+Math.floor(S.life.reduce((a,b)=>a+b,0))}else sig+=S.dm+':'+Math.floor(Math.log10(S.run+1)*20)+':'+S.dmu.join();
 if(!force&&sig===pk)return;pk=sig;const keep=box.scrollTop;box.innerHTML='';
 const T_=TI[cur];
 if(tab==='gen'){box.append(el('p','nt',`${T_.ic}${T_.n}を自動で集める船団。買うほど毎秒の収集が増えます。集めた1つにつき ✦${fmt(valueOf(cur))}。`));
  T_.gens.forEach((n,k)=>{const c=genCost(cur,k),lv=S.gen[cur][k],d=el('div','it',`<i>${['🛰️','🚀','🛸','🌠','🌐'][k]}</i><span><b>${n}</b> Lv${lv}<small>1隻で毎秒 ${fmt(GR[k]*mR(cur)*G())}${T_.unit}　(全体 ${fmt(lv*GR[k]*mR(cur)*G())})</small></span><button type="button" class="by">✦${fmt(c)}</button>`),b=d.querySelector('.by');b.disabled=S.dust<c;b.onclick=()=>{buy(k)};box.append(d)});
  const n=el('div','it',`<i>🔭</i><span><b>まとめ買い</b><small>買えるだけ安い順に購入</small></span><button type="button" class="by">ぜんぶ買う</button>`);n.querySelector('.by').onclick=buyAll;box.append(n)}
 else if(tab==='up'){box.append(el('p','nt','この天体の強化。レベルは何度でも上げられます。'));
  [['🔬','収集スピード','船団の収集 ×1.6','🔬'],['👆','タップ力','1回のタップ ×2'],['💎','天体の価値','1つあたりの✦ ×1.5']].forEach((u,j)=>{const c=upCost(cur,j),d=el('div','it',`<i>${u[0]}</i><span><b>${u[1]}</b> Lv${S.up[cur][j]}<small>${u[2]}</small></span><button type="button" class="by">✦${fmt(c)}</button>`),b=d.querySelector('.by');b.disabled=S.dust<c;b.onclick=()=>{if(S.dust<c)return;S.dust-=c;S.up[cur][j]++;try{se('bsel',1.2)}catch{}refresh();paintPanel(true)};box.append(d)})}
 else if(tab==='dex'){const tot=S.life.reduce((a,b,i)=>a+Math.min(1,b/TI[i].N),0)/NT;box.append(el('p','nt',`宇宙の収集率：<b style="color:#ffe27a">${pct(tot)}</b>　（6つのスケールの平均）`));
  TI.forEach((t,i)=>{if(!unlocked(i)&&!S.life[i])return;box.append(el('h4','',`${t.ic} ${t.n}　${pct(Math.min(1,S.life[i]/t.N))}`));const g=el('div','cg');t.types.forEach(y=>{const n=Math.floor(S.life[i]*y[1]),c=el('div','cc'+(n?'':' un'),n?`<b style="color:${y[2]}">${y[0]}</b><em>${fmt(n)}${t.unit}</em>`:`<b>？？？</b><em>まだ見つけていない</em>`);g.append(c)});box.append(g)})}
 else{const gain=dmGain();box.append(el('h4','','🌌 宇宙の再誕（リバース）'),el('p','nt',`ぜんぶやり直して<b>暗黒物質 DM</b>をもらいます。DM1つにつき全体の収集 +15%。図鑑・完全収集ボーナスは残ります。<br>この周に稼いだ✦：${fmt(S.run)}　／再誕した回数 ${S.reb}回　／持っているDM ${S.dm}`));
  const rb=el('button','rb',gain>0?`再誕する（DM +${gain}）`:`この周の✦が 1e11 を超えると再誕できます`);rb.type='button';rb.disabled=gain<1;rb.onclick=reborn;box.append(rb);
  box.append(el('h4','','🕳️ 暗黒物質ショップ'));
  [['⏱️','暗黒の貯蔵庫','再誕後の最初の✦ ×10 ずつ',0,1.8],['🌟','暗黒の星','全体の収集 ×1.3',1,2.4],['👆','暗黒のタップ','タップ力 ×2',2,3]].forEach(([ic,n,d,j,gk])=>{const c=Math.ceil(2*Math.pow(gk,S.dmu[j])),it=el('div','it',`<i>${ic}</i><span><b>${n}</b> Lv${S.dmu[j]}<small>${d}</small></span><button type="button" class="by">DM ${c}</button>`),b=it.querySelector('.by');b.disabled=S.dm<c;b.onclick=()=>{if(S.dm<c)return;S.dm-=c;S.dmu[j]++;refresh();paintPanel(true)};box.append(it)});
  box.append(el('h4','','📊 きろく'),el('p','nt',`遊んだ時間 ${dur(S.play)}<br>タップ ${S.tap}回<br>完全収集 ${doneN()} / ${NT}${doneN()===NT?'　👑 宇宙制覇！':''}`))}
 box.scrollTop=keep}
function buy(k){const c=genCost(cur,k);if(S.dust<c)return;S.dust-=c;S.gen[cur][k]++;try{se('bsel',1)}catch{}refresh();paintPanel(true)}
function buyAll(){let n=0;for(let it=0;it<500;it++){let best=-1,bc=Infinity;for(let k=0;k<5;k++){const c=genCost(cur,k);if(c<=S.dust&&c<bc){bc=c;best=k}}if(best<0)break;S.dust-=bc;S.gen[cur][best]++;n++}if(n)try{se('bsel',1.3)}catch{}refresh();paintPanel(true)}
function reborn(){const g=dmGain();if(g<1)return;const o=el('div','',`<div style="position:absolute;inset:0;z-index:30;background:#000c;display:flex;align-items:center;justify-content:center"><div style="width:min(320px,86vw);padding:18px;border-radius:16px;background:#12123a;border:1px solid #8eefff88"><h3 style="margin:0 0 8px">再誕しますか？</h3><p style="font-size:.78rem;line-height:1.6;margin:0 0 12px">✦・船団・強化・収集数がぜんぶ最初に戻ります。<br><b>DM +${g}</b> をもらいます。</p><button type="button" class="by yes" style="width:100%;margin-bottom:8px">再誕する</button><button type="button" class="by no" style="width:100%;background:#ffffff22;color:#fff!important">やめる</button></div></div>`);root.append(o);
 o.querySelector('.no').onclick=()=>o.remove();o.querySelector('.yes').onclick=()=>{o.remove();const f=fresh();S.dm+=g;S.dmAll+=g;S.reb++;S.dust=50*Math.pow(10,S.dmu[0]*1);S.run=0;S.col=f.col;S.gen=f.gen;S.up=f.up;S.tier=0;try{se('super',1.2)}catch{}save();showTier(0);refresh();paintPanel(true);toast(`🌌 再誕！ DM +${g}`,'#ff9ae6')}}
function tap(e){const t=cur,a=tapOf(t);const r=root.querySelector('.view').getBoundingClientRect();collect(t,a);S.tap++;ping();ping();ping();
 const p=el('div','pop','+'+fmt(a));p.style.left=(e.clientX-r.left-14)+'px';p.style.top=(e.clientY-r.top-18)+'px';root.querySelector('.view').append(p);setTimeout(()=>p.remove(),950);
 const now=performance.now();if(now-flash>900&&S.col[t]<TI[t].N){flash=now;const ty=TI[t].types,x=Math.random();let k=0;while(k<ty.length-1&&x>ty[k].cum)k++;const key=t+':'+k,nw=!S.seen[key];S.seen[key]=1;toast(`${nw?'🆕 初発見！ ':'✨ '}${rname()}（${ty[k][0]}）`,ty[k][2])}
 try{se('pa',1+Math.random()*.4)}catch{}setLit();refresh()}
function open(){if(root)return;load();if(!TEX)TEX=tex();
 const st=document.getElementById('coscss')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'coscss'}));st.textContent=css;
 root=el('div','');root.id='cos';root.innerHTML=`<div class="ct"><button type="button" data-x>✕ とじる</button><b>天球儀 ─ 宇宙をぜんぶ集める</b><button type="button" data-h>？</button></div><div class="hud"><b></b><small></small></div><div class="tiers"></div><div class="view"><canvas></canvas><div class="vt"><b></b><span class="s"></span><div class="bar"><i></i></div></div><div class="tst"></div><div class="vh">タップで収集ビーム／ドラッグで視点をまわす</div></div><div class="tabs">${[['gen','🚀 収集'],['up','⚡ 強化'],['dex','📖 図鑑'],['uni','🌌 宇宙']].map(([k,n])=>`<button type="button" data-t="${k}">${n}</button>`).join('')}</div><div class="pn"></div>`;
 document.body.append(root);
 const tr=root.querySelector('.tiers');TI.forEach((t,i)=>{const b=el('button','tr',`<i>${t.ic}</i>${t.n}<br><em style="font-style:normal;opacity:.8"></em>`);b.type='button';b.style.setProperty('--c',t.c);b.onclick=()=>{if(!unlocked(i)){toast(`🔒 ${TI[i-1].n}を30%集めると解放`,'#fff6');return}showTier(i);paintPanel(true)};tr.append(b)});
 root.querySelectorAll('.tabs button').forEach(b=>{b.onclick=()=>{tab=b.dataset.t;root.querySelectorAll('.tabs button').forEach(x=>x.classList.toggle('on',x===b));paintPanel(true)}});root.querySelector('.tabs [data-t='+tab+']').classList.add('on');
 root.querySelector('[data-x]').onclick=close;root.querySelector('[data-h]').onclick=help;
 cvs=root.querySelector('canvas');rdr=new T.WebGLRenderer({canvas:cvs,antialias:false,alpha:false});rdr.setPixelRatio(Math.min(window.devicePixelRatio||1,2));rdr.setClearColor(0x02020a,1);scene=new T.Scene();cam=new T.PerspectiveCamera(55,1,.1,300);cam.userData.rad=27;
 // 放置ぶん
 const off=Math.min(OFF_CAP*(1+S.dmu[0]*0),Math.max(0,(Date.now()-S.t)/1000));let before=S.dust;if(off>30){bulk(off);const g=S.dust-before;if(g>0)setTimeout(()=>toast(`おかえりなさい！ ${dur(off)}のあいだに ✦${fmt(g)}`,'#7fd8ff'),600)}
 if(!unlocked(S.tier))S.tier=0;
 showTier(S.tier);resize();
 // 入力
 let sx=0,sy=0,mv=0,id=null;
 cvs.addEventListener('pointerdown',e=>{id=e.pointerId;sx=e.clientX;sy=e.clientY;mv=0;dragging={x:e.clientX,y:e.clientY};try{cvs.setPointerCapture(id)}catch{}});
 cvs.addEventListener('pointermove',e=>{if(!dragging||e.pointerId!==id)return;const dx=e.clientX-dragging.x,dy=e.clientY-dragging.y;mv+=Math.abs(dx)+Math.abs(dy);theta-=dx*.008;phi=Math.max(-1.2,Math.min(1.2,phi+dy*.006));dragging.x=e.clientX;dragging.y=e.clientY});
 const up=e=>{if(e.pointerId!==id)return;const was=mv<8;dragging=null;id=null;if(was)tap(e)};cvs.addEventListener('pointerup',up);cvs.addEventListener('pointercancel',()=>{dragging=null;id=null});
 window.addEventListener('resize',resize);document.addEventListener('visibilitychange',vis);
 last=performance.now();raf=requestAnimationFrame(loop);refresh();paintPanel(true)}
function vis(){if(document.hidden)save()}
function help(){const o=el('div','',`<div style="position:absolute;inset:0;z-index:30;background:#000c;display:flex;align-items:center;justify-content:center"><div style="width:min(340px,90vw);max-height:80vh;overflow:auto;padding:18px;border-radius:16px;background:#12123a;border:1px solid #8eefff88;font-size:.78rem;line-height:1.7"><h3 style="margin:0 0 8px">あそびかた</h3><p style="margin:0 0 8px">惑星・恒星・銀河・銀河団・宇宙の網・宇宙…。宇宙のすべての天体を集めよう。</p><p style="margin:0 0 8px">・画面をタップで天体を集める。集めると ✦ がもらえる。<br>・✦で船団を買うと、自動で集めてくれる。<br>・ひとつ前のスケールを30%集めると次が解放。<br>・ぜんぶ集めると完全収集（全体の収集 ×3）。<br>・「宇宙」タブで再誕すると暗黒物質DMがもらえて、もっと速くなる。</p><p style="margin:0 0 12px;opacity:.7">アプリを閉じている間も、最大8時間ぶん集めてくれます。</p><button type="button" class="by" style="width:100%">とじる</button></div></div>`);root.append(o);o.querySelector('.by').onclick=()=>o.remove()}
function close(){if(!root)return;save();cancelAnimationFrame(raf);window.removeEventListener('resize',resize);document.removeEventListener('visibilitychange',vis);pings.forEach(m=>scene.remove(m));pings=[];try{rdr.dispose();rdr.forceContextLoss()}catch{}root.remove();root=null;rdr=null;sc=null;scene=null}
// 遊んだ時間
setInterval(()=>{if(root&&S)S.play+=1},1000);
window.COSMOS={open,close,get S(){return S},fmt,_bulk:bulk,_tot:()=>TI,dustRate,genCost,upCost,collect,G,tapOf,rateOf,reborn,_buyAll:buyAll,load,save,unlocked};
})();
