(()=>{
'use strict';
const T=THREE,$=id=>document.getElementById(id),KEY='hoshi_star3d';
const GOAL=1e21,JU=['','万','億','兆','京','垓','秭'];
const fmtJ=n=>{if(!isFinite(n))return'∞';if(n<1e4)return String(Math.floor(n));if(n>=1e28)return n.toExponential(2).replace('e+','e');let k=Math.min(6,Math.floor(Math.log10(n)/4)),v=n/Math.pow(1e4,k);if(v>=9999.5&&k<6){k++;v/=1e4}return(v<10?v.toFixed(2):v<100?v.toFixed(1):Math.floor(v))+JU[k]};
// ───── 経済(シミュレーション済み: 理想プレイで約9日、実プレイで半月前後) ─────
const F=[1,1,3,30,200,600,1000];
const TN=['手','網','吸引ビーム','重力井戸','銀河じょうご','星ハーベスタ','時空圧縮機'];
const TD=['タップして、星をひとつずつつまむ','前へ飛びながら、星を広く掃く','ねらった星を吸い続ける','範囲ごと星を引き寄せる','銀河ひとつぶんを流しこむ','星の川を丸ごと収穫する','宇宙そのものを圧縮する'];
const TC=['#ffe9a8','#8ef0ff','#9ad0ff','#c79aff','#ffb06a','#ff7ad9','#ffffff'];
const B=[1,12,150,2e3,3e6,5e10,8e15];
const TOOLC=[0,150,3e3,4e5,2.5e8,3e12,1e17].map((x,k)=>x*F[k]);
const PWB=[0,40,600,8e4,5e7,6e11,2e16].map((x,k)=>x*F[k]);
const AUC=[0,0,300,5e3,6e5,4e8,5e12,2e17].map((x,k)=>x*F[Math.min(k,6)]);
const PRC0=300*F[2],PW_G=1.85,AU_G=1.5,PR_G=2.6,PW_M=1.38,PR_M=1.25,AU_R=.18,LVC=12,AUCAP=15,PRCAP=14;
// 道具ごとの形: 射程, 円すいcos, 必要ターゲット数
const TS=[{r:16,c:.93,n:1},{r:30,c:.82,n:6},{r:64,c:.96,n:6},{r:42,c:-2,n:10},{r:110,c:.6,n:14},{r:150,c:.35,n:18},{r:210,c:-2,n:24}];
let S={v:3,stars:0,cr:0,bag:0,sel:0,own:1,lv:[0,0,0,0,0,0,0],au:[0,0,0,0,0,0,0],pr:0,bg:0,sp:0,ms:0,t:0,off:0,tut:0,disc:[],q:{n:0,p:0},sk:[],nv:0,rg:[0,0,0,0,0,0,0],lk:0,nm:''};
try{const o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&o.v===3)S=Object.assign(S,o)}catch{}

// ───── スキルツリー ─────
const BR=[['c','収集','#ffd23d'],['e','経済','#7dff9a'],['x','探索','#7fe8ff'],['a','自動','#d79aff']];
const SKD=[
['c1','c','集め上手','全道具の収量 +10%',1,[]],['c2','c','目ざとい','射程 +15%',1,['c1']],['c3','c','広角レンズ','吸引の角度が広がる',2,['c2']],['c4','c','連鎖収集','収量 +15%',2,['c3']],['c5','c','共鳴','収量 +20%',3,['c4']],['c6','c','星喰い','必要な星の数 -30%（集めやすい）',3,['c5']],['c7','c','星々のちから','収量 ×1.5',5,['c6']],
['e1','e','値切り上手','買取価格 +10%',1,[]],['e2','e','貨物の達人','貨物室 +50%',1,['e1']],['e3','e','ショップ割引','ショップ価格 -5%',2,['e2']],['e4','e','納品ドローン','貨物が満タン近くなると自動で納品',2,['e3']],['e5','e','取引の天才','買取価格 +25%',3,['e4']],['e6','e','ショップ割引II','ショップ価格 -10%',3,['e5']],['e7','e','星間商人','クレジット獲得 ×1.4',5,['e6']],
['x1','x','ブースター','移動速度 +20%',1,[]],['x2','x','星図','天体の発見範囲 +60%',1,['x1']],['x3','x','ホットゾーン拡大','ホットゾーンの範囲が広がる',2,['x2']],['x4','x','超新星レーダー','超新星が出る間隔 -35%',2,['x2']],['x5','x','彗星ハンター','彗星の判定が広がり、報酬 +50%',2,['x4']],['x6','x','ホットゾーン強化','ホットゾーン ×2 → ×3',3,['x3']],['x7','x','ワープエンジン','移動速度 +40%',3,['x6']],['x8','x','探検家の勘','天体発見ボーナス +5% → +8%',3,['x7']],
['a1','a','おるすばん強化','おるすばん効率 50% → 75%',1,[]],['a2','a','ドローン調整','自動回収 +15%',2,['a1']],['a3','a','ドローン拡張','自動回収機の上限 +5',2,['a2']],['a4','a','夜間シフト','おるすばん上限 12時間 → 24時間',2,['a3']],['a5','a','自動化の極み','自動回収 +30%',3,['a4']],['a6','a','ドローン増産','自動回収機の上限 +5',3,['a5']],['a7','a','ミオの号令','全収量 +30%・自動回収 +30%',6,['a6']]];
const SKM=Object.fromEntries(SKD.map(s=>[s[0],s]));
const sk=id=>S.sk.includes(id);
const spEarned=()=>(S.stars>=10?Math.floor(Math.log10(S.stars)):0)+Math.floor(S.q.n/3)+S.disc.length+Math.min(S.nv,10);
const spSpent=()=>S.sk.reduce((a,id)=>a+(SKM[id]?SKM[id][4]:0),0);
const spLeft=()=>spEarned()-spSpent();
const ym=()=>(sk('c1')?1.1:1)*(sk('c4')?1.15:1)*(sk('c5')?1.2:1)*(sk('c7')?1.5:1)*(sk('a7')?1.3:1);
const cm=()=>(sk('e3')?.95:1)*(sk('e6')?.9:1);
const aum=()=>(1+(sk('a2')?.15:0)+(sk('a5')?.3:0)+(sk('a7')?.3:0));
const aucap=()=>AUCAP+(sk('a3')?5:0)+(sk('a6')?5:0);
let TM=1;
const gb=()=>1+(sk('x8')?.08:.05)*S.disc.length,mult=k=>Math.pow(PW_M,S.lv[k]),rate=k=>B[k]*mult(k)*gb()*ym()*TM,price=()=>Math.pow(PR_M,S.pr)*(sk('e1')?1.1:1)*(sk('e5')?1.25:1)*(sk('e7')?1.4:1);
const autoRate=()=>{let r=0;for(let k=1;k<7;k++)r+=S.au[k]*B[k]*AU_R*mult(k)*gb()*aum()*(sk('c1')?1.1:1)*(sk('c4')?1.15:1)*(sk('c5')?1.2:1)*(sk('c7')?1.5:1)*TM;return r};
const bagCap=()=>Math.max(40,rate(S.sel)/TM*(25+12*S.bg))*(sk('e2')?1.5:1);
const maxSpd=()=>(14+10*S.sp)*(1+(sk('x1')?.2:0)+(sk('x7')?.4:0));
const tsx=k=>{const t=TS[k];return{r:t.r*(1+(sk('c2')?.15:0)+.1*S.rg[k]),c:t.c<-1?t.c:Math.max(.2,t.c-(sk('c3')?.06:0)-.01*S.rg[k]),n:Math.max(1,t.n*(sk('c6')?.7:1))}};
// ───── three ─────
const cv=$('gl');
const R=new T.WebGLRenderer({canvas:cv,antialias:false,powerPreference:'high-performance'});
R.setPixelRatio(Math.min(devicePixelRatio||1,2));R.setClearColor(0x000004);
const sc=new T.Scene(),cam=new T.PerspectiveCamera(72,1,.1,2000);cam.rotation.order='YXZ';sc.add(cam);
function rs(){R.setSize(innerWidth,innerHeight,false);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();if(SM)SM.uniforms.sc.value=innerHeight*R.getPixelRatio()*.5}
let SM=null;
// 星空(天の川) ─ 背景スカイドーム
function skyTex(){const c=document.createElement('canvas');c.width=2048;c.height=1024;const g=c.getContext('2d');g.fillStyle='#000006';g.fillRect(0,0,2048,1024);
 g.globalCompositeOperation='lighter';
 for(let i=0;i<260;i++){const x=Math.random()*2048,y=512+(Math.random()+Math.random()-1)*170,r=40+Math.random()*130;const gr=g.createRadialGradient(x,y,0,x,y,r);const h=[215,265,32,190][i%4];gr.addColorStop(0,`hsla(${h},70%,60%,.07)`);gr.addColorStop(1,'transparent');g.fillStyle=gr;g.fillRect(x-r,y-r,r*2,r*2)}
 for(let i=0;i<14000;i++){const y=512+(Math.random()+Math.random()+Math.random()-1.5)*210,x=Math.random()*2048,a=Math.random()*.5+.1;g.fillStyle=`rgba(255,${230+Math.random()*25|0},${200+Math.random()*55|0},${a})`;g.fillRect(x,y,1.2,1.2)}
 for(let i=0;i<4000;i++){g.fillStyle=`rgba(255,255,255,${Math.random()*.7})`;g.fillRect(Math.random()*2048,Math.random()*1024,1,1)}
 g.globalCompositeOperation='source-over';for(let i=0;i<90;i++){const x=Math.random()*2048,y=512+(Math.random()-.5)*130,r=20+Math.random()*60;const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(0,0,6,.35)');gr.addColorStop(1,'transparent');g.fillStyle=gr;g.fillRect(x-r,y-r,r*2,r*2)}
 const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t}
const sky=new T.Mesh(new T.SphereGeometry(900,48,24),new T.MeshBasicMaterial({map:skyTex(),side:T.BackSide,depthWrite:false,fog:false}));sc.add(sky);
// 星雲スプライト
function nebTex(h){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');for(let i=0;i<46;i++){const x=128+(Math.random()-.5)*110,y=128+(Math.random()-.5)*110,r=24+Math.random()*60;const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,`hsla(${h+Math.random()*40-20},80%,${50+Math.random()*20}%,.16)`);gr.addColorStop(1,'transparent');g.fillStyle=gr;g.fillRect(0,0,256,256)}
 const gr=g.createRadialGradient(128,128,40,128,128,128);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,1)');g.globalCompositeOperation='destination-out';g.fillStyle=gr;g.fillRect(0,0,256,256);return new T.CanvasTexture(c)}
const nebs=[];for(let i=0;i<16;i++){const m=new T.SpriteMaterial({map:nebTex([210,280,330,30,170][i%5]),blending:T.AdditiveBlending,depthWrite:false,transparent:true,opacity:.55,fog:false});const s=new T.Sprite(m);const a=Math.random()*6.28,e=(Math.random()-.5)*1.6,r=520;s.position.set(Math.cos(a)*Math.cos(e)*r,Math.sin(e)*r,Math.sin(a)*Math.cos(e)*r);s.scale.setScalar(260+Math.random()*320);s.userData.o=m.opacity;sc.add(s);nebs.push(s)}
// 恒星フィールド
const NS=6500,RF=170;
const pos=new Float32Array(NS*3),col=new Float32Array(NS*3),siz=new Float32Array(NS),bt=new Float32Array(NS),vel=new Float32Array(NS*3),st=new Uint8Array(NS);
const SC=[[1,.95,.82],[1,.82,.5],[1,.62,.4],[.6,.78,1],[1,1,1],[.78,.6,1],[.5,1,.95]];
const geo=new T.BufferGeometry();
['position','color'].forEach((n,i)=>geo.setAttribute(n,new T.BufferAttribute(i?col:pos,3).setUsage(T.DynamicDrawUsage)));
geo.setAttribute('size',new T.BufferAttribute(siz,1));geo.setAttribute('bt',new T.BufferAttribute(bt,1).setUsage(T.DynamicDrawUsage));
SM=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{t:{value:0},sc:{value:400}},
vertexShader:`attribute float size;attribute float bt;varying vec3 vc;varying float va;uniform float t;uniform float sc;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);float d=-mv.z;float tw=.8+.2*sin(t*2.3+position.x*3.1+position.y*1.7);vc=color*tw;va=clamp((t-bt)*1.5,0.,1.)*smoothstep(${RF}.*1.15,${RF}.*.8,length(position-cameraPosition));gl_PointSize=clamp(size*sc/max(d,.5),2.,70.);gl_Position=projectionMatrix*mv;}`,
fragmentShader:`varying vec3 vc;varying float va;void main(){vec2 p=gl_PointCoord-.5;float d=length(p);float core=exp(-d*14.)*1.4;float glow=pow(max(0.,1.-d*2.),3.)*.5;float sp=(exp(-abs(p.x)*60.)*exp(-abs(p.y)*5.)+exp(-abs(p.y)*60.)*exp(-abs(p.x)*5.))*.55;float a=(core+glow+sp)*va;if(a<.01)discard;gl_FragColor=vec4(vc*a+vec3(core*.6)*va,a);}`});
SM.vertexColors=true;
const pts=new T.Points(geo,SM);pts.frustumCulled=false;sc.add(pts);
const rnd=Math.random;
function spawn(i,bias){let x,y,z;
 if(bias&&hold){const k=TS[S.sel],a=Math.acos(Math.max(-.2,Math.min(.97,k.c<0?.2:k.c)));const r=k.r*(.5+rnd()*.5),th=rnd()*6.283,ph=rnd()*a;const dx=Math.sin(ph)*Math.cos(th),dy=Math.sin(ph)*Math.sin(th),dz=-Math.cos(ph);
  v3.set(dx,dy,dz).applyQuaternion(cam.quaternion).multiplyScalar(r).add(cam.position);x=v3.x;y=v3.y;z=v3.z}
 else{const th=rnd()*6.283,u=rnd()*2-1,r=14+(RF*.92-14)*Math.pow(rnd(),.5),s=Math.sqrt(1-u*u);x=cam.position.x+s*Math.cos(th)*r;y=cam.position.y+u*r*.8;z=cam.position.z+s*Math.sin(th)*r}
 pos[i*3]=x;pos[i*3+1]=y;pos[i*3+2]=z;vel[i*3]=vel[i*3+1]=vel[i*3+2]=0;st[i]=0;
 const c=SC[(rnd()*rnd()*7)|0];const b=.7+rnd()*.5;col[i*3]=c[0]*b;col[i*3+1]=c[1]*b;col[i*3+2]=c[2]*b;
 siz[i]=(.5+Math.pow(rnd(),3)*2.6)*(1+S.own*.12);bt[i]=SM.uniforms.t.value}
