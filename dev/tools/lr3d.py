import sys
root=sys.argv[1]; p=root+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("const R={N:['#9aa0b5',59.35]","const R={N:['#9aa0b5',59.3]")
rep("LR:['#ffd700',.05]};","LR:['#ffd700',.1]};")
# 大文字「LR」を厚みのある立体に
rep("async function showRank(){const r=disguise(C[got[0]][2]),","async function showRank(){if(C[got[0]][2]==='LR'&&use3d())return showRankLR();const r=disguise(C[got[0]][2]),")
rep("function next(){clearUr();","""// ── LR専用の3D演出 ──
const GOLD3=['#ffd700','#fff6c2','#ff9d00'];
// 傾きの違う3本の輪（ジャイロ）と、まわりを回る金の結晶
function gyro(x,c,rad,t,a=1){const{T,S,RX,RY,RZ,of}=M4;for(let k=0;k<3;k++)x.draw(.022,of(T(...c),RZ(k*1.05+t*(k%2?-.9:.7)),RX(1.15+k*.5+t*(.8+k*.3)),RY(t*1.7),S(rad*(1-k*.13))),GOLD3[k],.9*a)}
function crystals(x,c,rad,t,n,size,a=1){const{T,S,RX,RY,of}=M4;for(let k=0;k<n;k++){const q=k/n*6.283+t*(.9+(k%3)*.18),rr=rad*(1+(k%4)*.09),y=Math.sin(q*2+k)*rad*.34;
  const at=[c[0]+Math.cos(q)*rr,c[1]+y,c[2]+Math.sin(q)*rr];x.draw('rock',of(T(...at),RY(t*2.4+k),RX(t*1.7+k),S(size*(.7+(k%3)*.3),size*(1.5+(k%2)*.5),size*(.7+(k%3)*.3))),GOLD3[k%3],a,0,true);x.glow(at,size*2.2,'#ffd700',.4*a)}}
// 立体の王冠
function crown(x,c,w,t,a=1){const{T,S,RX,RY,of}=M4,base=of(T(...c),RX(.28),RY(t*1.4));
 x.draw(.13,of(base,S(w,w,w)),'#ffc400',a,0,true);x.draw(.07,of(base,T(0,w*.3,0),S(w*.97,w,w*.97)),'#ffe27a',a,0,true);
 for(let k=0;k<8;k++){const q=k/8*6.283,px=Math.cos(q)*w,pz=Math.sin(q)*w,h=k%2?w*.62:w*.95;
  x.draw('tube',of(base,T(px,0,pz),S(w*.075,h,w*.075)),'#ffd700',a,0,true);x.draw('ball',of(base,T(px,h,pz),S(w*.13)),k%2?'#ff3b8c':'#fff1a8',a,0,true);x.draw('ball',of(base,T(px,w*.13,pz),S(w*.085)),k%2?'#3dd8ff':'#ff5f5f',a,0,true)}
 const m=of(base,T(0,w*1.05,0));x.glow([c[0],c[1]+w*.5,c[2]],w*2.4,'#ffd700',.28*a,w*2.4,0,true)}
async function showRankLR(){const x=use3d(),d=el('div','rank lr3d',Array.from({length:14},(_,k)=>`<span style="transform:translateZ(${(k-13)*3.2}px)"${k===13?' class="top"':''}>LR</span>`).join(''));
 $('show').classList.add('front');$('show').replaceChildren(d);$('msg').textContent='';
 d.animate([{transform:'perspective(700px) translateZ(-900px) rotateY(-720deg) rotateX(35deg)',opacity:0},{transform:'perspective(700px) translateZ(120px) rotateY(24deg) rotateX(-8deg)',opacity:1,offset:.55},{transform:'perspective(700px) translateZ(0) rotateY(-22deg) rotateX(6deg)',offset:.8},{transform:'perspective(700px) translateZ(60px) rotateY(18deg) rotateX(-3deg)',opacity:1}],{duration:1750,easing:'cubic-bezier(.2,.7,.3,1)',fill:'forwards'});
 x.add(1750,q=>{if(!d.isConnected)return false;const{p}=mid(x,d),c=[p[0],p[1],0],t=q*1.75,on=1-(1-Math.min(1,q*2.2))**3;x.occlude(c,170*on,100*on);gyro(x,c,190*on,t*2.2);crystals(x,c,175*on,t*1.8,14,9*on)});
 flash(R.LR[0],.55,600);boom();shake(20);await wait(900);const{width:W0,height:H0}={width:innerWidth,height:innerHeight};ring(W0/2,H0*.42,'#ffd700');bits(W0/2,H0*.42,120,520);await wait(850);
 const dim=$('dim');if(dim){dim.classList.remove('on');await wait(250)}endCharge()}
// 渦 → 3回の脈打ち → 爆発して立体カードが回りながら飛び出す → 王冠が降ってくる
async function lrEntrance(d,i){const x=use3d(),{T,S,RX,RY,RZ,of}=M4,dim=el('div','urdim lrdim');document.body.append(dim);
 $('show').classList.add('front');$('msg').textContent='';d.removeAttribute('id');d.removeAttribute('data-r');d.className='lrhold veil';d.style.opacity='0';d.innerHTML=card3d(i);d.style.setProperty('--k',R.LR[0]);
 const live=()=>d.isConnected&&dim.isConnected,cx=()=>innerWidth/2,cy=()=>innerHeight*.45,C0=()=>x.world(cx(),cy());
 let power=0;const t0=performance.now();se('gate',1.3);
 x.add(3300,q=>{if(!live())return false;const c=C0(),t=(performance.now()-t0)/1000,on=1-(1-Math.min(1,q*2))**3,end=Math.max(0,(q-.86)/.14);
  const v=[c[0],c[1]-170,-40];x.draw('disc',of(T(...v),RX(.5),RY(t*(1.5+power)),S(250*on*(1-end*.7))),'#ffb300',.95,7);
  x.draw('disc',of(T(...v),RX(.5),RY(-t*2.2),S(130*on*(1-end*.7))),'#fff1a8',.7,4);
  gyro(x,c,(215-power*28)*on*(1-end*.8),t*(1+power*.8));crystals(x,c,(205-power*22)*on*(1-end),t*(1.1+power*.7),18,8+power*1.5);
  if(power)beam(x,[v[0],v[1],-60],'#ffd700',x.h()*(.35+power*.25),14+power*17,.28+power*.16);
  x.draw('ball',of(T(...c),S((12+power*13+Math.sin(t*14)*2)*on*(1+end*4))),'#fff6c2',1,6);x.glow([c[0],c[1],0],(70+power*50)*on,'#ffd700',.75)});
 await wait(1000);
 for(const [k,snd] of ['R','SR','SSR'].entries()){if(!live())return;power=k+1;reveal(snd);flash('#ffd700',.16+k*.07,420);shake(7+k*7);const c=C0();
  x.wave(c,GOLD3[k],{r:240+k*70,tilt:1.25-k*.35,roll:k*.8,thick:.03,life:650});x.emit(c,{n:34+k*22,speed:330+k*120,colors:GOLD3,life:800,size:5,g:120,streak:.05});try{navigator.vibrate?.(45+k*40)}catch{}await wait(700)}
 await wait(150);if(!live())return;
 se('blast',1.3);flash('#fff',.85,520);shake(38);try{navigator.vibrate?.([120,50,220])}catch{}
 dim.classList.add('lit');d.classList.remove('veil');d.style.opacity='';
 d3s={i,yaw:-1440,pitch:30,v:0,goal:null,touched:true};const stage=d.firstElementChild;spin3d(stage,i);const q3=d3s,s0=performance.now();let spinning=true;
 stage.addEventListener('pointerdown',()=>spinning=false);
 const spin=now=>{if(!spinning||!d.isConnected)return;const k=Math.min(1,(now-s0)/1700),e=1-(1-k)**3;q3.yaw=-1440*(1-e);q3.pitch=30*(1-e);if(k<1)requestAnimationFrame(spin);else q3.touched=false};requestAnimationFrame(spin);
 d.animate([{transform:'translate(0,150px) scale(.08)',filter:'brightness(5)'},{transform:'translate(0,-46px) scale(1.18)',filter:'brightness(1.7)',offset:.55},{transform:'translate(0,12px) scale(.96)',offset:.8},{transform:'none',filter:'none'}],{duration:1700,easing:'cubic-bezier(.2,.7,.3,1)'});
 {const c=C0();for(let k=0;k<4;k++)x.wave(c,GOLD3[k%3],{r:330+k*80,tilt:[1.35,.5,1.57,.95][k],roll:k*.75,delay:k*90,thick:.028,life:950});
  x.emit(c,{n:230,speed:760,up:230,colors:['#ffd700','#fff6c2','#ff9d00','#fff','#ff5fd2'],life:1700,size:6,g:520,flat:true});}
 // ずっと続く飾り: 台座・光の柱・ジャイロ・結晶・王冠
 const b0=performance.now();x.add(600000,()=>{if(!d.isConnected)return false;const t=(performance.now()-b0)/1000,{p,w,h}=mid(x,stage),card_=stage.querySelector('.d3card'),cw=card_.offsetWidth,ch=card_.offsetHeight,on=Math.min(1,t/1.2);
  if(!cw)return;const c=[p[0],p[1],0],face=Math.max(.12,Math.abs(Math.cos(q3.yaw*Math.PI/180)));x.occlude(c,cw*face*.96,ch*.96);
  x.draw('disc',of(T(p[0],p[1]-ch/2-34,-30),RX(.34),RY(t*.9),S(175*on)),'#ffb300',.75,7);
  for(let j=0;j<3;j++)x.draw(.02+j*.006,of(T(p[0],p[1]-ch/2-34+j*9,-30),RX(.34),RY(t*(j%2?-1:.7)),S((165-j*38)*on)),GOLD3[j],.9,0,j===1);
  beam(x,[p[0],p[1]-ch/2-34,-150],'#ffd700',x.h()*.85,62+Math.sin(t*3)*6,.2*on);
  x.glow([p[0],p[1],-180],250+Math.sin(t*2.6)*16,'#ffb300',.35*on,320,0,true);
  gyro(x,[p[0],p[1],-110],205*on,t*.55,.65);crystals(x,c,cw*.86*on,t*.7,12,8,1);
  // 王冠が上から降りて、カードの上に浮かぶ
  const k=Math.max(0,Math.min(1,(t-1.15)/.75)),drop=(1-k)**2*420,bob=k<1?0:Math.sin(t*2.4)*4;
  if(k>0)crown(x,[p[0],p[1]+ch/2+16+drop+bob,26],cw*.2,t*(k<1?4:1))});
 await wait(1900);if(!live())return;
 reveal('UR');boom();shake(22);const z=stage.getBoundingClientRect(),zx=z.left+z.width/2;flash('#ffd700',.45,600);ring(zx,z.top+20,'#fff6c2');bits(zx,z.top+20,130,480);
 $('msg').textContent=at+' / '+got.length+'　指で回せます・タップで次へ';
 let sx=0,sy=0;d.addEventListener('pointerdown',ev=>{sx=ev.clientX;sy=ev.clientY});d.onclick=ev=>{if(Math.hypot(ev.clientX-sx,ev.clientY-sy)<9)next()}}
function next(){clearUr();""")
rep("$('show').replaceChildren(d);$('msg').textContent=at+' / '+got.length+'　タップで次へ';tiltBig(d);",
    "$('show').replaceChildren(d);$('msg').textContent=at+' / '+got.length+'　タップで次へ';\n if(r==='LR'&&use3d()&&cutKind!=='scissors'){if(!carry)hush();carry=false;revealBadge(at-1,i,0,d);return lrEntrance(d,i)}\n tiltBig(d);")
