// ══ リアル寄りのワールド（質感・空・天気）══ すべて端末内で作る絵。同じ絵は使い回す
const HGT={'#':3.2,P:5.2,B:1.15,C:2.6,D:2.6,E:2.6,W:1,S:1,R:1.5,Y:1.3,N:6,V:1.6},CS=2;
const HC={'#':'#8d97c4',P:'#b9bfd8',B:'#a87c46',C:'#b34a3a',D:'#3a6aa8',E:'#3f8a68',W:'#aeb2b8',S:'#b8a070',R:'#8a8a84',Y:'#4f8a48',N:'#4a7a3a',V:'#7a8a9a'};
const SZ=()=>isLite()?128:256,cl=v=>v<0?0:v>255?255:v,mx=(a,b,t)=>a+(b-a)*t;
function mulb(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const NZ=(()=>{const r=mulb(7),n=64,g=new Float32Array(n*n);for(let i=0;i<g.length;i++)g[i]=r();return{g,n}})();
function vn(x,y,px,py){py=py||px;const xi=Math.floor(x),yi=Math.floor(y),fx=x-xi,fy=y-yi,sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy),x0=((xi%px)+px)%px,x1=(x0+1)%px,y0=((yi%py)+py)%py,y1=(y0+1)%py,g=NZ.g,a=g[y0*64+x0],b=g[y0*64+x1],c=g[y1*64+x0],d=g[y1*64+x1];return a+(b-a)*sx+(c-a)*sy+(a-b-c+d)*sx*sy}
function fbm(u,v,px,py,o){let s=0,a=.5,t=0;for(let k=0;k<o;k++){const X=px<<k,Y=py<<k;if(X>64||Y>64)break;s+=a*vn(u*X,v*Y,X,Y);t+=a;a*=.5}return s/t}
function pix(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),im=x.createImageData(w,h),d=im.data,o=[0,0,0];let k=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++){f(i/w,j/h,i,j,o);d[k++]=cl(o[0]);d[k++]=cl(o[1]);d[k++]=cl(o[2]);d[k++]=255}x.putImageData(im,0,0);return c}
const put=(r,c,k,j=0)=>{r[0]=c[0]*k+j;r[1]=c[1]*k+j;r[2]=c[2]*k+j};
const lerpc=(a,b,t)=>[mx(a[0],b[0],t),mx(a[1],b[1],t),mx(a[2],b[2],t)];
const grime=(v,k)=>v>.8?k*(1-(v-.8)*1.5):k;
// コンクリート
function gConcrete(c,o={}){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.74+.42*fbm(u,v,4,4,4)+.12*(vn(u*64,v*64,64)-.5);const sk=vn(u*12,v*2,12,2);k*=1-(o.stain??.3)*Math.max(0,sk-.45)*1.7*(.4+v);k=grime(v,k);
 if(o.joint!==false){if(Math.abs(v-.5)<.006||u<.005||u>.995)k*=.5;else if(Math.abs(v-.512)<.004)k*=1.12}
 if(o.strip&&v>.22&&v<.27){r[0]=o.strip[0];r[1]=o.strip[1];r[2]=o.strip[2];return}put(r,c,k)})}
// レンガ
function gBrick(c,mo=[150,146,138]){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const rows=16,row=Math.floor(v*rows),off=(row&1)?.5:0,cu=u*8+off,col=Math.floor(cu),fu=cu-col,fv=v*rows-row,seed=(((col%8)*7+row*13)%17)/17,n=fbm(u,v,8,8,3);
 if(fu<.07||fu>.96||fv<.14){put(r,mo,.78+.32*n)}else{put(r,c,grime(v,.7+.4*seed*.7+.45*n+.14*(vn(u*96,v*96,64)-.5)))}})}
// ブロック積み（石・砂岩）
function gBlock(c,o={}){const S=SZ(),rows=o.rows||6,cols=o.cols||3;return pix(S,S,(u,v,i,j,r)=>{const row=Math.floor(v*rows),off=(row&1)?.5:0,cu=u*cols+off,col=Math.floor(cu),fu=cu-col,fv=v*rows-row,seed=(((col%cols)*5+row*11)%13)/13,n=fbm(u,v,8,8,4);
 if(fu<.035||fv<.05)put(r,c,.42+.2*n);else{let k=.72+.5*n+.22*(seed-.5)+.14*(vn(u*80,v*80,64)-.5);if(fu<.07||fv<.1)k*=1.08;put(r,c,grime(v,k))}})}
