p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# ── シェーダー: 背景4種 ──
rep("uniform vec2 res;uniform float t,boost,pulse,zoom;uniform vec3 col;","uniform vec2 res;uniform float t,boost,pulse,zoom,mode;uniform vec3 col;")
rep(" vec2 drift=vec2(0.);vec2 p=R*(uv*zoom)+drift;\n"," vec2 drift=vec2(0.);vec2 p=R*(uv*zoom)+drift;\n vec2 bq=uv-vec2(0.,.2);if(mode>1.5&&mode<2.5)p=uv-bq*(.0096/(dot(bq,bq)+.0006));\n")
a=s.index(" vec2 q=uv-vec2(.6,-.6);float rr=.98,d=length(q);");z=s.index(" vec2 g1=uv-vec2(.07,-.07)",a)
earth=s[a:z]
new=""" if(mode<.5){
"""+earth+""" }else if(mode<1.5){
  // 銀河: 斜めに傾いた渦巻き
  vec2 g=mat2(.9,.43,-.43,.9)*(uv-vec2(.02,.15));g.y/=.52;float r=length(g),th=atan(g.y,g.x);
  float warp=fb(g*7.+3.);float arm=pow(.5+.5*cos(2.*th-log(r+.025)*7.5+warp*2.4),2.2);
  float gas=fb(g*17.+warp*2.);float lane=smoothstep(.46,.68,fb(g*26.+vec2(warp*4.,7.)));
  float dens=exp(-r*5.6)*(.22+arm*1.7)*(.45+gas*1.1);
  vec3 armc=mix(mix(vec3(.38,.55,1.),vec3(.85,.45,.95),smoothstep(.4,.65,fb(g*5.))),col,clamp(boost*.85,0.,.8));
  c+=armc*dens*(1.+boost*.5);c*=1.-lane*arm*exp(-r*4.)*.62;
  c+=vec3(1.,.84,.62)*(exp(-r*r*650.)*1.7+exp(-r*19.)*.55);
  c+=(stars(g,95.,.8,.1)*1.6+stars(g+5.,170.,.8,.13))*(.25+arm)*exp(-r*6.);
 }else if(mode<2.5){
  // ブラックホール: 影、光の縁、傾いた降着円盤、重力で曲がって見える円盤の裏側
  float d=length(bq),R0=.075;vec2 dq=mat2(.985,-.17,.17,.985)*bq;vec2 e=vec2(dq.x,dq.y/.2);float re=length(e),an=atan(e.y,e.x);
  vec3 hot=mix(vec3(1.,.52,.16),col,clamp(boost*.9,0.,.82));float spin=an+t*(.45+boost*.5);
  float flow=fb(vec2(cos(spin),sin(spin))*1.6+vec2(re*58.,re*37.));
  float band=smoothstep(.088,.118,re)*exp(-max(re-.118,0.)*13.);float dop=1.+.75*clamp(-dq.x/(re+.001),-1.,1.);
  vec3 disk=mix(hot,vec3(1.,.95,.86),exp(-max(re-.1,0.)*26.))*band*(.18+pow(flow,2.2)*3.1)*dop*(1.+boost*.6);
  float upper=smoothstep(-.5,.7,dq.y/(d+.001));float lens=exp(-pow((d-R0*1.5)/(R0*.3),2.));
  float lf=fb(vec2(atan(bq.y,bq.x)*2.2-t*.35,d*70.));
  c+=mix(hot,vec3(1.,.9,.75),.35)*lens*(.12+upper*.95)*(.35+lf*1.2)*(1.+boost*.5);
  c+=hot*exp(-max(d-R0,0.)*11.)*(.12+boost*.2);
  c*=smoothstep(R0*.97,R0*1.04,d);
  c+=mix(hot,vec3(1.),.75)*exp(-abs(d-R0*1.07)*420.)*(1.15+boost*.5);
  c+=disk*(dq.y>0.?smoothstep(R0,R0*1.08,d):1.);
 }else{
  // 恒星: 煮えたぎる表面、周辺の炎
  vec2 q=uv-vec2(.5,-.55);float rr=.8,d=length(q);vec3 base=mix(vec3(1.,.4,.05),col,clamp(boost*.8,0.,.75));
  if(d<rr+.003){vec3 N=vec3(q/rr,sqrt(max(0.,1.-d*d/(rr*rr))));vec3 w=vec3(f3(N*5.),f3(N*5.+3.),f3(N*5.+8.))-.47;
   float cell=f3(N*34.+w*5.+vec3(0.,0.,t*.18));float big=f3(N*7.+w*2.5+vec3(t*.04));
   float spot=smoothstep(.66,.74,f3(N*9.+21.));float v=smoothstep(.25,.75,cell*.65+big*.45);
   vec3 sc=mix(base*base*.32,mix(base,vec3(1.,.93,.7),.65)*1.2,v);sc*=.3+.8*pow(N.z,.5);sc=mix(sc,base*.08,spot*.8);
   sc+=base*pow(1.-N.z,3.)*.9;c=mix(c,sc,smoothstep(rr+.003,rr-.003,d));}
  {float o=max(d-rr,0.);vec2 dn=q/(d+.001);float fl=fb(dn*9.+vec2(o*9.-t*.16,o*5.));float pr=fb(dn*21.+vec2(5.,o*22.-t*.3));
   if(d>rr-.003)c+=base*(exp(-o*30.)*.9+exp(-o*(14.-fl*11.))*pow(fl,2.)*1.35+smoothstep(.55,.75,pr)*exp(-o*26.)*.9)*(1.+boost*.45);}
 }
"""
s=s[:a]+new+s[z:]
rep("U=Object.fromEntries(['res','t','boost','pulse','zoom','col']","U=Object.fromEntries(['res','t','boost','pulse','zoom','mode','col']")
rep("gl.uniform1f(U.zoom,1);","gl.uniform1f(U.zoom,1);gl.uniform1f(U.mode,Math.max(0,SPACE_KINDS.indexOf(kind)));")
rep("const SPACE=(()=>{let cv,","const SPACE_KINDS=['earth','galaxy','blackhole','star'];\nconst SPACE=(()=>{let kind='earth',cv,")
rep("on(){clearTimeout(off_);if(on)return;","on(want){clearTimeout(off_);if(on&&!want)return;const pick=want||lookNow('space');kind=pick==='random'?SPACE_KINDS[rnd(SPACE_KINDS.length)]:pick;if(on)return;")
rep("get active(){return on}}})();","get active(){return on},get kind(){return kind}}})();\n"+"""// きせかえで選んだ時の試し見
function previewSpace(k){if(document.getElementById('spaceclose'))return;SPACE.on(k==='random'?null:k);SPACE.tint('#4a78ff',.2);const b=el('div','',k==='random'?'おまかせ（毎回ランダム）・タップで閉じる':'タップで閉じる');b.id='spaceclose';document.documentElement.append(b);
 const close=()=>{clearTimeout(tm);b.remove();SPACE.off()},tm=setTimeout(close,7000);b.onclick=close}""")