x=".c[data-r=SECRET],.d3[data-r=SECRET]{"
rep(x,""".lr3d{position:relative;width:230px;height:130px;margin:110px auto;transform-style:preserve-3d;-webkit-transform-style:preserve-3d}
.lr3d span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:7.4rem;font-weight:900;letter-spacing:-.03em;color:#9a6200;text-shadow:none}
.lr3d span:nth-child(odd){color:#c98a00}.lr3d span.top{background:linear-gradient(170deg,#fff 8%,#ffe97a 36%,#ffb300 55%,#fff6c2 66%,#ff9d00 92%);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:1px #fff8}
.urdim.lrdim{background:#050300}
.urdim.lrdim.lit{background:radial-gradient(circle at 50% 45%,#4a3300 0,#140d00 55%,#030200 100%)}
.lrhold{margin:34px auto 0;cursor:grab}.lrhold.veil{pointer-events:none}.lrhold .d3{--h:min(330px,45vh)}
"""+x)
open(p,'w',encoding='utf-8').write(s)
r=root+'/README.md'; t=open(r,encoding='utf-8').read().replace('N 59.35%','N 59.3%').replace('LR 0.05%','LR 0.1%'); open(r,'w',encoding='utf-8').write(t)
h=root+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace('0.05%(Nを59.4→59.35%に)','0.1%=XRと同じ(ユーザー指定。Nは59.3%)')
t=t.replace('## 別チャットへの引き継ぎ',"## LR専用3D演出\n- showRankLR()(厚みのある立体文字+ジャイロ+結晶)、lrEntrance()(金の渦→3回の脈打ち→爆発→card3dが回りながら登場→立体の王冠。指で回せる)。WebGL不可・ハサミ時はUR演出を流用。音は gate/R/SR/SSR/blast/UR\n- ユーザー要望「演出をもっとかっこよく、全部3D立体を目指して」: まずLRに実施。他の演出の立体化は今後の候補\n\n## 別チャットへの引き継ぎ")
open(h,'w',encoding='utf-8').write(t)