const v3=new T.Vector3(),v4=new T.Vector3();
let hold=false;
cam.position.set(0,0,0);
for(let i=0;i<NS;i++)spawn(i,false);
// チュートリアル用の大きな星(目の前)
for(let i=0;i<9;i++){const a=-.5+i*.13,r=7+i*1.4;pos[i*3]=Math.sin(a)*r*.5;pos[i*3+1]=(i%3-1)*1.7;pos[i*3+2]=-r;siz[i]=3.2;col[i*3]=1;col[i*3+1]=.9;col[i*3+2]=.6}
// 母艦
const mom=new T.Group();sc.add(mom);mom.position.set(26,-10,-64);
{const m1=new T.MeshStandardMaterial({color:0x8a94b8,metalness:.8,roughness:.35}),m2=new T.MeshStandardMaterial({color:0x2a3150,metalness:.7,roughness:.5});
 const hull=new T.Mesh(new T.CylinderGeometry(3,5,20,16),m1);hull.rotation.z=Math.PI/2;mom.add(hull);
 const ring=new T.Mesh(new T.TorusGeometry(8,1.1,12,40),m2);ring.rotation.y=Math.PI/2;mom.add(ring);
 for(let i=0;i<8;i++){const a=i/8*6.283;const l=new T.Mesh(new T.SphereGeometry(.45,8,8),new T.MeshBasicMaterial({color:i%2?0x7fe8ff:0xffd27a}));l.position.set(0,Math.sin(a)*8,Math.cos(a)*8);l.userData.p=i;mom.add(l)}
 const pan=new T.Mesh(new T.BoxGeometry(16,.3,7),new T.MeshStandardMaterial({color:0x182a6a,metalness:.9,roughness:.2,emissive:0x0a1a50}));pan.position.set(0,0,12);mom.add(pan);const p2=pan.clone();p2.position.z=-12;mom.add(p2);
 mom.scale.setScalar(1.4)}