// 波板・コンテナ
function gCorr(c,o={}){const S=SZ(),rust=o.rust??1;return pix(S,S,(u,v,i,j,r)=>{const rib=Math.cos(u*Math.PI*2*(o.ribs||14));let k=(.8+.17*rib)*(.8+.34*fbm(u,v,4,4,3));const rs=fbm(u,v,6,6,3),m=Math.max(0,Math.min(.85,(rs-.56)*3.2))*rust;
 let col=lerpc(c,[112,58,30],m);if(Math.min(v,1-v)<.04)k*=.6;if(o.door&&Math.abs(u-.5)<.006)k*=.5;k=grime(v,k);r[0]=col[0]*k;r[1]=col[1]*k;r[2]=col[2]*k})}
// 木箱
function gCrate(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const f=Math.max(Math.abs(u-.5),Math.abs(v-.5)),fr=f>.41,br=Math.abs(u-v)<.05||Math.abs(u+v-1)<.05;let k=.75+.45*vn(u*5,v*50,5,50)+.15*vn(u*30,v*30,30);const seam=(v*6)%1<.03;
 let c=fr||br?[132,92,52]:[176,134,82];if(seam&&!fr)k*=.55;if(fr&&f<.425)k*=.6;if((Math.abs(u-.07)<.02||Math.abs(u-.93)<.02)&&(Math.abs(v-.07)<.02||Math.abs(v-.93)<.02))c=[70,66,62];put(r,c,k)})}
// 丸太（山荘）
function gLog(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const t=(v*8)%1,sh=.5+.62*Math.sin(t*Math.PI),k=sh*(.78+.34*vn(u*3,v*80,3,64))*(.86+.3*fbm(u,v,4,4,3));put(r,c,grime(v,k))})}
// 木の幹
function gBark(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const g=vn(u*18,v*3,18,3),g2=vn(u*40,v*8,40,8);let k=.45+.9*g*.7+.3*g2;if(g<.32)k*=.55;put(r,c,k*(.85+.25*fbm(u,v,4,4,3)))})}
// 岩
function gRock(c,o={}){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const n=fbm(u,v,4,4,4),rd=Math.abs(vn(u*6,v*6,6)-.5)*2;let k=.55+.7*n+.15*(vn(u*64,v*64,64)-.5);if(rd<.028)k*=.55;let col=c;if(o.moss){const m=fbm(u+.3,v,6,6,3);if(m>.5)col=lerpc(c,[70,100,50],Math.min(.8,(m-.5)*4))}put(r,col,k)})}
// 生け垣・茂み
function gHedge(c,o={}){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const a=vn(u*48,v*48,48),b=fbm(u,v,8,8,3);let k=.35+.9*a*b+.3*b;put(r,c,k);if(o.snow&&v<.3){const sn=.9+.12*b;r[0]=232*sn;r[1]=238*sn;r[2]=248*sn}})}
// 土のう
function gSand(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const rows=5,row=Math.floor(v*rows),off=(row&1)?.5:0,cu=u*4+off,fu=cu-Math.floor(cu),fv=v*rows-row,e=Math.pow(Math.abs(2*fu-1),2.5)+Math.pow(Math.abs(2*fv-1),2.5);let k=1-.55*Math.min(1,e)+.1*Math.sin(fu*Math.PI*2)*0;k*=.82+.3*vn(u*50,v*50,50)+.12*fbm(u,v,8,8,2);put(r,c,k)})}
// 道路バリア
function gBarrier(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.74+.4*fbm(u,v,4,4,4);if(v>.28&&v<.5){const s=(((u+v)*6)%1)<.5;if(s){r[0]=226;r[1]=186;r[2]=36;return}else{put(r,[28,28,30],1);return}}put(r,c,grime(v,k))})}
// クルマ
function gCar(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.82+.2*Math.cos(v*3)+.16*fbm(u,v,4,4,3);let col=c;
 if(v>.14&&v<.42&&u>.06&&u<.94&&!(Math.abs(u-.5)<.012)){const g=.3+.5*(1-v)+.2*fbm(u,v,8,4,2);r[0]=40*g+18;r[1]=56*g+26;r[2]=78*g+40;return}
 if(Math.abs(u-.5)<.006||Math.abs(u-.04)<.004||Math.abs(u-.96)<.004)k*=.5;
 const wd=Math.hypot((u-.2)*2.2,(v-.92)),wd2=Math.hypot((u-.8)*2.2,(v-.92));if(wd<.2||wd2<.2){r[0]=14;r[1]=14;r[2]=16;return}
 if(v>.9)k*=.55;put(r,col,k)})}