# ── きせかえの項目（無料） ──
rep("// ── 着せ替えの追加分 ──","""LOOKS.space={label:'開封の背景（宇宙・無料）',cost:0,items:[['earth','地球'],['galaxy','銀河'],['blackhole','ブラックホール'],['star','恒星'],['random','おまかせ']]};
// ── 着せ替えの追加分 ──""")
rep("const lookOpen=(g,k)=>{","const lookOpen=(g,k)=>{if(g==='space')return true;")
rep("...Object.values(LOOKS).map(l=>","...Object.values(LOOKS).filter(l=>l.cost).map(l=>")
rep("applyLook();if(state==='ready'&&p===0)build();showModes();showLooks();$('lookmsg').textContent=name+'に変更しました';achievements()}",
    "applyLook();if(state==='ready'&&p===0)build();showModes();showLooks();$('lookmsg').textContent=name+'に変更しました';achievements();if(g==='space')previewSpace(k)}")
# ── 背景ごとの演出 ──
rep(" const gx=tw[0]-cw[0],gy=x?tw[1]-cw[1]:home[1]-tw[1],off=innerWidth/2+240,F={x:-off,y:gy,z:0,rx:0,ry:0,rz:0,s:.86};",
""" const kind=SPACE.kind,bh=kind==='blackhole',spot=(sx,sy)=>{const w=x?x.world(sx,sy):[sx,sy];return[w[0]-cw[0],x?w[1]-cw[1]:home[1]-w[1]]};
 const gx=tw[0]-cw[0],gy=(x?tw[1]-cw[1]:home[1]-tw[1])-(bh?innerHeight*.09:0),off=innerWidth/2+240,F={x:-off,y:gy,z:0,rx:0,ry:0,rz:0,s:.86};
 const hole=spot(innerWidth/2,innerHeight*.3),core=spot(innerWidth/2+innerHeight*.02,innerHeight*.35);let eat=0,grip=0;""")