const sun=new T.DirectionalLight(0xfff0d8,1.6);sun.position.set(-50,40,30);sc.add(sun);sc.add(new T.AmbientLight(0x334466,.8));
// ビーム
const cg=new T.ConeGeometry(1,1,40,1,true);cg.translate(0,-.5,0);cg.rotateX(Math.PI/2);
const beamM=new T.MeshBasicMaterial({color:0x8ef0ff,transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide});
const beam=new T.Mesh(cg,beamM);beam.position.set(0,-.55,-.4);cam.add(beam);
const beam2=new T.Mesh(new T.CylinderGeometry(.03,.03,1,8,1,true).rotateX(Math.PI/2).translate(0,0,-.5),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false}));beam2.position.set(0,-.55,-.4);cam.add(beam2);
const well=new T.Mesh(new T.SphereGeometry(1,28,18),new T.MeshBasicMaterial({color:0xc79aff,transparent:true,opacity:0,wireframe:true,blending:T.AdditiveBlending,depthWrite:false}));sc.add(well);
const shock=new T.Mesh(new T.RingGeometry(.9,1,64),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0,side:T.DoubleSide,blending:T.AdditiveBlending,depthWrite:false}));cam.add(shock);
// 火花
const NP=420,pp=new Float32Array(NP*3),pv=new Float32Array(NP*3),pl=new Float32Array(NP),pc=new Float32Array(NP*3),ps=new Float32Array(NP);let pi=0;
const pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(pp,3).setUsage(T.DynamicDrawUsage));pg.setAttribute('color',new T.BufferAttribute(pc,3).setUsage(T.DynamicDrawUsage));pg.setAttribute('size',new T.BufferAttribute(ps,1).setUsage(T.DynamicDrawUsage));pg.setAttribute('bt',new T.BufferAttribute(new Float32Array(NP),1));
const PM=SM.clone();PM.uniforms=SM.uniforms;PM.vertexShader=SM.vertexShader.replace(/va=clamp[^;]*;/,'va=1.;');PM.vertexColors=true;
const sparks=new T.Points(pg,PM);sparks.frustumCulled=false;sc.add(sparks);
function emit(x,y,z,c,n,sp){for(let j=0;j<n;j++){const i=pi++%NP;pp[i*3]=x;pp[i*3+1]=y;pp[i*3+2]=z;const a=rnd()*6.283,u=rnd()*2-1,s=Math.sqrt(1-u*u),v=(.3+rnd())*sp;pv[i*3]=s*Math.cos(a)*v;pv[i*3+1]=u*v;pv[i*3+2]=s*Math.sin(a)*v;pl[i]=.5+rnd()*.5;pc[i*3]=c[0];pc[i*3+1]=c[1];pc[i*3+2]=c[2];ps[i]=1.2+rnd()}}
// ───── 音 ─────
let ac=null,hum=null,humG=null,humF=null,lastBeep=0;
const au=()=>{if(!ac){try{ac=new(window.AudioContext||window.webkitAudioContext)();const mg=ac.createGain();mg.gain.value=.5;mg.connect(ac.destination);ac.mg=mg;
 const o=ac.createOscillator();o.type='sawtooth';o.frequency.value=55;humF=ac.createBiquadFilter();humF.type='lowpass';humF.frequency.value=300;humG=ac.createGain();humG.gain.value=0;o.connect(humF);humF.connect(humG);humG.connect(mg);o.start();hum=o;
 [55,82.5,110.4].forEach((f,i)=>{const p=ac.createOscillator();p.type='sine';p.frequency.value=f;const g=ac.createGain();g.gain.value=.025;p.connect(g);g.connect(mg);p.start()})}catch{}}if(ac&&ac.state==='suspended')ac.resume();return ac};
function tone(f,d,v=.1,ty='sine',f2){const a=au();if(!a)return;const o=a.createOscillator(),g=a.createGain(),t=a.currentTime;o.type=ty;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(a.mg);o.start(t);o.stop(t+d+.02)}
const chime=a=>{(a||[523,659,784,1047]).forEach((f,i)=>setTimeout(()=>tone(f,.5,.09,'sine'),i*90))};
// ───── UI ─────
let mt=0;const msg=(t)=>{const e=$('msg');e.textContent=t;e.classList.add('s');clearTimeout(mt);mt=setTimeout(()=>e.classList.remove('s'),2200)};
let rq=[],ron=false,rt=0;
function radio(a){for(let i=0;i+1<a.length;i+=2)rq.push([a[i],a[i+1]]);if(!ron)nr()}
function nr(){if(!rq.length){ron=false;$('radio').classList.remove('on');return}ron=true;const[l,f]=rq.shift();$('radio').classList.add('on');$('rimg').src=FRAMES[f]||FRAMES.n||'';$('rtx').textContent=l;clearTimeout(rt);rt=setTimeout(nr,Math.max(3400,l.length*150))}
const done={};const once=(k,f)=>{if(!done[k]&&!(S.ms&&0)){done[k]=1;f()}};
const MS=[[1,['1つ目の星！ そう、その調子です。','wow']],[1e3,['千個。手はもう疲れてきましたか？ ショップに「網」があります。','smile']],[1e6,['100万個！ でも、宇宙には 10垓個。……まだ、100万分の1以下です。','n']],[1e9,['10億。ふつうの銀河がひとつ、空っぽになりました。','wow']],[1e12,['1兆個。見えている夜空の星は、もう全部あなたのものです。','smile']],[1e15,['1000兆。ここまで来る人、ほとんどいないんですよ。','wow']],[1e18,['100京……宇宙の恒星の、千分の一です。あと少し。','smile']],[1e20,['残り、たったの10%。……夜が、静かになってきましたね。','n']]];
const TL=[null,['網ですね。進みながら、広く掃けます。','smile'],['吸引ビーム！ ねらった星を、押している間ずっと吸います。','wow'],['重力井戸。範囲ごと引き寄せます。','wow'],['銀河じょうご。もう、星を「数える」ことはできませんね。','wow'],['星ハーベスタ……星の川が、流れています。','wow'],['時空圧縮機。宇宙が、小さくなっていく音がします。','n']];
let selTool=()=>S.sel;
function top(){ $('cr').textContent=fmtJ(S.cr);const cap=bagCap();$('bag').firstElementChild.style.width=Math.min(100,S.bag/cap*100)+'%';$('bag').classList.toggle('full',S.bag>=cap*.98);$('bagt').textContent='貨物 '+fmtJ(S.bag)+' / '+fmtJ(cap);
 $('tn').textContent=TN[S.sel]+'  Lv'+(S.lv[S.sel]+1);$('rate').textContent='1秒あたり '+fmtJ(rate(S.sel))+(autoRate()?' ＋自動 '+fmtJ(autoRate()):'');
 $('stt').textContent=fmtJ(S.stars)+' 個';const lg=S.stars<1?0:Math.log10(S.stars)/21;$('pb').firstElementChild.style.width=(lg*100).toFixed(1)+'%';
 const p=S.stars/GOAL*100;$('pct').textContent=p<=0?'宇宙の 0%':p<1e-4?'宇宙の 1京分の1以下':p<.001?'宇宙の '+p.toExponential(1).replace('e-','×10⁻')+'%':'宇宙の '+p.toFixed(p<10?3:1)+'%';$('quest').innerHTML='📋 任務: '+Q.t+' <b>'+fmtJ(S.q.p)+'/'+fmtJ(Q.need)+'</b>';cmpUpd();teamHud();$('tool').innerHTML=TN[S.sel].replace(/(.{4})/,'$1<br>')}