// 鉄骨・柱
function gSteel(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.8+.3*fbm(u,v,4,4,3)+.1*(vn(u*80,v*80,64)-.5);if(v>.82){const s=(((u*6+v*6))%1)<.5;if(s){r[0]=24;r[1]=24;r[2]=26;return}}if(Math.abs(u-.5)<.012)k*=.65;if((v*8)%1<.05&&v<.8)k*=.75;put(r,c,k)})}
// 金属パネル（月面基地）
function gPanel(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const pu=(u*2)%1,pv=(v*2)%1;let k=.78+.28*fbm(u,v,4,4,3);if(pu<.02||pv<.02||pu>.985||pv>.985)k*=.5;else if(pu<.04||pv<.04)k*=1.15;
 for(const a of[.1,.9])for(const b of[.1,.9]){const bu=((u*2)%1),bv=((v*2)%1);if(Math.hypot(bu-a,bv-b)<.025)k*=1.35}
 if(v>.9){const s=(((u+v)*8)%1)<.5;if(s){r[0]=232;r[1]=186;r[2]=30;return}else{r[0]=26;r[1]=26;r[2]=28;return}}
 if(v>.3&&v<.34){r[0]=110;r[1]=220;r[2]=255;return}put(r,c,grime(v,k))})}
// ネオン街の壁
function gNeon(c){const S=SZ(),R=mulb(11),wins=[];for(let a=0;a<4;a++)for(let b=0;b<5;b++)wins.push(R()<.55?(R()<.5?[255,196,110]:[120,210,255]):null);const sign=[[255,60,150],[60,230,255],[255,200,60]][Math.floor(R()*3)];
 return pix(S,S,(u,v,i,j,r)=>{let k=.55+.4*fbm(u,v,4,4,3);let col=c;const gu=u*4,gv=v*5,iu=Math.floor(gu),iv=Math.floor(gv),fu=gu-iu,fv=gv-iv;
  if(fu>.2&&fu<.8&&fv>.25&&fv<.78&&iv>0){const w=wins[iv%5*4+iu%4];if(w){const g=.8+.3*vn(u*20,v*20,20);r[0]=w[0]*g;r[1]=w[1]*g;r[2]=w[2]*g;return}put(r,[22,26,38],1);return}
  if(Math.abs(v-.12)<.018){r[0]=sign[0];r[1]=sign[1];r[2]=sign[2];return}if(Math.abs(v-.12)<.05){put(r,sign,.35+.4*(1-Math.abs(v-.12)/.05));return}put(r,col,grime(v,k))})}
// ──── 地面 ────
function fAsphalt(wet){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.72+.4*fbm(u,v,4,4,4)+.15*(vn(u*80,v*80,64)-.5);const rd=Math.abs(vn(u*7,v*7,7)-.5)*2;if(rd<.011)k*=.55;let c=[62,62,68];
 if(wet){const p=fbm(u+.2,v+.4,3,3,3);if(p>.58){const t=Math.min(1,(p-.58)*5);c=lerpc(c,[96,92,150],t*.8);k=mx(k,1.1,t*.5)}}put(r,c,k)})}
