import sys
root=sys.argv[1]; p=root+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# 金属・宝石の質感（種類9）: 照明スタジオの映り込み
rep("else{gl_FragColor=vec4(mix(col.rgb,vec3(1.),pow(f,6.)),pow(f,2.2)*smoothstep(1.,.35,lp.y)*col.a);}}`),['p','n']",
"""else if(kind<8.5){gl_FragColor=vec4(mix(col.rgb,vec3(1.),pow(f,6.)),pow(f,2.2)*smoothstep(1.,.35,lp.y)*col.a);}
 else{if(dot(N,V)<0.)N=-N;vec3 R=reflect(-V,N);vec3 e=mix(vec3(.16,.1,.06),vec3(.82,.74,.62),smoothstep(-.55,.65,R.y));
  e*=1.-.5*exp(-pow((R.y+.08)*5.,2.));e+=vec3(.75,.7,.62)*exp(-pow((R.x*1.25+R.y*.35+.42)*3.6,2.));e+=vec3(.5,.42,.3)*exp(-pow((R.x-.72)*4.5,2.));
  float k1=max(dot(R,normalize(vec3(-.45,.65,.6))),0.),k2=max(dot(R,normalize(vec3(.7,.25,.65))),0.);float d=max(dot(N,normalize(vec3(-.4,.6,.7))),0.);
  vec3 c=col.rgb*(e*1.05+d*.22)+vec3(1.,.97,.9)*(pow(k1,40.)*1.3+pow(k2,90.)*.9)+col.rgb*pow(1.-abs(dot(N,V)),3.)*.55;gl_FragColor=vec4(c,col.a);}}`),['p','n']""")
rep(" SH.quad=mesh(1,1,",""" // 滑らかな高精細の形（LRの王冠・金の輪・宝石）
 const nrm=(f,u,v)=>{const e=1e-3,a=f(u+e,v),b=f(u-e,v),c=f(u,v+e),d=f(u,v-e),p=[0,1,2].map(k=>a[k]-b[k]),q=[0,1,2].map(k=>c[k]-d[k]),n=[p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]],l=Math.hypot(...n)||1;return n.map(x=>x/l)},smooth=(nu,nv,f)=>mesh(nu,nv,(u,v)=>[...f(u,v),...nrm(f,u,Math.min(.999,Math.max(.001,v)))]);
 const peak=u=>{const k=u*8,w=Math.abs(k-Math.round(k))*2;return .34+(Math.round(k)%2?.4:.72)*Math.pow(Math.max(0,1-w*1.12),1.7)+.05*(1-w)};
 const wall=(off,flip)=>smooth(192,16,(u,v)=>{const a=(flip?1-u:u)*TAU,y=v*peak(flip?1-u:u),r=1+off+.16*y*y+.025*Math.sin(v*Math.PI);return[Math.cos(a)*r,y,Math.sin(a)*r]});
 SH.crownOut=wall(.035,false);SH.crownIn=wall(-.035,true);
 SH.crownRim=smooth(256,14,(u,v)=>{const a=u*TAU,b=v*TAU,y=peak(u),r=1+.16*y*y+Math.cos(b)*.045;return[Math.cos(a)*r,y+Math.sin(b)*.045,Math.sin(a)*r]});
 for(const [key,t] of [['hoop',.075],['wire',.014]])SH[key]=smooth(128,18,(u,v)=>{const a=u*TAU,b=v*TAU;return[(1+t*Math.cos(b))*Math.cos(a),t*Math.sin(b),(1+t*Math.cos(b))*Math.sin(a)]});
 SH.gem=smooth(40,28,(u,v)=>{const q=sph(u,Math.min(.9995,Math.max(.0005,v)));return q});
 SH.quad=mesh(1,1,""")