$('pb').insertAdjacentHTML('beforeend',Array.from({length:20},(_,i)=>`<u style="left:${(i+1)/21*100}%"></u>`).join(''));
// ───── ショップ ─────
let ptab=0,stab=0;
function shop(){const el=$('shl');$('shtabs').innerHTML=['ショップ','スキル'+(spLeft()>0?' ●':''),'マルチ'].map((t,i)=>`<button type="button" class="${ptab===i?'on':''}" data-p="${i}">${t}</button>`).join('');
 [...$('shtabs').children].forEach(b=>b.onclick=()=>{ptab=+b.dataset.p;shop()});
 if(ptab===0)return rShop(el);if(ptab===1)return rSkill(el);return rMp(el)}
function rShop(el){const L=[],add=(t,d,c,fn,dis,tab)=>L.push({t,d,c:c*cm(),fn,dis,tab});
 if(S.own<7)add('道具: '+TN[S.own],TD[S.own]+(S.own>1?'（操作が変わります）':''),TOOLC[S.own],()=>{S.own++;S.sel=S.own-1;chime();radio(TL[S.own-1]);msg(TN[S.sel]+' を手に入れた')},0,0);
 for(let k=1;k<S.own;k++){add(`${TN[k]} 強化 Lv${S.lv[k]}/${LVC}`,`集める量 ×${PW_M}（現在 毎秒 ${fmtJ(rate(k))}）`,PWB[k]*Math.pow(PW_G,S.lv[k]),()=>S.lv[k]++,S.lv[k]>=LVC,0);
  add(`${TN[k]} 射程拡張 Lv${S.rg[k]}/6`,'射程と吸引の広さ +10%',PWB[k]*2.5*Math.pow(2.1,S.rg[k]),()=>S.rg[k]++,S.rg[k]>=6,0);
  add(`自動回収機: ${TN[k]} ×${S.au[k]}/${aucap()}`,`手を離しても毎秒 ${fmtJ(B[k]*AU_R*mult(k)*gb()*aum()*ym())} 個ずつ集める`,AUC[k+1]*Math.pow(AU_G,S.au[k]),()=>S.au[k]++,S.au[k]>=aucap(),1)}
 if(S.own<2)L.push({t:'（道具を買うと、強化や自動回収機が並びます）',d:'',c:0,dis:1,tab:1});
 add(`買取価格 Lv${S.pr}/${PRCAP}`,`星1つの値段 ×${PR_M}（いま ${price().toFixed(2)}）`,PRC0*Math.pow(PR_G,S.pr),()=>S.pr++,S.pr>=PRCAP,2);
 add(`貨物室 Lv${S.bg}/10`,'ためておける量が増える',200*F[2]*Math.pow(2.2,S.bg),()=>S.bg++,S.bg>=10,2);
 add(`推進器 Lv${S.sp}/8`,'飛ぶのが速くなる',400*Math.pow(3,S.sp),()=>S.sp++,S.sp>=8,2);
 add(`幸運 Lv${S.lk}/6`,'超新星・彗星の報酬 +25%／Lv',600*F[2]*Math.pow(3,S.lk),()=>S.lk++,S.lk>=6,2);
 el.innerHTML='<div class="tb">'+['道具・強化','自動回収','その他'].map((t,i)=>`<button type="button" class="${stab===i?'on':''}" data-s="${i}">${t}</button>`).join('')+'</div>';
 [...el.querySelectorAll('.tb button')].forEach(b=>b.onclick=()=>{stab=+b.dataset.s;shop()});
 $('shcr').textContent='クレジット '+fmtJ(S.cr);
 L.filter(i=>i.tab===stab).forEach(i=>{const d=document.createElement('div');d.className='it';d.innerHTML=`<span>${i.t}<small>${i.d}</small></span>`;const b=document.createElement('button');b.type='button';if(i.c||!i.dis){b.textContent=i.dis?'MAX':fmtJ(i.c);b.disabled=i.dis||S.cr<i.c;b.onclick=()=>{if(S.cr<i.c)return;S.cr-=i.c;i.fn();tone(880,.15,.1,'triangle');save();shop();top()};d.append(b)}el.append(d)})}
function rSkill(el){const left=spLeft();$('shcr').innerHTML=`スキルポイント <b style="font-size:1.1rem">${left}</b>　<small>（獲得${spEarned()}：星の桁・任務3回ごと・天体発見・超新星）</small>`;el.innerHTML='';
 BR.forEach(([b,nm,col])=>{const h=document.createElement('div');h.style.cssText=`margin:12px 0 2px;font-weight:900;color:${col};font-size:.85rem`;h.textContent='◆ '+nm+'ツリー';el.append(h);
  const dep=id=>SKM[id][5].length?1+dep(SKM[id][5][0]):0;
  SKD.filter(s=>s[1]===b).forEach(s=>{const own=sk(s[0]),ok=s[5].every(sk),d=document.createElement('div');d.className='it';d.style.cssText=`margin-left:${dep(s[0])*14}px;border-color:${own?col:'#ffffff22'};opacity:${own||ok?1:.45};${own?'background:'+col+'22':''}`;
   d.innerHTML=`<span>${dep(s[0])?'└ ':''}${s[2]}<small>${s[3]}${!ok?'　要:'+s[5].map(r=>SKM[r][2]).join('・'):''}</small></span>`;const bt=document.createElement('button');bt.type='button';bt.style.minWidth='78px';bt.textContent=own?'習得':'SP '+s[4];bt.disabled=own||!ok||left<s[4];bt.onclick=()=>{S.sk.push(s[0]);chime([660,880,1175]);msg('「'+s[2]+'」を習得');save();shop();top()};d.append(bt);el.append(d)})})}