function fSand(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const w=vn(u*4,v*4,4),rp=Math.sin((v*14+w*2.2)*Math.PI*2);let k=.9+.07*rp+.2*fbm(u,v,4,4,4)+.1*(vn(u*90,v*90,64)-.5);put(r,[214,184,132],k)})}
function fSnow(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.84+.3*fbm(u,v,4,4,4);const sp=vn(u*100,v*100,64);if(sp>.93)k+=.14;const sh=fbm(u+.5,v,3,3,3);put(r,lerpc([226,234,247],[246,248,252],sh),k)})}
function fGrass(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const n=fbm(u,v,4,4,4),d=fbm(u+.4,v+.2,3,3,3);let c=lerpc([62,98,44],[104,124,60],n);c=lerpc(c,[102,82,54],Math.max(0,Math.min(.8,(d-.58)*4)));const bl=vn(u*100,v*100,64);put(r,c,.7+.55*bl+.2*n)})}
function fConcrete(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.78+.36*fbm(u,v,4,4,4)+.1*(vn(u*80,v*80,64)-.5);const st=fbm(u+.2,v+.7,3,3,4);if(st>.6)k*=1-(st-.6)*1.6;if(u<.008||v<.008)k*=.5;else if(u<.016||v<.016)k*=1.1;if(v>.45&&v<.5&&(u<.5))return put(r,[220,180,30],.95);put(r,[116,114,110],k)})}
function fRegolith(){const S=SZ(),R=mulb(5),cr=[];for(let a=0;a<5;a++)cr.push([R(),R(),.07+R()*.1]);return pix(S,S,(u,v,i,j,r)=>{let k=.75+.35*fbm(u,v,4,4,4)+.2*(vn(u*90,v*90,64)-.5);for(const[a,b,rad]of cr){const d=Math.hypot(u-a,v-b)/rad;if(d<1)k*=.7+.3*d;else if(d<1.25)k*=1.18}put(r,[134,132,130],k)})}
function fDock(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.74+.38*fbm(u,v,4,4,4)+.1*(vn(u*80,v*80,64)-.5);let c=[112,114,118];const p=fbm(u+.1,v+.5,3,3,3);if(p>.56){const t=Math.min(1,(p-.56)*5);c=lerpc(c,[78,92,108],t);k*=1-t*.15}if(u<.01||v<.01)k*=.5;put(r,c,k)})}
// ──── 見た目の表（スタイル）────
const STY={
 city:{lt:[1.06,.96,.88,1],fog:'#b57d78',fg:[10,50],wx:'dust',sky:{g:['#262d5c','#5d4a8a','#d9805f','#f6b982'],sun:[.62,.62,'#ffd9a0',.9],star:0,cloud:[.5,[255,170,150],.55],sil:'city',gnd:'#3a3040'},
  t:{'#':()=>gBrick([132,64,48]),P:()=>gConcrete([150,148,142]),B:()=>gCrate(),W:()=>gBarrier([160,158,152]),V:()=>gCar([90,110,150]),f:()=>fAsphalt(0)}},
 night:{lt:[.66,.7,.95,1],fog:'#2a1a44',fg:[8,42],wx:'rain',sky:{g:['#04050e','#171236','#4a2468','#8a3d86'],sun:[.3,.35,'#cfe0ff',.5,1],star:1,cloud:[.3,[90,70,140],.35],sil:'neon',gnd:'#161024'},
  t:{'#':()=>gNeon([70,76,96]),P:()=>gConcrete([70,72,84],{strip:[255,70,160]}),B:()=>gCrate(),W:()=>gBarrier([110,110,118]),V:()=>gCar([40,48,70]),f:()=>fAsphalt(1)}},
 moon:{lt:[1.1,1.1,1.16,1],fog:'#1b2130',fg:[34,130],wx:'',sky:{g:['#000003','#02030a','#07080f','#14161c'],sun:[.74,.22,'#ffffff',.9,1],star:2,cloud:null,sil:'moon',gnd:'#23252b',earth:[.3,.26]},
  t:{'#':()=>gPanel([150,156,168]),P:()=>gConcrete([138,142,150],{strip:[110,220,255]}),B:()=>gCorr([96,108,86],{ribs:6,rust:0}),f:()=>fRegolith()}},
 desert:{lt:[1.12,1.03,.88,1],fog:'#e3cb9c',fg:[12,60],wx:'sand',sky:{g:['#3f7fc4','#78a8d6','#d9d2b8','#f0dfb2'],sun:[.7,.3,'#fff2cc',.9],star:0,cloud:[.35,[255,250,240],.5],sil:'dunes',gnd:'#d6b884'},
  t:{'#':()=>gBlock([200,162,110]),P:()=>gBlock([214,178,128],{rows:7,cols:2}),B:()=>gCrate(),S:()=>gSand([170,148,98]),R:()=>gRock([156,122,88]),V:()=>gCar([96,104,70]),f:()=>fSand()}},
 dock:{lt:[.96,1,1.06,1],fog:'#adb8c2',fg:[10,52],wx:'',sky:{g:['#5f7388','#8497aa','#b9c4cc','#d3d9dd'],sun:[.3,.4,'#f4f6f8',.5],star:0,cloud:[.7,[210,218,226],.8],sil:'dock',gnd:'#4d5a66'},
  t:{'#':()=>gCorr([120,128,136],{ribs:20,rust:.6}),P:()=>gSteel([214,170,40]),B:()=>gCrate(),C:()=>gCorr([168,52,40],{door:1}),D:()=>gCorr([38,86,150],{door:1}),E:()=>gCorr([62,122,98],{door:1}),W:()=>gBarrier([140,142,146]),f:()=>fDock()}},
 snow:{lt:[.95,1,1.08,1],fog:'#dde7f2',fg:[8,46],wx:'snow',sky:{g:['#6f9fd6','#a3c3e6','#d7e5f4','#eef3fa'],sun:[.28,.32,'#ffffff',.6],star:0,cloud:[.45,[255,255,255],.6],sil:'alps',gnd:'#e8eef6'},
  t:{'#':()=>gLog([118,80,50]),P:()=>gBlock([128,128,134],{rows:8,cols:2}),B:()=>gCrate(),N:()=>gBark([78,58,42]),R:()=>gRock([196,204,216]),Y:()=>gHedge([54,92,60],{snow:1}),S:()=>gSand([180,176,160]),f:()=>fSnow()}},
 factory:{lt:[.98,.98,.9,1],fog:'#b4b8aa',fg:[8,44],wx:'ash',sky:{g:['#7c8884','#a2aca6','#c4c8bb','#d2d4c6'],sun:[.5,.4,'#f0eedd',.4],star:0,cloud:[.75,[170,178,172],.85],sil:'factory',gnd:'#5a5e56'},
  t:{'#':()=>gCorr([112,108,100],{ribs:16,rust:1.3}),P:()=>gSteel([200,160,34]),B:()=>gCrate(),C:()=>gCorr([88,98,102],{rust:1}),W:()=>gBarrier([130,128,122]),f:()=>fConcrete()}},
 forest:{lt:[.98,1.05,.93,1],fog:'#c8d8c6',fg:[6,38],wx:'pollen',sky:{g:['#6fa39c','#a4c6bb','#d3e2d2','#e3ecde'],sun:[.66,.3,'#fffbe0',.6],star:0,cloud:[.4,[255,255,250],.5],sil:'trees',gnd:'#4c6a40'},
  t:{'#':()=>gRock([112,108,98],{moss:1}),N:()=>gBark([84,62,44]),Y:()=>gHedge([46,84,40]),R:()=>gRock([104,112,96],{moss:1}),B:()=>gCrate(),S:()=>gSand([148,136,100]),f:()=>fGrass()}}};