rep("  F.s=.84*(1+pop*pop*.17);\n  if(out){const u=Math.min(1,(now-out)/2700),k=u*.45+u*u*.55;F.x+=k*(off+70);F.y+=k*120;F.z-=k*150;F.rz-=k*1.25;F.ry+=k*2.1;F.rx+=k*.75}\n",
"""  F.s=(bh?.68:.84)*(1+pop*pop*.17);eat=0;
  if(bh){F.x=mix(F.x,hole[0],grip*.35)+Math.cos(t*1.1)*grip*30;F.y=mix(F.y,hole[1],grip*.35)+Math.sin(t*1.1)*grip*18;F.rz+=grip*Math.sin(t*.9)*.35}
  if(out){const u=Math.min(1,(now-out)/2700),k=u*.45+u*u*.55;
   if(bh){// 渦を巻いて吸い込まれ、引き伸ばされて消える
    const q=u*u,a=u*u*9,rad=Math.sin(u*Math.PI)*90*(1-u*.5);eat=u;F.x=mix(F.x,hole[0],ease(u))+Math.cos(a)*rad;F.y=mix(F.y,hole[1],ease(u))+Math.sin(a)*rad*.45;F.z-=q*200;F.rz-=q*11;F.s*=Math.max(.001,1-Math.pow(u,1.7))}
   else if(kind==='star'){// 恒星フレアに吹き飛ばされる
    const q=u*u*u*2.4+u*.12;F.x-=q*(off+90);F.y+=q*300;F.z+=q*60;F.rz+=q*5;F.rx+=q*3.4}
   else if(kind==='galaxy'){// 銀河の中心へ向かって遠ざかる
    const m=ease(u);F.x=mix(F.x,core[0],m);F.y=mix(F.y,core[1],m);F.z-=q_(u)*700;F.rz-=u*2.2;F.ry+=u*5;F.s*=Math.max(.001,1-Math.pow(u,2.2))}
   else{F.x+=k*(off+70);F.y+=k*120;F.z-=k*150;F.rz-=k*1.25;F.ry+=k*2.1;F.rx+=k*.75}}
  if(P)P.warp=eat?(px,py,pz)=>[px*(1-eat*.55),py*(1+eat*eat*1.5),pz]:null;
""")
rep(" const loop=now=>{place(now);raf=requestAnimationFrame(loop)};"," const q_=u=>u*u;\n const loop=now=>{place(now);raf=requestAnimationFrame(loop)};")
rep("popAt=performance.now();try{","popAt=performance.now();if(bh)grip=Math.min(1,grip+.22);try{")
rep(" $('msg').textContent='';out=performance.now();se('swish',.45);await wait(2750);",
""" $('msg').textContent='';out=performance.now();se('swish',.45);
 if(kind==='star'){SPACE.tint(R[to][0],1.2,true);flash('#ffb040',.55,900);const w=x?[innerWidth*.9,innerHeight*.9]:null;if(w)x.emit(x.world(w[0],w[1],30),{n:170,speed:640,up:360,colors:['#ffd36a','#ff7a1e','#ffffff'],life:2200,size:5,g:-60,drag:1.1})}
 if(bh){SPACE.tint(R[to][0],.9);await wait(2750);SPACE.tint(R[to][0],1.25,true);flash('#ffffff',.65,600);se('blast',1.1);if(x)x.emit(x.world(innerWidth/2,innerHeight*.3,30),{n:120,speed:520,colors:[R[to][0],'#ffd9a0','#ffffff'],life:1700,size:4,g:0,drag:2});await wait(250)}
 else{await wait(2750);if(kind==='galaxy'){SPACE.tint(R[to][0],.9,true);if(x)x.emit(x.world(innerWidth/2+innerHeight*.02,innerHeight*.35,0),{n:110,speed:300,colors:[R[to][0],'#ffffff'],life:1900,size:3.6,g:0,drag:1.8})}}""")