function dock(){if(S.bag>0){qev('dock');const g=S.bag*price();S.cr+=g;emitDock(g);S.bag=0}}
function emitDock(g){tone(660,.2,.08,'triangle');$('gain').textContent='納品 +'+fmtJ(g);$('gain').classList.remove('p');void $('gain').offsetWidth;$('gain').classList.add('p')}
const shopOpen=()=>$('shop').classList.contains('on');
$('shopb').onclick=()=>{au();dock();ptab=0;shop();$('shop').classList.add('on')};$('skb').onclick=()=>{au();ptab=1;shop();$('shop').classList.add('on')};$('mpb').onclick=()=>{au();ptab=2;shop();$('shop').classList.add('on')};$('cl').onclick=()=>$('shop').classList.remove('on');$('shop').addEventListener('click',e=>{if(e.target===$('shop'))$('shop').classList.remove('on')});
$('tool').onclick=()=>{au();S.sel=(S.sel+1)%S.own;tone(500+S.sel*60,.12,.08);msg(TN[S.sel]+'：'+TD[S.sel]);top()};
// ───── 操作 ─────
let yaw=0,pitch=0,mv={x:0,y:0},keys={},started=false,tapQ=0;
const vel3=new T.Vector3();
{const joy=$('joy'),stk=$('stick'),kn=stk.firstElementChild;let jid=null,jc=null,lid=null,lp=null;
 const down=e=>{if(!started||shopOpen())return;au();for(const t of e.changedTouches){if(t.clientX<innerWidth*.48&&t.clientY>innerHeight*.5&&jid===null){jid=t.identifier;jc=[t.clientX,t.clientY];stk.style.display='block';stk.style.left=jc[0]+'px';stk.style.top=jc[1]+'px'}else if(t.clientX>=innerWidth*.35&&lid===null&&!t.target.closest('.btn')){lid=t.identifier;lp=[t.clientX,t.clientY]}}};
 const move=e=>{if(shopOpen())return;for(const t of e.changedTouches){if(t.identifier===jid){let dx=t.clientX-jc[0],dy=t.clientY-jc[1];const L=Math.hypot(dx,dy),m=48;if(L>m){dx*=m/L;dy*=m/L}mv.x=dx/m;mv.y=dy/m;kn.style.transform=`translate(${dx}px,${dy}px)`}else if(t.identifier===lid){yaw-=(t.clientX-lp[0])*.005;pitch=Math.max(-1.45,Math.min(1.45,pitch-(t.clientY-lp[1])*.005));lp=[t.clientX,t.clientY]}}e.preventDefault()};
 const up=e=>{for(const t of e.changedTouches){if(t.identifier===jid){jid=null;mv.x=mv.y=0;stk.style.display='none';kn.style.transform=''}if(t.identifier===lid)lid=null}};
 addEventListener('touchstart',down,{passive:false});addEventListener('touchmove',move,{passive:false});addEventListener('touchend',up);addEventListener('touchcancel',up);
 let md=false,mp=null;addEventListener('mousedown',e=>{if(started&&!e.target.closest('.btn,#shop,#radio')){md=true;mp=[e.clientX,e.clientY];au()}});addEventListener('mouseup',()=>md=false);addEventListener('mousemove',e=>{if(!md)return;yaw-=(e.clientX-mp[0])*.004;pitch=Math.max(-1.45,Math.min(1.45,pitch-(e.clientY-mp[1])*.004));mp=[e.clientX,e.clientY]});
 addEventListener('keydown',e=>{keys[e.code]=1;if(e.code==='Space'){hold=true;e.preventDefault()}});addEventListener('keyup',e=>{keys[e.code]=0;if(e.code==='Space')hold=false})}
{const a=$('act');const on=e=>{e.preventDefault();if(!started)return;au();hold=true;a.classList.add('on');if(S.sel===0)tapQ=1};const off=e=>{e.preventDefault();hold=false;a.classList.remove('on')};
 a.addEventListener('touchstart',on,{passive:false});a.addEventListener('touchend',off);a.addEventListener('touchcancel',off);a.addEventListener('mousedown',on);addEventListener('mouseup',off)}
// ───── 回収の核 ─────
let accY=0,popT=0,gateS=1,charge=0,wellP=new T.Vector3(),flowN=0;
const SHIP=new T.Vector3();
function gain(y,manual){if(y<=0)return;const cap=bagCap();if(manual){if(S.bag>=cap){once('full',()=>radio(['貨物がいっぱいです。母艦に近づくか、🛒を押すと納品できます。','n']));return 0}y=Math.min(y,cap-S.bag);S.bag+=y}else S.cr+=y*price();S.stars+=y;qev('stars',y);return y}
function absorb(i){const x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2],c=[col[i*3],col[i*3+1],col[i*3+2]];if(flowN<14){emit(x,y,z,c,2,3);flowN++}spawn(i,true);if(rnd()<.4&&performance.now()-lastBeep>70){lastBeep=performance.now();tone(900+rnd()*900,.07,.035,'sine')}}
function collect(dt,time){
 const k=S.sel,ts=tsx(k);let inCone=0;cam.updateMatrixWorld();cam.getWorldDirection(v4);const fx=v4.x,fy=v4.y,fz=v4.z;const cx=cam.position.x,cy=cam.position.y,cz=cam.position.z;
 const active=hold&&k>0&&S.stars<GOAL*2;
 let wx,wy,wz;if(k===3||k===6){wx=cx+fx*(k===3?ts.r*.8:0);wy=cy+fy*(k===3?ts.r*.8:0);wz=cz+fz*(k===3?ts.r*.8:0)}
 const wr=k===3?ts.r*.7:ts.r;
 if(k===0&&tapQ){tapQ=0;let best=-1,bc=.9;for(let i=0;i<NS;i++){if(st[i])continue;const dx=pos[i*3]-cx,dy=pos[i*3+1]-cy,dz=pos[i*3+2]-cz,d=Math.hypot(dx,dy,dz);if(d>ts.r||d<1)continue;const c=(dx*fx+dy*fy+dz*fz)/d;if(c>bc){bc=c;best=i}}
  if(best>=0){st[best]=1;col[best*3]=col[best*3+1]=col[best*3+2]=1.6;const g=gain(rate(0),true);if(g){showGain(g)}tone(1200,.08,.08);S.tut=Math.max(S.tut,1)}else msg('星にむけて、タップ！')}
 if(k===0&&hold&&!tapQ){charge+=dt;if(charge>.32){charge=0;tapQ=1}}else if(k!==0)charge=0;
 for(let i=0;i<NS;i++){const x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2],dx=x-cx,dy=y-cy+.6,dz=z-cz,d2=dx*dx+dy*dy+dz*dz;
  if(!st[i]){
   if(d2>RF*RF*1.35){spawn(i,false);continue}
   if(active){let inn=false;if(k===3||k===6){const ex=x-wx,ey=y-wy,ez=z-wz;inn=ex*ex+ey*ey+ez*ez<wr*wr}else if(d2<ts.r*ts.r){const d=Math.sqrt(d2)+1e-4;inn=(dx*fx+dy*fy+dz*fz)/d>ts.c}
    if(inn){st[i]=1;inCone++}}}
  if(st[i]){const d=Math.sqrt(d2)+1e-4;if(d<(k===0?1.8:2.2)){absorb(i);continue}
   const sp=(k===0?9:12+k*10)+ (1/Math.max(d*.04,.08));let vx=vel[i*3],vy=vel[i*3+1],vz=vel[i*3+2];const ax=-dx/d,ay=-dy/d,az=-dz/d,f=Math.min(1,dt*7);vx+=(ax*sp-vx)*f;vy+=(ay*sp-vy)*f;vz+=(az*sp-vz)*f;vel[i*3]=vx;vel[i*3+1]=vy;vel[i*3+2]=vz;pos[i*3]+=vx*dt;pos[i*3+1]+=vy*dt;pos[i*3+2]+=vz*dt;
   col[i*3]=Math.min(2,col[i*3]+dt*2);col[i*3+1]=Math.min(2,col[i*3+1]+dt*2);col[i*3+2]=Math.min(2,col[i*3+2]+dt*2);if(k>0)inCone++}}
 flowN=0;
 // 収量(実数)
 if(active){const need=ts.n;let g=Math.min(1,inCone/need)*hotMul;let sp=1;if(k===1){sp=Math.min(1,vel3.length()/(maxSpd()*.45));g*=sp;if(sp<.3&&hold)once('sweep',()=>msg('網は、前へ飛びながら使います'))}
  if(k===6){charge=Math.min(1,charge+dt*.5);g*=.35+.65*charge}else charge=0;
  gateS=g;const y=gain(rate(k)*dt*g,true);if(y){accY+=y;popT+=dt;if(popT>.55){popT=0;showGain(accY);accY=0}}}else{gateS=0;if(k===6)charge=0}
 // 見た目
 const tc=new T.Color(TC[k]);beamM.color.copy(tc);
 const on=active?1:0;beamM.opacity+=((on?.1+.04*Math.sin(time*18):0)-beamM.opacity)*Math.min(1,dt*10);
 beam.visible=beamM.opacity>.004&&k!==3&&k!==6;if(beam.visible){const rad=Math.sqrt(1-Math.min(.99,Math.max(0,ts.c))**2)/Math.max(.1,ts.c);beam.scale.set(rad*ts.r*.9,rad*ts.r*.9,ts.r*.9)}
 beam2.material.opacity+=((on&&k===2?.5:0)-beam2.material.opacity)*Math.min(1,dt*10);beam2.visible=beam2.material.opacity>.01;beam2.scale.z=ts.r;
 well.material.opacity+=((on&&k===3?.18:0)-well.material.opacity)*Math.min(1,dt*10);well.visible=well.material.opacity>.01;if(well.visible){well.position.set(wx,wy,wz);well.scale.setScalar(wr*(1+.04*Math.sin(time*9)));well.rotation.y+=dt}
 const sw=on&&k===6;shock.visible=sw;if(sw){const ph=(time*.8)%1;shock.position.set(0,0,-3);shock.scale.setScalar(.5+ph*(10+charge*30));shock.material.opacity=(1-ph)*.5*charge}
 if(hum){const t=ac.currentTime;humG.gain.setTargetAtTime(on?.05+k*.01:0,t,.1);hum.frequency.setTargetAtTime(48+k*16+gateS*30,t,.15);humF.frequency.setTargetAtTime(240+k*160+gateS*400,t,.2)}
 return active}