a=s.index('// ── LR専用の3D演出 ──'); b=s.index('function next(){clearUr();')
new=r"""// ── LR専用の3D演出（金属の映り込みと滑らかな形。角ばった石や紙吹雪は使わない） ──
const GOLD3=['#ffd700','#fff6c2','#ff9d00'],GOLDM='#f2c25a';
// 金の細い輪が、傾きを変えながら滑らかに回る
function gyro(x,c,rad,t,a=1){const{T,S,RX,RY,RZ,of}=M4;for(let k=0;k<3;k++)x.draw('wire',of(T(...c),RZ(k*1.05+t*(k%2?-.55:.45)),RX(1.15+k*.5+t*(.45+k*.18)),RY(t*.8),S(rad*(1-k*.14))),GOLDM,a,9,true)}
// ふわりと漂う光の塵
function motes(x,c,rad,t,n,a=1){for(let k=0;k<n;k++){const h=(k*.618)%1,q=k*2.399+t*(.22+h*.3),rr=rad*(.35+((k*.377)%1)*.85),y=(((h+t*(.05+(k%5)*.012))%1)-.5)*rad*2.3,at=[c[0]+Math.cos(q)*rr,c[1]+y,c[2]+Math.sin(q)*rr*.7],tw=.55+.45*Math.sin(t*3+k*1.7),fade=1-Math.min(1,Math.abs(y)/(rad*1.15))**3;
 x.glow(at,1.6+(k%4)*.9,k%5?'#ffd98a':'#fff8e6',a*tw*fade);if(k%9===0)x.glow(at,11+(k%3)*4,'#ffb84d',.14*a*fade,11+(k%3)*4,0,true)}}
// 王冠: 打ち出しの金の冠。先端に真珠、胴に宝石
function crown(x,c,w,t){const{T,S,RX,RY,of}=M4,base=of(T(...c),RX(.24),RY(t)),m=of(base,S(w,w*1.08,w));
 for(const k of ['crownOut','crownIn','crownRim'])x.draw(k,m,k==='crownIn'?'#a8701f':GOLDM,1,9,true);
 for(const [y,r] of [[0,1.06],[.2,1.062]])x.draw('hoop',of(base,T(0,w*y,0),S(w*r,w*r*(y?.55:1),w*r)),'#ffd77a',1,9,true);
 for(let k=0;k<8;k++){const q=k/8*6.283,top=k%2?.74:1.06,r=1+.16*top*top;x.draw('gem',of(base,T(Math.cos(q)*w*r,w*(top*1.08+.09),Math.sin(q)*w*r),S(w*(k%2?.085:.11))),'#fff3e2',1,9,true)}
 for(let k=0;k<8;k++){const q=(k+.5)/8*6.283,at=of(base,T(Math.cos(q)*w*1.075,w*.11,Math.sin(q)*w*1.075),RY(-q+1.5708));x.draw('gem',of(at,S(w*.1,w*.085,w*.055)),k%2?'#3a78ff':'#e0173f',1,9,true)}
 const tw=Math.pow(Math.max(0,Math.sin(t*2.3)),14);if(tw>.02)x.glow([c[0]+Math.cos(t*.7)*w*.9,c[1]+w*.75,c[2]+w],w*.5*tw,'#ffffff',tw,w*.06,.6);
 x.glow([c[0],c[1]+w*.5,c[2]-w*1.5],w*2.6,'#ffb938',.22,w*2.6,0,true)}
async function showRankLR(){const x=use3d(),N=34,d=el('div','rank lr3d',Array.from({length:N},(_,k)=>k===N-1?'<span class="top">LR</span>':`<span style="transform:translateZ(${(k-N+1)*1.15}px);color:hsl(38,${78+k/N*12}%,${14+k/N*30}%)">LR</span>`).join(''));
 $('show').classList.add('front');$('show').replaceChildren(d);$('msg').textContent='';
 d.animate([{transform:'perspective(900px) translateZ(-700px) rotateY(-200deg) rotateX(18deg)',opacity:0},{transform:'perspective(900px) translateZ(40px) rotateY(8deg) rotateX(-3deg)',opacity:1,offset:.6},{transform:'perspective(900px) translateZ(0) rotateY(-24deg) rotateX(6deg)',offset:.82},{transform:'perspective(900px) translateZ(30px) rotateY(14deg) rotateX(-2deg)',opacity:1}],{duration:2100,easing:'cubic-bezier(.22,.61,.25,1)',fill:'forwards'});
 x.add(2300,q=>{if(!d.isConnected)return false;const{p}=mid(x,d),t=q*2.3,on=1-(1-Math.min(1,q*2))**3;x.occlude([p[0],p[1],0],180*on,104*on);x.glow([p[0],p[1],-160],230*on,'#ffa820',.4,230*on,0,true);motes(x,[p[0],p[1],0],190,t,60,on)});
 flash('#ffdf9a',.45,700);boom();shake(14);await wait(1900);
 const dim=$('dim');if(dim){dim.classList.remove('on');await wait(300)}endCharge()}
// 光の渦と金の輪 → 3回の脈打ち → 光が弾けて立体カードが現れる → 王冠が静かに降りる
async function lrEntrance(d,i){const x=use3d(),{T,S,RX,RY,of}=M4,dim=el('div','urdim lrdim');document.body.append(dim);
 $('show').classList.add('front');$('msg').textContent='';d.removeAttribute('id');d.removeAttribute('data-r');d.className='lrhold veil';d.style.opacity='0';d.innerHTML=card3d(i);d.style.setProperty('--k',R.LR[0]);
 const live=()=>d.isConnected&&dim.isConnected,C0=()=>x.world(innerWidth/2,innerHeight*.45);
 let power=0,eased=0;const t0=performance.now();se('gate',1.3);
 x.add(3300,q=>{if(!live())return false;const c=C0(),t=(performance.now()-t0)/1000,on=1-(1-Math.min(1,q*1.8))**3,end=Math.max(0,(q-.84)/.16)**2;eased+=(power-eased)*.07;
  const v=[c[0],c[1]-170,-40];x.draw('disc',of(T(...v),RX(.42),RY(t*(.9+eased*.4)),S(260*on*(1-end*.7))),'#e8960c',.7,7);
  gyro(x,c,(205-eased*30)*on*(1-end*.85),t*(1+eased*.35));motes(x,c,(215-eased*40)*(1-end*.8),t*(1+eased*.8),90,on);
  if(eased>.05)beam(x,[v[0],v[1],-70],'#ffc14d',x.h()*(.4+eased*.2),18+eased*14,Math.min(.5,eased*.18));
  x.glow([c[0],c[1],0],(26+eased*20+Math.sin(t*9)*3)*on*(1+end*5),'#fff4d6',.95);x.glow([c[0],c[1],-20],(130+eased*55)*on*(1+end),'#ff9d14',.55,(130+eased*55)*on*(1+end),0,true)});
 await wait(1000);
 for(const [k,snd] of ['R','SR','SSR'].entries()){if(!live())return;power=k+1;reveal(snd);flash('#ffc95c',.1+k*.05,520);shake(4+k*4);const c=C0();
  x.wave(c,'#ffe3a1',{r:250+k*60,tilt:1.25-k*.3,roll:k*.8,thick:.007,life:800});x.emit(c,{n:46+k*26,speed:260+k*100,colors:['#ffd98a','#fff8e6','#ffb84d'],life:1000,size:3,g:60,drag:2,streak:.07});try{navigator.vibrate?.(40+k*35)}catch{}await wait(700)}
 await wait(150);if(!live())return;
 se('blast',1.3);flash('#fff4dc',.92,800);shake(26);try{navigator.vibrate?.([120,50,220])}catch{}
 dim.classList.add('lit');d.classList.remove('veil');d.style.opacity='';
 d3s={i,yaw:-360,pitch:16,v:0,goal:null,touched:true};const stage=d.firstElementChild;spin3d(stage,i);const q3=d3s,s0=performance.now();let spinning=true;
 stage.addEventListener('pointerdown',()=>spinning=false);
 const spin=now=>{if(!spinning||!d.isConnected)return;const k=Math.min(1,(now-s0)/2600),e=1-(1-k)**4;q3.yaw=-360*(1-e);q3.pitch=16*(1-e);if(k<1)requestAnimationFrame(spin);else q3.touched=false};requestAnimationFrame(spin);
 d.animate([{transform:'translateY(70px) scale(.4)',opacity:0},{opacity:1,offset:.25},{transform:'translateY(-14px) scale(1.04)',offset:.65},{transform:'none'}],{duration:2200,easing:'cubic-bezier(.22,.61,.25,1)'});
 {const c=C0();x.wave(c,'#fff0c8',{r:520,tilt:1.36,thick:.006,life:1300});x.wave(c,'#ffc860',{r:400,tilt:.5,roll:.6,thick:.005,delay:140,life:1200});
  x.emit(c,{n:260,speed:640,up:160,colors:['#ffd98a','#fff8e6','#ffb84d'],life:2100,size:3.2,g:260,drag:1.9,streak:.05});}
 // ずっと続く飾り: 金の台座・天からの光・漂う塵・王冠
 const b0=performance.now();x.add(600000,()=>{if(!d.isConnected)return false;const t=(performance.now()-b0)/1000,{p}=mid(x,stage),card_=stage.querySelector('.d3card'),cw=card_.offsetWidth,ch=card_.offsetHeight,on=Math.min(1,t/1.6);
  if(!cw)return;const c=[p[0],p[1],0],face=Math.max(.1,Math.abs(Math.cos(q3.yaw*Math.PI/180))),floor=p[1]-ch/2-34;x.occlude(c,cw*face*.96,ch*.96);
  x.glow([p[0],p[1],-200],270+Math.sin(t*1.6)*12,'#c77d0a',.42*on,330,0,true);
  beam(x,[p[0],floor,-170],'#ffcf73',x.h()*.9,70,.1*on);beam(x,[p[0]-cw*.34,floor,-190],'#ffe6b0',x.h()*.9,20,.1*on);beam(x,[p[0]+cw*.38,floor,-190],'#ffe6b0',x.h()*.9,14,.1*on);
  x.draw('disc',of(T(p[0],floor,-30),RX(.3),RY(t*.35),S(165*on)),'#c98206',.5,7);
  x.draw('hoop',of(T(p[0],floor-8,-30),RX(.3),RY(t*.3),S(132*on,70*on,132*on)),GOLDM,1,9,true);x.draw('wire',of(T(p[0],floor,-30),RX(.3),S(96*on)),'#ffe0a0',1,9,true);
  motes(x,[p[0],p[1],-cw*.55],cw*1.15,t,70,on);
  const k=Math.max(0,Math.min(1,(t-1.3)/1.5)),e=1-(1-k)**3,bob=Math.sin(t*1.5)*3.5*e;
  if(k>0)crown(x,[p[0],p[1]+ch/2+15+(1-e)*330+bob,26],cw*.215,t*.55+(1-e)*5)});
 await wait(2700);if(!live())return;
 reveal('UR');boom();shake(12);const z=stage.getBoundingClientRect(),zx=z.left+z.width/2,at_=x.world(zx,z.top-18,40);flash('#ffe2a6',.3,800);x.emit(at_,{n:110,speed:330,up:60,colors:['#ffd98a','#fff8e6'],life:1500,size:2.8,g:170,drag:1.8,streak:.06});
 $('msg').textContent=at+' / '+got.length+'　指で回せます・タップで次へ';
 let sx=0,sy=0;d.addEventListener('pointerdown',ev=>{sx=ev.clientX;sy=ev.clientY});d.onclick=ev=>{if(Math.hypot(ev.clientX-sx,ev.clientY-sy)<9)next()}}
"""
s=s[:a]+new+s[b:]
rep(".lr3d span:nth-child(odd){color:#c98a00}.lr3d span.top{",".lr3d span.top{")
rep(".lrhold .d3{--h:min(330px,45vh)}",""".lrhold .d3{--h:min(330px,45vh)}
.lrhold .d3card::after{content:"";position:absolute;inset:0;border-radius:14px;transform:translateZ(7px);backface-visibility:hidden;-webkit-backface-visibility:hidden;box-shadow:inset 0 0 0 1px #fff8,inset 0 0 22px #ffcb5c66}""")
open(p,'w',encoding='utf-8').write(s)
h=root+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー評「3Dキモい、カクカクさせず現実寄りに」→ LR演出を作り直し: fx3dに金属質感(kind9)と高精細メッシュ(crownOut/In/Rim, hoop, wire, gem)。角ばった石(rock)・太い単色の輪・四角い紙吹雪は使わない。動きはゆっくり滑らかに\n\n## 別チャットへの引き継ぎ")
open(h,'w',encoding='utf-8').write(t)
