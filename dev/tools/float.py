p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# ── 地球 ──
a=s.index("void main(){vec2 uv=(gl_FragCoord.xy-.5*res)/res.y;float a=sin(t*.17)");z=s.index("  const mk=(t,src)=>{const o=gl.createShader(t)",a)
shader="""float h3(vec3 p){p=fract(p*.3183099+vec3(.1,.17,.13));p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float f3(vec3 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n3(p);p=p*2.03+vec3(1.7,9.2,4.1);a*=.5;}return v;}
void main(){vec2 uv=(gl_FragCoord.xy-.5*res)/res.y;float a=sin(t*.11)*.04+t*.003;mat2 R=mat2(cos(a),-sin(a),sin(a),cos(a));
 vec2 drift=vec2(sin(t*.21)*.02,cos(t*.17)*.018);vec2 p=R*(uv*zoom)+drift;
 vec3 c=vec3(.002,.003,.009);
 float neb=fb(p*2.1+fb(p*1.7+t*.012)*1.9);
 c+=col*pow(neb,3.)*(.14+boost*1.05);
 c+=stars(p+drift,26.,.82,.04)*.8+stars(p*1.03+drift*2.,52.,.85,.055)*.7+stars(p+3.,105.,.87,.085)*.4;
 vec2 q=uv-vec2(.6,-.6)-vec2(sin(t*.07)*.012,cos(t*.09)*.012)-vec2(0.,(zoom-1.)*-.12);float rr=.98,d=length(q);
 vec3 L=normalize(vec3(-.5,.62,.6));
 if(d<rr+.004){vec3 N=vec3(q/rr,sqrt(max(0.,1.-d*d/(rr*rr))));float an=t*.012;vec3 s=vec3(N.x*cos(an)+N.z*sin(an),N.y,-N.x*sin(an)+N.z*cos(an));
  s.xy=mat2(.8,-.6,.6,.8)*s.xy;
  vec3 w=vec3(f3(s*3.1),f3(s*3.1+4.7),f3(s*3.1+9.3))-.47;
  float land=f3(s*2.3+w*.9+2.);float cl=f3(s*vec3(3.6,6.4,3.6)+w*3.4);float fine=f3(s*17.+w*6.);
  vec3 sea=mix(vec3(.004,.028,.1),vec3(.018,.13,.31),smoothstep(.3,.6,f3(s*4.+7.)));
  vec3 ground=mix(vec3(.035,.085,.045),vec3(.23,.18,.11),smoothstep(.45,.62,f3(s*8.)))*(.7+fine*.6);
  float isLand=smoothstep(.535,.56,land);vec3 base=mix(sea,ground,isLand);
  float cloud=clamp(smoothstep(.45,.74,cl+(fine-.5)*.34),0.,1.);
  base=mix(base,vec3(.93,.95,.99)*(.82+fine*.34),cloud*.96);
  float lit=smoothstep(-.12,.85,dot(N,L));
  float spec=pow(max(dot(reflect(-L,N),vec3(0,0,1)),0.),38.)*(1.-isLand)*(1.-cloud);
  vec3 pc=base*(lit*1.42+.018)+vec3(.9,.95,1.)*spec*.75;
  vec3 air=mix(vec3(.14,.42,1.),col,clamp(boost*.9,0.,.8));
  pc=mix(pc,air*(.25+lit*1.15),pow(1.-N.z,2.1)*.92);
  c=mix(c,pc,smoothstep(rr+.003,rr-.003,d));}
 {vec3 air=mix(vec3(.2,.52,1.),col,clamp(boost*.9,0.,.85));float side=smoothstep(-.35,.9,dot(normalize(vec3(q,0.)),L));float o=max(d-rr,0.);
  if(d>rr-.003)c+=air*(exp(-o*62.)*1.25+exp(-o*13.)*.34)*(.12+side)*(1.+boost*.5);}
 vec2 sp=uv-vec2(-.3,.31);float sd=length(sp);
 c+=vec3(1.,.93,.82)*(exp(-sd*sd*2600.)*1.5+exp(-sd*17.)*.34)+vec3(.55,.7,1.)*exp(-abs(sp.y)*150.)*exp(-abs(sp.x)*3.6)*.2;
 vec2 g1=uv-vec2(.07,-.07),g2=uv-vec2(.17,-.17);c+=vec3(.3,.55,1.)*(smoothstep(.034,.026,length(g1))*.045+smoothstep(.062,.052,length(g2))*.028);
 float r2=dot(uv,uv);
 c+=col*exp(-r2*(13.-boost*6.))*boost*.45+mix(col,vec3(1.),.7)*exp(-r2*(5.+(1.-pulse)*60.))*pulse*pulse*.85;
 c*=1.-r2*.3;c=c/(1.+c*.3);c+=(h(gl_FragCoord.xy+t)-.5)/180.;gl_FragColor=vec4(c*1.18,1.);}`;
"""
s=s[:a]+shader+s[z:]
# ── 無重力でゆっくり漂いながら昇格 ──
a=s.index("async function charge(){");z=s.index("function endCharge(){",a)
new="""async function charge(){stats.promo++;saveStats();hush();const to=disguise(C[got[0]][2]),el=$('pack');
 const dim=document.createElement('div');dim.id='dim';
 scrollTo(0,0);document.body.append(dim);SPACE.on();document.body.classList.add('charging');$('msg').textContent='';
 el.classList.add('charge');glowTo('N');dim.offsetWidth;dim.classList.add('on');
 await el.animate([{opacity:1},{opacity:0}],{duration:260,fill:'forwards'}).finished;
 standing?.remove();el.getAnimations().forEach(a=>a.cancel());el.style.opacity='';
 const x=use3d(),P=x?await x.stand():null;if(!P)el.style.animation='none';
 // 横から現れて、ゆっくり回りながら宇宙を漂う（参考: 地球の前を横切る無重力の動き）
 const rect=el.getBoundingClientRect(),home=[rect.left+rect.width/2,rect.top+rect.height/2],cw=x?x.world(...home):home,tw=x?x.world(innerWidth/2,innerHeight*.52):[innerWidth/2,innerHeight*.52];
 const gx=tw[0]-cw[0],gy=x?tw[1]-cw[1]:home[1]-tw[1],off=innerWidth/2+240,F={x:-off,y:gy,z:0,rx:0,ry:0,rz:0,s:.86};
 const t0=performance.now(),mix=(a,b,k)=>a+(b-a)*k,ease=k=>k<.5?2*k*k:1-(-2*k+2)**2/2;let raf=0,out=0,spin0=0,spin1=0,spinAt=-1e9,popAt=-1e9,jit=0,proxy=null;
 const place=now=>{const t=(now-t0)/1000,e=Math.sin(Math.min(1,t/3.4)*Math.PI/2),drift=Math.min(1,Math.max(0,t-3)/11);
  const spin=mix(spin0,spin1,ease(Math.min(1,Math.max(0,(now-spinAt)/1500)))),pop=Math.max(0,1-(now-popAt)/700);
  F.x=mix(-off,gx-18,e)+drift*36+Math.sin(t*.47)*13;F.y=gy+mix(-90,0,e)+Math.sin(t*.79)*14;F.z=mix(-190,0,e)+Math.sin(t*.33)*28;
  F.rz=mix(1.35,-.1,e)+Math.sin(t*.31)*.26;F.rx=mix(-.9,0,e)+Math.sin(t*.43+1)*.3;F.ry=mix(-2.8,0,e)+Math.sin(t*.37)*.52+spin;
  F.s=.84*(1+pop*pop*.17);
  if(out){const u=Math.min(1,(now-out)/2700),k=u*.45+u*u*.55;F.x+=k*(off+70);F.y+=k*120;F.z-=k*150;F.rz-=k*1.25;F.ry+=k*2.1;F.rx+=k*.75}
  if(jit){F.x+=(Math.random()-.5)*jit;F.y+=(Math.random()-.5)*jit}
  if(proxy)F.s*=parseFloat(getComputedStyle(proxy).scale)||1;
  if(P)Object.assign(P.G,F);else el.style.transform=`perspective(900px) translate3d(${F.x}px,${-F.y}px,${F.z}px) rotateY(${F.ry}rad) rotateX(${F.rx}rad) rotate(${F.rz}rad) scale(${F.s})`};
 const loop=now=>{place(now);raf=requestAnimationFrame(loop)};place(t0);raf=requestAnimationFrame(loop);
 const screen=()=>x?[home[0]+F.x,home[1]-F.y]:[home[0]+F.x,home[1]-F.y];
 se('swish',.45);await wait(3200);
 const steps=RANKS.slice(1,RANKS.indexOf(to)+1).filter(r=>r!=='XR');
 for(const [k,r] of steps.entries()){
  // 星の光が集まって、パックが小さく震える
  SPACE.tint(R[r][0],.12+k*.12);
  if(x)x.add(700,q=>{const c=[cw[0]+F.x,cw[1]+F.y,F.z];for(let n=0;n<44;n++){const h=(n*.618+q*1.1)%1,ang=n*2.399+h*2.2,rr=(1-h)*(150+(n%6)*34)+122;x.glow([c[0]+Math.cos(ang)*rr,c[1]+Math.sin(ang)*rr*1.25,Math.sin(ang*1.7)*90],1.5+h*3,n%3?R[r][0]:'#ffffff',Math.min(1,h*(1-h)*4*q*1.6))}});
  for(let n=1;n<=7;n++){jit=n*(.35+k*.2);await wait(100)}jit=0;
  const word=k?'さらに昇格！！':'昇格！';
  const go=()=>{glowTo(r);if(P)P.glow=R[r][0];$('msg').textContent=word;SPACE.tint(R[r][0],.4+k*.2,true);const [cx,cy]=screen();flash(R[r][0],.12+k*.045,800);drift(cx,cy,R[r][0],46+k*28,200+k*60);shake(3+k*3);popAt=performance.now();try{navigator.vibrate?.(40+k*40)}catch{}};
  if(r===to&&r==='SSR'){$('msg').textContent='';const [cx,cy]=screen();proxy=document.createElement('div');proxy.style.cssText=`position:fixed;left:${cx-100}px;top:${cy-200}px;width:200px;height:400px;pointer-events:none`;document.body.append(proxy);
   await ssrHit(proxy,go);await wait(700);proxy.remove();proxy=null;continue}
  go();spin0=spin1;spin1+=(k%2?-1:1)*Math.PI*2;spinAt=performance.now();
  r===to&&r==='SR'?playHit('srhit',1.6):reveal(r);await wait(1500+(r===to?500:0))}
 if(!steps.length)await wait(900);
 // そのままゆっくり画面の外へ流れていく
 $('msg').textContent='';out=performance.now();se('swish',.45);await wait(2750);
 cancelAnimationFrame(raf);P?.remove();el.style.opacity=0;el.style.transform=el.style.animation='';
 carry=true}
"""
s=s[:a]+new+s[z:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
i=t.index('- ユーザー訂正(最新): 1枚引きは');j=t.index('\n',i)
t=t[:i]+"- ユーザー訂正(最新・参考動画あり): 「にゅるっと」は伸び縮みではなく、大きな地球の前を物がゆっくり回転しながら横切る無重力の動き。charge()で立体パック(x.stand)を左から漂入→漂いながら昇格→右へ流れて退出→結果カードをそのまま表示(asIs)。背景はSPACEの地球シェーダー。参考動画は他社ゲーム映像なのでキャラ・素材は使わない。LR/XR専用演出とシークレット蹴り飛ばしは残す。自動クローズなし、指で端まで切る操作は残す"+t[j:]
open(h,'w',encoding='utf-8').write(t)