function showGain(g){const e=$('gain');e.textContent='+'+fmtJ(g);e.classList.remove('p');void e.offsetWidth;e.classList.add('p')}

// ───── 発見・イベント・任務 ─────
function lmTex(h){const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');let gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'#fff');gr.addColorStop(.12,`hsla(${h},90%,75%,.95)`);gr.addColorStop(.4,`hsla(${h},90%,55%,.35)`);gr.addColorStop(1,'transparent');g.fillStyle=gr;g.fillRect(0,0,128,128);g.strokeStyle=`hsla(${h},90%,80%,.5)`;g.lineWidth=2;g.beginPath();g.ellipse(64,64,58,20,.5,0,6.283);g.stroke();g.beginPath();g.ellipse(64,64,58,20,-.5,0,6.283);g.stroke();return new T.CanvasTexture(c)}
const LMN=['琴座のゆりかご','赤い巨星の亡霊','かに星雲のかけら','連星のゆりかご','パルサーの灯台','星の墓場','暗黒星雲','渦巻きの中心','古い球状星団','彗星の巣','ブラックホールの縁','最果ての光'];
const LMH=[200,10,330,50,260,150,280,30,220,170,0,45];
const lms=LMN.map((n,i)=>{const a=i*2.399,e=Math.sin(i*1.7)*.6,d=240+i*95;const s=new T.Sprite(new T.SpriteMaterial({map:lmTex(LMH[i]),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.position.set(Math.cos(a)*Math.cos(e)*d,Math.sin(e)*d,Math.sin(a)*Math.cos(e)*d);s.scale.setScalar(46);sc.add(s);return s});
const novaS=new T.Sprite(new T.SpriteMaterial({map:lmTex(40),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));novaS.visible=false;sc.add(novaS);
const comS=new T.Sprite(new T.SpriteMaterial({map:lmTex(190),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));comS.visible=false;sc.add(comS);
let novaW=-1,nova=null,novaT=35,com=null,comT=14,hotMul=1,hotShown=0;
const QK=['stars','comet','nova','disc','dock'];
function qdef(n){let k=QK[n%5];if(k==='disc'&&S.disc.length>=12)k='stars';const r=rate(S.sel),rw=r*price()*150+60;
 if(k==='stars'){const need=Math.max(15,Math.floor(r*90));return{k,need,rw,t:'星を'+fmtJ(need)+'個集める'}}
 if(k==='comet')return{k,need:2,rw,t:'彗星をつかまえる'};if(k==='nova')return{k,need:1,rw,t:'超新星を回収する'};if(k==='disc')return{k,need:1,rw,t:'未発見の天体を見つける'};return{k,need:3,rw,t:'母艦で納品する'}}
let Q=qdef(S.q.n);
function qev(k,a=1){if(Q.k!==k)return;S.q.p+=a;if(S.q.p>=Q.need){S.cr+=Q.rw;msg('任務達成！ +'+fmtJ(Q.rw)+' クレジット');chime([660,880]);S.q.n++;S.q.p=0;Q=qdef(S.q.n)}}
function bonus(x,y,z,k,mul){const b=rate(S.sel)*mul;S.stars+=b;S.cr+=b*price();showGain(b);emit(x,y,z,[1,.9,.6],40,14);chime();qev('stars',b)}
function events(dt,now){
 hotMul=1;
 lms.forEach((s,i)=>{const got=S.disc.includes(i),d=s.position.distanceTo(cam.position);s.material.opacity=got?.55:.75+.25*Math.sin(now*2+i);s.scale.setScalar((got?30:46)*(1+.06*Math.sin(now*3+i)));
  if(!got&&d<48*(sk('x2')?1.6:1)){S.disc.push(i);chime([392,523,659,784,1047]);radio([`「${LMN[i]}」を発見！ ここでは星がたくさん集まりますよ。`,'wow']);msg('天体を発見！ 回収量 +5%');qev('disc');emit(s.position.x,s.position.y,s.position.z,[1,.8,.5],60,20);save()}
  if(got&&d<(sk('x3')?300:180))hotMul=sk('x6')?3:2});
 if(hotMul>1){if(!hotShown)msg('ホットゾーン！ 回収量 ×2');hotShown=1}else hotShown=0;
 novaT-=dt;if(room&&!nova&&started){const w=Math.floor(Date.now()/90000);if(w!==novaW){novaW=w;let h=0;for(const ch of room+w)h=(h*31+ch.charCodeAt(0))>>>0;const r1=((h%1000)/1000),r2=(((h>>>10)%1000)/1000),r3=(((h>>>20)%1000)/1000);nova={p:new T.Vector3((r1-.5)*500,(r2-.5)*200,(r3-.5)*500-60),t:80-(Date.now()%90000)/1000};if(nova.t<20)nova=null;else{novaS.visible=true;msg('✨超新星が爆発！（仲間と共通の場所）')}}}if(!room&&!nova&&novaT<=0&&started){const d=new T.Vector3(rnd()*2-1,(rnd()-.5)*.6,rnd()*2-1).normalize();nova={p:cam.position.clone().addScaledVector(d,80+rnd()*60),t:45};novaS.visible=true;msg('✨超新星が爆発！ 近づいて回収');once('nova1',()=>radio(['超新星です！ 消える前に近づいて、回収してください。','wow']));chime([880,1175])}
 if(nova){nova.t-=dt;novaS.position.copy(nova.p);novaS.scale.setScalar(12+5*Math.sin(now*9));const d=nova.p.distanceTo(cam.position);if(d<8){bonus(nova.p.x,nova.p.y,nova.p.z,0,30*(1+.25*S.lk));S.nv++;qev('nova');nova=null;novaS.visible=false;novaT=(50+rnd()*50)*(sk('x4')?.65:1)}else if(nova.t<=0){nova=null;novaS.visible=false;novaT=40;msg('超新星は消えてしまった…')}}
 comT-=dt;if(!com&&comT<=0&&started){const d=new T.Vector3(rnd()*2-1,(rnd()-.5)*.6,rnd()*2-1).normalize(),pe=new T.Vector3(-d.z,0,d.x).normalize();com={p:cam.position.clone().addScaledVector(d,70+rnd()*40).addScaledVector(pe,-60),v:pe.multiplyScalar(30+rnd()*14),t:5};comS.visible=true;once('com1',()=>radio(['彗星です！ 画面の中心に重ねて、ボタンを押してつかまえて。','smile']))}
 if(com){com.p.addScaledVector(com.v,dt);com.t-=dt;comS.position.copy(com.p);comS.scale.setScalar(7);emit(com.p.x,com.p.y,com.p.z,[.5,.85,1],2,1.2);v3.copy(com.p).sub(cam.position);const d=v3.length();cam.getWorldDirection(v4);if(hold&&v3.dot(v4)/d>(sk('x5')?.97:.985)&&d<170){bonus(com.p.x,com.p.y,com.p.z,0,12*(1+.25*S.lk)*(sk('x5')?1.5:1));qev('comet');com.t=0;comS.visible=false;com=null;comT=18+rnd()*20}else if(com.t<=0){com=null;comS.visible=false;comT=14+rnd()*14}}
}
function cmpUpd(){let tg=null,nm='';if(nova){tg=nova.p;nm='超新星'}else{let bd=1e9;lms.forEach((s,i)=>{if(S.disc.includes(i))return;const d=s.position.distanceTo(cam.position);if(d<bd){bd=d;tg=s.position;nm='未発見の天体'}})}
 const e=$('cmp');if(!tg){e.textContent='天体 12/12 発見ずみ';return}
 v3.copy(tg).sub(cam.position);const d=v3.length();v3.applyQuaternion(cam.quaternion.clone().invert());const ang=Math.atan2(v3.x,v3.y);e.innerHTML=`<span style="display:inline-block;transform:rotate(${ang}rad);font-size:.9rem">▲</span> ${nm} ${Math.round(d)}m<br>発見 ${S.disc.length}/12`}

// ───── マルチプレイ(最大4人・ルームコード) ─────
const FBX={key:'AIzaSyAfw3zQoY2hgQHkKo--LQhmLEbYCEVZf7k',db:'https://hoshikuzu-bf29e-default-rtdb.asia-southeast1.firebasedatabase.app',auth:'https://identitytoolkit.googleapis.com/v1/accounts:signUp',refresh:'https://securetoken.googleapis.com/v1/token'};
const NETK='hoshi_net',SNET='hoshi_star_net';
const nets=k=>{try{return JSON.parse(localStorage.getItem(k))||{}}catch{return{}}};
let me=nets(SNET),tok=null,exp=0;
function ident(){const mn=nets(NETK);return mn.acc&&mn.refresh?{refresh:mn.refresh,uid:mn.uid,acc:true}:{refresh:me.refresh,uid:me.uid,acc:false}}
async function token(){if(tok&&Date.now()<exp)return tok;const id=ident();
 const keep=(t,rf,uid,sec)=>{tok=t;exp=Date.now()+(Math.max(60,Math.min(3600,+sec||3600))-90)*1000;if(id.acc){const m=nets(NETK);m.refresh=rf;localStorage.setItem(NETK,JSON.stringify(m))}else{me={refresh:rf,uid};localStorage.setItem(SNET,JSON.stringify(me))}return t};
 if(id.refresh){const r=await fetch(`${FBX.refresh}?key=${FBX.key}`,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(id.refresh)});if(r.ok){const j=await r.json();return keep(j.id_token,j.refresh_token,j.user_id,j.expires_in)}if(r.status>=500||r.status===429)throw new Error('auth '+r.status);if(id.acc)throw new Error('relogin')}
 const r=await fetch(`${FBX.auth}?key=${FBX.key}`,{method:'POST',headers:{'Content-Type':'application/json'},body:'{"returnSecureToken":true}'});if(!r.ok)throw new Error('auth '+r.status);const j=await r.json();return keep(j.idToken,j.refreshToken,j.localId,j.expiresIn)}
async function req(method,path,body){const t=await token(),r=await fetch(`${FBX.db}/${path}.json?auth=${t}`,{method,body:body===undefined?undefined:JSON.stringify(body)});if(!r.ok)throw new Error('db '+r.status);return r.json()}
const myUid=()=>ident().uid||me.uid;
const MC=[120,300,50,190],MX=4;
let room=null,mates={},mpBusy=false,mpMsg='',ctr=0,emo='',emoT=0,mpAt=0;
const myName=()=>S.nm||('回収員'+String(myUid()||'').slice(0,3));
function labTex(t,h){const c=document.createElement('canvas');c.width=256;c.height=64;const g=c.getContext('2d');g.font='bold 30px sans-serif';g.textAlign='center';g.fillStyle=`hsl(${h},90%,75%)`;g.shadowColor='#000';g.shadowBlur=6;g.fillText(t,128,42);return new T.CanvasTexture(c)}
const mk=[0,1,2].map(i=>{const g=new T.Group(),s=new T.Sprite(new T.SpriteMaterial({map:lmTex(MC[i+1]),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.scale.setScalar(5);const l=new T.Sprite(new T.SpriteMaterial({transparent:true,depthWrite:false}));l.scale.set(8,2,1);l.position.y=2.4;g.add(s,l);g.visible=false;sc.add(g);return{g,l,key:''}});
async function mpTick(){if(!room||mpBusy)return;mpBusy=true;try{const uid=myUid();
 await req('PUT',`star/rooms/${room}/${uid}`,{n:myName(),x:+cam.position.x.toFixed(1),y:+cam.position.y.toFixed(1),z:+cam.position.z.toFixed(1),s:S.stars,t:++ctr,e:emoT>Date.now()?emo:'',h:MC[0]});
 const all=(await req('GET',`star/rooms/${room}`))||{};const now=Date.now();
 for(const u in all){if(u===uid)continue;const d=all[u],m=mates[u];if(!m||m.t!==d.t){mates[u]=Object.assign(m||{p:new T.Vector3(d.x,d.y,d.z)},d,{seen:now,tp:new T.Vector3(d.x,d.y,d.z)})}}
 for(const u in mates)if(now-mates[u].seen>15000||!(u in all))delete mates[u];
 mpMsg='';}catch(e){mpMsg='通信エラー（再接続中）'}mpBusy=false}
function mpUpdate(dt){TM=1;if(!room)return;if(Date.now()-mpAt>900){mpAt=Date.now();mpTick()}
 const ids=Object.keys(mates).slice(0,3);let n=0;
 mk.forEach((m,i)=>{const u=ids[i];if(!u){m.g.visible=false;return}const d=mates[u];m.g.visible=true;d.p.lerp(d.tp,Math.min(1,dt*1.6));m.g.position.copy(d.p);const key=d.n+d.e;if(m.key!==key){m.key=key;m.l.material.map=labTex((d.n||'?')+(d.e?' '+d.e:''),MC[i+1]);m.l.material.needsUpdate=true}
  const dist=d.p.distanceTo(cam.position);TM+=dist<150?.2:.05;n++});
 if(n&&!done.mpb){done.mpb=1;chime([523,784,1047]);radio(['仲間が来ました！ 近くで集めると、お互いの収量が上がります。','smile'])}}
function teamHud(){if(!room){$('team').innerHTML='';return}const rows=Object.values(mates).slice(0,3).map(d=>{const dist=Math.round(d.p?d.p.distanceTo(cam.position):0);return`<span style="color:hsl(${MC[1]},90%,75%)">●</span> ${d.n} ${fmtJ(d.s)} <small>${dist}m${d.e?' '+d.e:''}</small>`});$('team').innerHTML=`👥 ${room}　収量×${TM.toFixed(2)}<br>`+rows.join('<br>')+(mpMsg?'<br>'+mpMsg:'')}
async function mpJoin(code,create){code=(code||'').toUpperCase().trim();if(!/^[A-Z0-9]{5}$/.test(code)){mpMsg='コードは英数字5文字です';shop();return}
 try{mpMsg='確認中…';shop();const uid=await (async()=>{await token();return myUid()})();
  if(!create){const a=(await req('GET',`star/rooms/${code}`))||{};await new Promise(r=>setTimeout(r,1600));const b=(await req('GET',`star/rooms/${code}`))||{};const act=Object.keys(b).filter(u=>u!==uid&&a[u]&&a[u].t!==b[u].t);if(!Object.keys(b).length){mpMsg='そのルームは見つかりません';shop();return}if(act.length>=MX-1){mpMsg='満員です（最大4人）';shop();return}}
  room=code;mates={};mpAt=0;mpMsg='';shop();top()}catch(e){mpMsg='つながりませんでした: '+e.message;shop()}}
async function mpLeave(){const r=room;room=null;mates={};TM=1;mk.forEach(m=>m.g.visible=false);try{await req('DELETE',`star/rooms/${r}/${myUid()}`)}catch{}shop();top()}
function rMp(el){$('shcr').textContent='フレンドと最大4人でいっしょに集める';el.innerHTML='';
 const add=h=>{const d=document.createElement('div');d.className='it';d.style.display='block';d.innerHTML=h;el.append(d);return d};
 const nd=add(`<span>なまえ<small>仲間に表示されます</small></span><input id="mpn" maxlength="8" value="${S.nm||''}" placeholder="${myName()}" style="width:100%;margin-top:6px;padding:9px;border-radius:9px;border:1px solid #fff5;background:#0008;color:#fff;font-size:.9rem">`);
 nd.querySelector('input').onchange=e=>{S.nm=e.target.value.slice(0,8);save()};
 if(!room){const d=add(`<span>ルームに入る<small>だれかがルームを作り、5文字のコードをフレンドに教えます。同じコードで入ると合流できます。</small></span><button type="button" id="mpc" style="margin-top:8px;width:100%">🚀 ルームを作る</button><div style="display:flex;gap:6px;margin-top:8px"><input id="mpi" maxlength="5" placeholder="コード" style="flex:1;padding:9px;border-radius:9px;border:1px solid #fff5;background:#0008;color:#fff;font-size:1rem;text-transform:uppercase"><button type="button" id="mpj" style="min-width:90px">入る</button></div>`);
  d.querySelector('#mpc').onclick=()=>{const A='ABCDEFGHJKMNPQRSTUVWXYZ23456789';let cd='';for(let i=0;i<5;i++)cd+=A[Math.random()*A.length|0];mpJoin(cd,true)};
  d.querySelector('#mpj').onclick=()=>mpJoin(d.querySelector('#mpi').value,false);
  if(mpMsg)add(`<span style="color:#ffb0b0">${mpMsg}</span>`)}
 else{const d=add(`<span>ルーム <b style="font-size:1.4rem;letter-spacing:.2em;color:#ffe27a">${room}</b><small>このコードをフレンドに送ろう（最大4人）。仲間が近いほど収量アップ：150m以内 +20%／遠くても +5%。いまの収量 ×${TM.toFixed(2)}</small></span>`);
  const L=['👋','✨','🚀','❤'];const eb=document.createElement('div');eb.style.cssText='display:flex;gap:8px;margin-top:8px';L.forEach(x=>{const b=document.createElement('button');b.type='button';b.textContent=x;b.style.cssText='flex:1;font-size:1.3rem';b.onclick=()=>{emo=x;emoT=Date.now()+4000;tone(900,.1,.08)};eb.append(b)});d.append(eb);
  const lv=document.createElement('button');lv.type='button';lv.textContent='ルームを出る';lv.style.cssText='margin-top:8px;width:100%';lv.onclick=mpLeave;d.append(lv);
  Object.values(mates).slice(0,3).forEach(m=>add(`<span>● ${m.n}<small>集めた星 ${fmtJ(m.s)} 個</small></span>`));if(mpMsg)add(`<span style="color:#ffb0b0">${mpMsg}</span>`)}}
// ───── ループ ─────
let last=0,sv=0,tt=0,shake=0,fov=72,gm=0;
function save(){S.off=Date.now();try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}}
let ended=false;
function frame(ts){requestAnimationFrame(frame);const now=ts/1000;let dt=Math.min(.05,now-last);last=now;if(!last||dt<=0){return}
 SM.uniforms.t.value=now;
 if(started){tt+=dt;S.t+=dt;
  // 移動
  if(!shopOpen()){let ix=mv.x,iy=mv.y;if(keys.KeyW||keys.ArrowUp)iy=-1;if(keys.KeyS||keys.ArrowDown)iy=1;if(keys.KeyA||keys.ArrowLeft)ix=-1;if(keys.KeyD||keys.ArrowRight)ix=1;
   const a=new T.Vector3(ix,0,iy);if(a.length()>1)a.normalize();a.applyEuler(new T.Euler(pitch,yaw,0,'YXZ'));const m=maxSpd();vel3.lerp(a.multiplyScalar(m),Math.min(1,dt*2.2))}else vel3.multiplyScalar(.9);
  cam.position.addScaledVector(vel3,dt);
  cam.rotation.set(pitch+(rnd()-.5)*shake,yaw+(rnd()-.5)*shake,0);
  mpUpdate(dt);events(dt,now);if(tt>.4)collect(dt,now);
  // 自動
  const ar=autoRate();if(ar>0){const y=ar*dt;S.stars+=y;S.cr+=y*price();qev('stars',y)}
  // 母艦で納品
  if(S.bag>0&&(mom.position.distanceTo(cam.position)<60||(sk('e4')&&S.bag>=bagCap()*.9))){dock()}
  // 見た目: FOV, 揺れ
  const sp=vel3.length();fov+=(72+sp*.7+(hold?-4:0)-fov)*Math.min(1,dt*4);cam.fov=fov;cam.updateProjectionMatrix();
  shake=hold&&S.sel>0&&gateS>.2?.0016*(1+S.sel*.4)*gateS:0;
  // 背景を暗く(集めるほど宇宙が空っぽに)
  const prog=S.stars<1?0:Math.log10(S.stars)/21,dim=1-.72*prog;nebs.forEach(n=>n.material.opacity=n.userData.o*dim);sky.material.color.setScalar(.35+.65*dim);
  // 目標チェック
  while(gm<MS.length&&S.stars>=MS[gm][0]){const m=MS[gm++];radio(m[1]);chime([523,659,784].slice(0,2+(gm>4)))}
  if(S.stars>=GOAL&&!ended){ended=true;$('end').classList.add('on');chime([523,659,784,1047,1319,1568])}
  sv+=dt;if(sv>4){sv=0;save()}if(((sv*10)|0)%3===0)top()}
 // 描画更新
 sky.position.copy(cam.position);nebs.forEach(n=>n.position.add(0));const ng=new T.Vector3();
 mom.rotation.x+=dt*.05;mom.children.forEach(c=>{if(c.userData.p!==undefined)c.material.color.setHex(Math.sin(now*3+c.userData.p)>0?(c.userData.p%2?0x7fe8ff:0xffd27a):0x223344)});
 for(let i=0;i<NP;i++){if(pl[i]>0){pl[i]-=dt;pp[i*3]+=pv[i*3]*dt;pp[i*3+1]+=pv[i*3+1]*dt;pp[i*3+2]+=pv[i*3+2]*dt;ps[i]=Math.max(0,ps[i]-dt*1.5);if(pl[i]<=0)ps[i]=0}}
 geo.attributes.position.needsUpdate=geo.attributes.color.needsUpdate=geo.attributes.bt.needsUpdate=true;pg.attributes.position.needsUpdate=pg.attributes.size.needsUpdate=pg.attributes.color.needsUpdate=true;
 R.render(sc,cam)}
addEventListener('resize',rs);rs();
// ───── 開始 ─────
$('go').onclick=()=>{$('title').style.display='none';started=true;au();tt=0;
 if(S.off&&autoRate()>0){const s=Math.min((sk('a4')?24:12)*3600,(Date.now()-S.off)/1000)*(sk('a1')?.75:.5);if(s>60){const y=autoRate()*s;S.stars+=y;S.cr+=y*price();setTimeout(()=>msg('おるすばんで '+fmtJ(y)+' 個集まっていました'),1500)}}
 while(gm<MS.length&&S.stars>=MS[gm][0])gm++;
 setTimeout(()=>radio(S.stars>0?['おかえりなさい、回収員さん。続きを集めましょう。','smile']:['……聞こえますか？ こちらミオ。宇宙にある星を、ぜんぶ集めるお仕事です。','n','まずは目の前の星を、右下のボタンでタップしてつまんでください。','smile']),700);top()};
$('endc').onclick=()=>$('end').classList.remove('on');
document.addEventListener('visibilitychange',()=>{if(document.hidden)save()});addEventListener('pagehide',save);
window.G={S,cam,collect,gain,save,shop,top,TS,B,rate,price,autoRate,fmtJ,get hold(){return hold},set hold(v){hold=v},set tapQ(v){tapQ=v},set started(v){started=v},start(){$('go').click()},st,pos,NS,mom,ev(){novaT=0;comT=0},get nova(){return nova},get com(){return com},get Q(){return Q}};
requestAnimationFrame(frame);
})();