# 退出後のカードの現れ方
rep(" if(plain){if(r==='N')se('pa');d.animate([{opacity:0},{opacity:1}],320);",
""" if(plain){if(r==='N')se('pa');const b=d.getBoundingClientRect(),bk=SPACE.kind;
  if(bk==='blackhole'||bk==='galaxy'){const dx=innerWidth/2-(b.left+b.width/2),dy=innerHeight*(bk==='blackhole'?.3:.35)-(b.top+b.height/2);
   d.animate([{transform:`translate(${dx}px,${dy}px) scale(.03) rotate(${bk==='blackhole'?-720:-200}deg)`,opacity:0},{opacity:1,offset:.25},{transform:'translate(0,0) scale(1.06) rotate(6deg)',offset:.82},{transform:'none',opacity:1}],{duration:1100,easing:'cubic-bezier(.2,.6,.3,1)'})}
  else d.animate([{opacity:0},{opacity:1}],320);""")
rep("},350);return}\n if(r==='UR'||r==='LR')return urEntrance(d);","},bk==='blackhole'||bk==='galaxy'?1150:350);return}\n if(r==='UR'||r==='LR')return urEntrance(d);")
# CSS
rep(".closecut{","""#spaceclose{position:fixed;inset:0;z-index:100002;display:flex;align-items:flex-end;justify-content:center;padding-bottom:calc(env(safe-area-inset-bottom) + 40px);color:#fff;font-size:.85rem;font-weight:700;text-shadow:0 1px 6px #000}
.sw.space[data-k=earth]{background:radial-gradient(circle at 85% 90%,#2c6fd8 0 48%,#7fc0ff 52%,#04060f 60%)}
.sw.space[data-k=galaxy]{background:radial-gradient(circle,#ffe2b0 0 8%,transparent 20%),radial-gradient(ellipse 60% 26% at 50% 50%,#8f7bffcc,transparent 100%),#05040f}
.sw.space[data-k=blackhole]{background:radial-gradient(ellipse 70% 9% at 50% 54%,#ffd9a0 40%,#ff8a2a 70%,transparent),radial-gradient(circle,#000 0 24%,#ffd9a0 28%,#c85a10 36%,#07040a 56%)}
.sw.space[data-k=star]{background:radial-gradient(circle at 80% 85%,#fff0b0 0 24%,#ff9a1e 46%,#a82c00 56%,#12040a 74%)}
.sw.space[data-k=random]{background:conic-gradient(#2c6fd8,#8f7bff,#ff8a2a,#ffe27a,#2c6fd8)}
.closecut{""")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー要望: 開封の背景を選べる(きせかえ「開封の背景」無料 LOOKS.space: earth/galaxy/blackhole/star/random)。背景ごとに退出演出が違う: 地球=右上へ流れる、銀河=中心へ遠ざかりカードが中心から、BH=引き寄せ→渦で吸い込まれ→カードが吐き出される、恒星=フレアで吹き飛ぶ。中身は任された。選ぶとpreviewSpace\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read().rstrip('\n')+"\n開封の背景は「きせかえ」で地球・銀河・ブラックホール・恒星・おまかせから選べます（無料）。\n";open(h,'w',encoding='utf-8').write(t)