const WCACHE={};
function worldTex(m,k){const id=(m.st||'city')+k,s=STY[m.st||'city'];return WCACHE[id]||(WCACHE[id]=(s.t[k]||s.t['#'])())}
// ──── 空 ────
function skyTex2(m){const st=STY[m.st||'city'],o=st.sky,W=isLite()?1024:2048,H=W/4,hz=Math.round(H*.66),R=mulb(31+(m.st||'').length*7),c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
 const g=x.createLinearGradient(0,0,0,hz);o.g.forEach((col,i)=>g.addColorStop(i/(o.g.length-1),col));x.fillStyle=g;x.fillRect(0,0,W,hz+2);
 if(o.star){for(let i=0;i<(o.star===2?900:420);i++){x.fillStyle=`rgba(255,255,255,${.25+R()*.75})`;x.beginPath();x.arc(R()*W,R()*hz*.92,R()<.05?1.8*W/2048+.6:.5*W/2048+.3,0,7);x.fill()}}
 if(o.earth){const ex=o.earth[0]*W,ey=o.earth[1]*H,er=H*.14,e=x.createRadialGradient(ex-er*.3,ey-er*.3,er*.1,ex,ey,er);e.addColorStop(0,'#9fd0ff');e.addColorStop(.5,'#2b6cc4');e.addColorStop(1,'#0a1d46');x.fillStyle=e;x.beginPath();x.arc(ex,ey,er,0,7);x.fill();x.save();x.beginPath();x.arc(ex,ey,er,0,7);x.clip();x.fillStyle='#ffffffaa';for(let i=0;i<14;i++){x.beginPath();x.ellipse(ex+(R()-.5)*er*1.6,ey+(R()-.5)*er*1.6,er*(.15+R()*.3),er*(.03+R()*.06),R()*3,0,7);x.fill()}x.fillStyle='#4a8a3a99';x.beginPath();x.ellipse(ex-er*.2,ey+er*.1,er*.35,er*.22,.4,0,7);x.fill();x.restore();const sh=x.createRadialGradient(ex+er*.6,ey+er*.3,er*.2,ex,ey,er*1.02);sh.addColorStop(0,'#0000');sh.addColorStop(1,'#000a');x.fillStyle=sh;x.beginPath();x.arc(ex,ey,er,0,7);x.fill()}
 // 太陽・月
 const sx=o.sun[0]*W,sy=o.sun[1]*H,sr=H*(o.sun[4]?.05:.035);x.save();x.globalCompositeOperation='lighter';const gl_=x.createRadialGradient(sx,sy,0,sx,sy,H*.5*(o.sun[3]));gl_.addColorStop(0,o.sun[2]+'cc');gl_.addColorStop(.12,o.sun[2]+'55');gl_.addColorStop(1,'#0000');x.fillStyle=gl_;x.fillRect(sx-H,sy-H,H*2,H*2);x.restore();x.fillStyle=o.sun[2];x.beginPath();x.arc(sx,sy,sr,0,7);x.fill();
 // 雲（低解像度で計算して引き伸ばす）
 if(o.cloud){const cw=isLite()?256:512,ch=cw/8*2.2|0;
  const cv=document.createElement('canvas');cv.width=cw;cv.height=ch;const cx=cv.getContext('2d'),im=cx.createImageData(cw,ch);for(let j=0;j<ch;j++)for(let i=0;i<cw;i++){const n=fbm(i/cw,j/ch,4,2,4),t=Math.max(0,Math.min(1,(n-(1-o.cloud[0]*.7))*3.4))*(1-Math.pow(j/ch,1.6)*.7),p=(j*cw+i)*4;im.data[p]=o.cloud[1][0]*(.8+.2*(1-j/ch));im.data[p+1]=o.cloud[1][1]*(.8+.2*(1-j/ch));im.data[p+2]=o.cloud[1][2];im.data[p+3]=t*255*o.cloud[2]}cx.putImageData(im,0,0);x.imageSmoothingEnabled=true;x.drawImage(cv,0,H*.04,W,hz*.9)}
 // 地平線のシルエット
 const sil=(col,top,jag,step,fill)=>{x.fillStyle=col;x.beginPath();x.moveTo(0,hz+4);for(let i=0;i<=W;i+=step)x.lineTo(i,hz-top-jag(i/W*Math.PI*2,i));x.lineTo(W,hz+4);x.closePath();x.fill()};
 const hazeY=H*.06;
 if(o.sil==='city'||o.sil==='neon'){const night=o.sil==='neon';for(let L=0;L<2;L++){const far=L===0;let bx=0;while(bx<W){const bw=(far?30:44)*(W/2048)*(.6+R()),bh=(far?H*.05:H*.04)+R()*(far?H*.1:H*.12);x.fillStyle=far?(night?'#201438':'#8a5a70'):(night?'#0b0818':'#3a2a46');x.fillRect(bx,hz-bh,bw,bh+6);if(!far||night){for(let k=0;k<bh/(7*W/2048);k++)for(let q=0;q<bw/(8*W/2048);q++)if(R()<(night?.45:.25)){x.fillStyle=night?(R()<.5?'#ffd27a':R()<.5?'#6fe3ff':'#ff5fb0'):'#ffcf8a';x.fillRect(bx+4+q*8*W/2048,hz-bh+5+k*7*W/2048,3*W/2048,3*W/2048)}}bx+=bw+R()*8*W/2048}}}
 else if(o.sil==='dunes'){sil('#c9aa78',H*.03,(a,i)=>Math.sin(a*3+1)*H*.02+Math.sin(a*7)*H*.01,8);sil('#e0c28a',H*.01,(a,i)=>Math.sin(a*5+2)*H*.015+Math.sin(a*11)*H*.006,6);x.fillStyle='#b99a6a';x.beginPath();x.moveTo(W*.1,hz);x.lineTo(W*.13,hz-H*.09);x.lineTo(W*.22,hz-H*.09);x.lineTo(W*.25,hz);x.fill()}
 else if(o.sil==='alps'){sil('#9fb4cf',H*.08,(a,i)=>Math.abs(Math.sin(a*4+.5))*H*.12+Math.sin(a*13)*H*.015,4);x.fillStyle='#ffffffcc';for(let i=0;i<W;i+=4){const yy=hz-H*.08-Math.abs(Math.sin(i/W*Math.PI*2*4+.5))*H*.12-Math.sin(i/W*Math.PI*2*13)*H*.015;x.fillRect(i,yy,4,H*.025)}
  for(let L=0;L<2;L++){x.fillStyle=L?'#1f3a30':'#4a6a60';for(let i=0;i<W;i+=7*W/2048*(L?1.4:1)){const hh=H*(L?.07:.045)*(.6+R()*.7);x.beginPath();x.moveTo(i,hz+3);x.lineTo(i+6*W/2048,hz-hh);x.lineTo(i+12*W/2048,hz+3);x.fill()}}}
 else if(o.sil==='trees'){for(let L=0;L<3;L++){x.fillStyle=['#8fae92','#5a8466','#2f5a3e'][L];for(let i=-20;i<W+20;i+=(12-L*3)*W/2048){const hh=H*(.06+L*.025)*(.5+R()*.9),ww=(14+L*5)*W/2048;x.beginPath();x.ellipse(i,hz-hh*.55,ww,hh,0,0,7);x.fill()}}}
 else if(o.sil==='dock'){x.fillStyle='#6f8294';x.fillRect(0,hz-H*.012,W,H*.02);for(let k=0;k<5;k++){const cx0=R()*W,hh=H*(.16+R()*.08);x.strokeStyle='#4b5a68';x.lineWidth=3*W/2048;x.beginPath();x.moveTo(cx0,hz);x.lineTo(cx0,hz-hh);x.lineTo(cx0+hh*.9,hz-hh);x.moveTo(cx0+hh*.9,hz-hh);x.lineTo(cx0+hh*.9,hz-hh*.7);x.moveTo(cx0,hz-hh);x.lineTo(cx0-hh*.25,hz-hh*.9);x.stroke()}let bx=0;while(bx<W){const bw=(16+R()*30)*W/2048,bh=H*(.02+R()*.04);x.fillStyle=['#8a4a42','#486a8a','#5a8a72','#9a8a52'][Math.floor(R()*4)];x.fillRect(bx,hz-bh,bw,bh);bx+=bw+2}}
 else if(o.sil==='factory'){x.fillStyle='#6b706a';let bx=0;while(bx<W){const bw=(40+R()*70)*W/2048,bh=H*(.03+R()*.05);x.fillRect(bx,hz-bh,bw,bh);bx+=bw+4*W/2048}for(let k=0;k<7;k++){const cx0=R()*W,ch=H*(.14+R()*.1),cw=(8+R()*6)*W/2048;x.fillStyle='#585d58';x.fillRect(cx0,hz-ch,cw,ch);x.fillStyle='#9aa09a66';for(let q=0;q<5;q++){x.beginPath();x.ellipse(cx0+cw/2+q*4,hz-ch-q*H*.03,cw*(.9+q*.5),H*.025,0,0,7);x.fill()}}}
 else if(o.sil==='moon'){sil('#2c2f38',H*.05,(a,i)=>Math.abs(Math.sin(a*5+1))*H*.07+Math.abs(Math.sin(a*17))*H*.012,5);sil('#3a3e48',H*.02,(a,i)=>Math.abs(Math.sin(a*9))*H*.03,5)}
 // 地平線の霞と、その下の地面
 const hg=x.createLinearGradient(0,hz-hazeY*2,0,hz+2);hg.addColorStop(0,'#0000');hg.addColorStop(1,st.fog+'dd');x.fillStyle=hg;x.fillRect(0,hz-hazeY*2,W,hazeY*2+2);
 const gg=x.createLinearGradient(0,hz,0,H);gg.addColorStop(0,st.fog);gg.addColorStop(.25,o.gnd);gg.addColorStop(1,o.gnd);x.fillStyle=gg;x.fillRect(0,hz,W,H-hz);return c}
// ──── 天気 ────
const WXC={dust:{n:34,sz:.05,col:[1,.85,.7,.35],v:[.15,.05,.05]},rain:{n:130,sz:.012,col:[.75,.82,1,.4],v:[.1,-16,.1],line:.55},sand:{n:50,sz:.05,col:[.95,.85,.65,.45],v:[2.4,0,.6]},snow:{n:120,sz:.07,col:[1,1,1,.9],v:[.5,-1.7,.3]},ash:{n:40,sz:.05,col:[.8,.8,.75,.5],v:[.2,.35,.15]},pollen:{n:36,sz:.05,col:[1,1,.75,.55],v:[.15,.08,.1]}};
