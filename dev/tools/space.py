import sys,re
root=sys.argv[1]; p=root+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
js=r"""// ── 開封の宇宙: 開けたら宇宙に放り出されて浮かぶ。昇格は星雲の色と光で見せる（輪や集中線は使わない） ──
const SPACE=(()=>{let cv,gl,U,raf=0,on=false,t0=0,last=0,col=[.25,.45,1],to=[.25,.45,1],boost=0,aim=0,pulse=0,off_=0;
 const hex=h=>[1,3,5].map(k=>parseInt(h.slice(k,k+2),16)/255);
 function init(){cv=document.createElement('canvas');cv.id='space';gl=cv.getContext('webgl',{alpha:false,antialias:false});if(!gl)return;
  const fs=`#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 res;uniform float t,boost,pulse,zoom;uniform vec3 col;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return v;}
vec3 stars(vec2 p,float sc,float keep,float size){vec2 g=p*sc,i=floor(g),f=fract(g)-.5;float r=h(i);if(r<keep)return vec3(0.);vec2 o=vec2(h(i+3.1),h(i+9.7))-.5;float d=length(f-o*.7);
 float tw=.65+.35*sin(t*(1.+r*3.)+r*40.);float b=exp(-d*d/(size*size))+.12*exp(-d*7.);vec3 c=mix(vec3(.65,.78,1.),vec3(1.,.88,.7),h(i+5.5));return c*b*tw*(r-keep)/(1.-keep);}
void main(){vec2 uv=(gl_FragCoord.xy-.5*res)/res.y;float a=sin(t*.17)*.09+t*.006;mat2 R=mat2(cos(a),-sin(a),sin(a),cos(a));
 vec2 drift=vec2(sin(t*.23)*.03,cos(t*.19)*.025);vec2 p=R*(uv*zoom)+drift;
 vec2 w=vec2(fb(p*1.7+t*.012),fb(p*1.7+5.2-t*.01));float neb=fb(p*2.1+w*1.9);float dust=fb(p*4.3-w*1.3+11.);
 float band=exp(-pow((p.y+p.x*.55-.05)*2.1,2.));
 vec3 c=vec3(.006,.008,.022);
 c+=col*pow(neb,2.6)*(.62+boost*.7)*(.45+band);
 c+=mix(col.zxy,vec3(.5,.2,.8),.5)*pow(fb(p*2.6-w+3.),3.2)*(.4+boost*.35);
 c*=1.-smoothstep(.48,.72,dust)*band*.75;
 c+=stars(p+drift,22.,.80,.045)+stars(p*1.03+drift*2.,46.,.84,.06)+stars(p+3.,95.,.86,.09)*.55*(.4+band);
 c+=stars(R*uv*(zoom*.8)+drift*4.,8.,.9,.028)*1.5;
 vec2 q=uv-vec2(-.34+sin(t*.11)*.012,-.62+cos(t*.14)*.012);float rr=.34,d=length(q);
 vec3 L=normalize(vec3(.65,.6,.35));
 if(d<rr){vec3 N=vec3(q/rr,sqrt(max(0.,1.-d*d/(rr*rr))));vec2 s=vec2(atan(N.x,N.z)+t*.02,asin(clamp(N.y,-1.,1.)));float land=fb(s*3.2+fb(s*6.)*1.4);
  vec3 base=mix(vec3(.03,.07,.17),vec3(.2,.19,.2),smoothstep(.46,.6,land));base=mix(base,vec3(.75,.8,.88),smoothstep(.55,.8,fb(s*vec2(2.5,7.)+9.))*.7);
  float lit=max(dot(N,L),0.);vec3 pc=base*(lit*1.5+.025)+col*pow(1.-N.z,2.6)*(.35+lit*1.1+boost*.5);c=mix(c,pc,smoothstep(rr,rr-.004,d));}
 else{float side=.35+.65*max(dot(normalize(vec3(q,0.)),L),0.);c+=col*exp(-(d-rr)*34.)*side*(.75+boost*.5);}
 float r2=dot(uv-vec2(0.,.02),uv-vec2(0.,.02));
 c+=col*exp(-r2*(13.-boost*6.))*boost*.55+mix(col,vec3(1.),.7)*exp(-r2*(5.+(1.-pulse)*60.))*pulse*pulse*.9;
 c*=1.-dot(uv,uv)*.42;c=c/(1.+c*.35);c+=(h(gl_FragCoord.xy+t)-.5)/160.;gl_FragColor=vec4(c*1.16,1.);}`;
  const mk=(t,src)=>{const o=gl.createShader(t);gl.shaderSource(o,src);gl.compileShader(o);return o},pr=gl.createProgram();gl.attachShader(pr,mk(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));gl.attachShader(pr,mk(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){console.warn(gl.getProgramInfoLog(pr));gl=null;return}gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
  U=Object.fromEntries(['res','t','boost','pulse','zoom','col'].map(k=>[k,gl.getUniformLocation(pr,k)]));
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();cancelAnimationFrame(raf);cv.remove();cv=gl=null})}
 function loop(now){if(!on||!gl)return;raf=requestAnimationFrame(loop);const lite=isLite();if(lite&&now-last<32)return;const dt=Math.min(.1,(now-last)/1000);last=now;
  const k=Math.min(2,lite?.9:1.25,devicePixelRatio),W=Math.round(innerWidth*k),H=Math.round(innerHeight*k);if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;gl.viewport(0,0,W,H)}
  const t=(now-t0)/1000,f=1-Math.exp(-dt*3.2);col=col.map((v,i)=>v+(to[i]-v)*f);boost+=(aim-boost)*f;pulse=Math.max(0,pulse-dt*.9);
  gl.uniform2f(U.res,W,H);gl.uniform1f(U.t,t+12);gl.uniform1f(U.boost,boost);gl.uniform1f(U.pulse,pulse);gl.uniform1f(U.zoom,1+1.5*Math.exp(-t*2.1)-pulse*.06);gl.uniform3f(U.col,...col);gl.drawArrays(gl.TRIANGLES,0,3)}
 return{
  on(){clearTimeout(off_);if(on)return;if(!cv)init();document.body.classList.add('inspace');if(!cv)return;on=true;col=[.25,.45,1];to=col.slice();boost=aim=pulse=0;t0=last=performance.now();document.body.append(cv);cv.getAnimations().forEach(a=>a.cancel());cv.animate([{opacity:0},{opacity:1}],{duration:450,fill:'forwards'});raf=requestAnimationFrame(loop)},
  // 色と明るさを変える。hit で光がふわっと弾ける
  tint(c,level=0,hit=false){if(/^#[0-9a-f]{6}$/i.test(c))to=hex(c);aim=Math.min(1.25,level);if(hit)pulse=1},
  off(){document.body.classList.remove('inspace');if(!on)return;cv.animate([{opacity:1},{opacity:0}],{duration:320,fill:'forwards'});off_=setTimeout(()=>{on=false;cancelAnimationFrame(raf);cv?.remove()},330)},
  get active(){return on}}})();
const inSpace=()=>document.body.classList.contains('inspace');
// 宇宙に漂う光の粒（丸い光だけ）
function drift(cx,cy,color,n,speed){const x=use3d();if(x)x.emit(x.world(cx,cy,20),{n,speed,colors:[color,'#ffffff'],life:2600,size:3.2,g:-14,drag:1.5})}
// ── 結果を指で画面の端まで切ると閉じる ──
(()=>{let st=null;const W=()=>innerWidth,ready=()=>{if(document.querySelector('#detail,#bfull,.kickblock,#boot')||$('result').closest('.off'))return false;return state==='done'||(state==='open'&&at>=got.length&&!!document.querySelector('#show #big,#show .lrhold')&&!!document.querySelector('#show #big,#show .lrhold').onclick)};
 addEventListener('pointerdown',e=>{st=ready()&&e.clientX>44&&e.clientX<W()-44&&!e.target.closest('.lrhold .d3,button,a,input,#tabs,#trial')?{x:e.clientX,y:e.clientY,t:performance.now()}:null},true);
 addEventListener('pointercancel',()=>st=null,true);addEventListener('pointerup',()=>st=null,true);
 addEventListener('pointermove',e=>{if(!st)return;const dx=e.clientX-st.x,dy=e.clientY-st.y,edge=e.clientX<=28||e.clientX>=W()-28;if(performance.now()-st.t>1500){st=null;return}
  if(edge&&Math.abs(dx)>W()*.22&&Math.abs(dx)>Math.abs(dy)*1.3){const a=st;st=null;close(a,{x:dx>0?W():0,y:e.clientY})}},true);
 function close(a,b){const dx=b.x-a.x,dy=b.y-a.y,ang=Math.atan2(dy,dx),mx=(a.x+b.x)/2,my=(a.y+b.y)/2,cut=el('div','closecut');cut.style.cssText=`left:${mx}px;top:${my}px;rotate:${ang}rad`;document.documentElement.append(cut);
  cut.animate([{scale:'.2 1',opacity:1},{scale:'1 1',opacity:1,offset:.35},{scale:'1.2 .1',opacity:0}],{duration:430,easing:'ease-out'}).onfinish=()=>cut.remove();
  const block=el('div','kickblock');document.documentElement.append(block);se('swish',2);try{navigator.vibrate?.(30)}catch{}
  if(state!=='done')next();
  const wait_=()=>{if(document.querySelector('.kickblock')!==block){block.remove();return}const box=$('result').parentNode;
   const items=[$('show'),$('new'),$('result')].filter(e=>e&&!e.hidden&&e.offsetParent);const an=items.map(e=>e.animate([{transform:'none',opacity:1},{transform:`translateX(${Math.sign(dx)*70}vw) rotate(${Math.sign(dx)*5}deg)`,opacity:0}],{duration:280,easing:'ease-in',fill:'forwards'}));
   setTimeout(()=>{an.forEach(x=>x.cancel());block.remove();if(state==='done'){build();book()}},290)};setTimeout(wait_,60)}})();
"""
assert js.count(" addEventListener('pointerdown',e=>{st=ready()")==1
js=js.replace(" addEventListener('pointerdown',e=>{st=ready()"," // 何もしなければ数秒後に自動で切れて閉じる。画面を触ったら今の結果では止める\n let auto=0,held=false,hint=null;const AUTO={done:5,open:7};\n const unhint=()=>{hint?.remove();hint=null};\n addEventListener('pointerdown',()=>{if(ready()){held=true;auto=0;unhint()}},true);\n addEventListener('wheel',()=>{if(ready()){held=true;unhint()}},{passive:true});\n setInterval(()=>{if(!ready()||document.hidden){auto=0;unhint();if(state!=='done'&&!(state==='open'&&at>=got.length))held=false;return}\n  if(held)return;const sec=AUTO[state];if(!auto)auto=performance.now()+sec*1000;const left=Math.ceil((auto-performance.now())/1000);\n  if(left<=0){auto=0;held=true;unhint();const y=innerHeight*.55;close({x:W()*.08,y:y+70},{x:W(),y:y-70});return}\n  if(left<=sec-1){if(!hint){hint=el('div','autohint');document.documentElement.append(hint)}hint.textContent=`${left}秒で自動で閉じます（さわると止まる）`}},200);\n addEventListener('pointerdown',e=>{st=ready()")
rep("function next(){clearUr();",js+"function next(){clearUr();")
# 昇格: 宇宙に放り出されて浮かびながら
a=s.index("async function charge(){"); b=s.index("function endCharge(){",a)
new="""async function charge(){stats.promo++;saveStats();hush();const to=disguise(C[got[0]][2]),el=$('pack');
 const dim=document.createElement('div');dim.id='dim';
 scrollTo(0,0);document.body.append(dim);SPACE.on();document.body.classList.add('charging');$('msg').textContent='';
 el.classList.add('charge');glowTo('N');dim.offsetWidth;dim.classList.add('on');
 // 放り出される → 無重力でふわふわ
 el.animate([{transform:'translate(0,130px) scale(1.35) rotate(-28deg)'},{transform:'translate(0,-34px) scale(.86) rotate(13deg)',offset:.6},{transform:'none'}],{duration:1700,easing:'cubic-bezier(.2,.65,.3,1)'});
 el.classList.add('floaty');await wait(1700);
 const steps=RANKS.slice(1,RANKS.indexOf(to)+1).filter(r=>r!=='XR');
 for(const [k,r] of steps.entries()){
  // 星の光が集まって、パックが小さく震える
  SPACE.tint(R[r][0],.12+k*.12);
  {const x=use3d();if(x){const [px,py]=center(),c=x.world(px,py);x.add(620,(q,t)=>{for(let n=0;n<44;n++){const h=(n*.618+q*1.1)%1,ang=n*2.399+h*2.2,rr=(1-h)*(190+(n%6)*34)+26;x.glow([c[0]+Math.cos(ang)*rr,c[1]+Math.sin(ang)*rr*1.25,Math.sin(ang*1.7)*90],1.5+h*3,n%3?R[r][0]:'#ffffff',h*q*1.6)}})}}
  await el.animate(Array.from({length:12},(_,i)=>({transform:`translateX(${(i%2?1:-1)*i*(.22+k*.12)}px) scale(${1-i*.006})`})).concat({transform:'scale(.9)'}),600).finished;
  const word=k?'さらに昇格！！':'昇格！';
  const go=()=>{glowTo(r);$('msg').textContent=word;SPACE.tint(R[r][0],.4+k*.2,true);const [cx,cy]=center();flash(R[r][0],.14+k*.05,700);drift(cx,cy,R[r][0],50+k*30,230+k*70);shake(3+k*3);try{navigator.vibrate?.(40+k*40)}catch{}};
  if(r===to&&r==='SSR'){$('msg').textContent='';await ssrHit(el,go);await wait(250);continue}
  go();
  // 弾けた勢いで、くるりと一回転
  el.animate([{transform:'scale(.9) rotate(0deg)'},{transform:`scale(${1.14+k*.04}) rotate(${(k%2?-1:1)*200}deg) translateY(-18px)`,offset:.45},{transform:`scale(1) rotate(${(k%2?-1:1)*360}deg)`}],{duration:900,easing:'cubic-bezier(.2,.7,.25,1)'});
  r===to&&r==='SR'?playHit('srhit',1.6):reveal(r);await wait(900+(r===to?400:0))}
 if(!steps.length){await el.animate([{transform:'none'},{transform:'rotate(-7deg) scale(.95)'},{transform:'rotate(6deg)'},{transform:'none'}],900).finished;await wait(200)}
 carry=true}
"""
s=s[:a]+new+s[b:]
rep("function endCharge(){tint=null;power=0;document.body.classList.remove('charging');$('pack').classList.remove('charge');","function endCharge(){tint=null;power=0;document.body.classList.remove('charging');$('pack').classList.remove('charge','floaty');")
# 開封したら宇宙へ（複数引きも）。結果一覧と次のパックでは戻る
rep("const glow=tint||PACK_COLOR;\n if(!await finale3d(glow,wasTear)){","const glow=tint||PACK_COLOR;\n SPACE.on();if(upAt!==0)SPACE.tint(R[best()||'N'][0]==='#9aa0b5'?'#4070ff':R[disguise(best()||'N')][0],.2);$('pack').classList.remove('floaty');\n if(!await finale3d(glow,wasTear)){")
rep("if(at>=got.length){state='done';guardNew();","if(at>=got.length){SPACE.off();state='done';guardNew();")
rep("async function secretResult(){state='done';","async function secretResult(){SPACE.off();state='done';")
rep("function build(){blown=false;","function build(){SPACE.off();blown=false;")
# カードごとに星雲の色を合わせる（Nのふりをするカードは中身の色を出さない）
rep(" const keep=carry;carry=false;if(!keep)hush();\n"," const keep=carry;carry=false;if(!keep)hush();\n if(inSpace()){const q=disguise(r);SPACE.tint(q==='N'?'#4a6cff':R[q][0],isTop(q)?.75:isHi(q)?.45:.15)}\n")
rep("if(r==='LR'&&use3d()&&cutKind!=='scissors'){","if(r==='LR'&&use3d()&&cutKind!=='scissors'){SPACE.tint('#ffb014',.55,true);")
# 輪っかを出さない
rep("function ring(x,y,color){const q=use3d();","function ring(x,y,color){if(inSpace())return;const q=use3d();")
rep("wave(p,color,o={}){const{r=330,","wave(p,color,o={}){if(inSpace())return;const{r=330,")
rep("x.add(1150,(q,t)=>{const k=Math.min(1,q*1.5);for(let j=0;j<3;j++)x.draw(","x.add(1150,(q,t)=>{const k=Math.min(1,q*1.5);if(!inSpace())for(let j=0;j<3;j++)x.draw(")
rep("function cardCharge(d,r,ms){const x=use3d();if(!x)return;const col=auraColors(r),{T,S,RX,RY,RZ,of}=M4;\n x.add(ms,(q,t)=>{if(!d.isConnected)return false;const{p,w,h}=mid(x,d);x.occlude(p,w*.9,h*.93);\n  for(let j=0;j<3;j++){",
    "function cardCharge(d,r,ms){const x=use3d();if(!x)return;const col=auraColors(r),{T,S,RX,RY,RZ,of}=M4;\n x.add(ms,(q,t)=>{if(!d.isConnected)return false;const{p,w,h}=mid(x,d);x.occlude(p,w*.9,h*.93);\n  if(!inSpace())for(let j=0;j<3;j++){")
rep("function cardFx(d,r){const x=use3d();if(!x)return;const rank=RANKS.indexOf(r),col=auraColors(r),{T,S,RX,RY,RZ,of}=M4;\n const first=mid(x,d),c=[first.p[0],first.p[1],0];\n",
"""function cardFx(d,r){const x=use3d();if(!x)return;const rank=RANKS.indexOf(r),col=auraColors(r),{T,S,RX,RY,RZ,of}=M4;
 const first=mid(x,d),c=[first.p[0],first.p[1],0];
 // 宇宙の中: 輪や魔法陣は出さず、光の粒とやわらかい後光だけ
 if(inSpace()){const hi=isHi(r),top=isTop(r);x.emit([c[0],c[1],10],{n:top?130:hi?80:34,speed:top?420:hi?300:200,colors:col,life:2400,size:3.2,g:-12,drag:1.7});
  x.add(600000,(q,t0)=>{if(!d.isConnected||d.id!=='big'||d.classList.contains('cutcard'))return false;const t=q*600,{p,w,h}=mid(x,d);if(w<20)return;x.occlude(p,w*.9,h*.93);
   if(hi)x.glow([p[0],p[1],-120],(top?250:200)+Math.sin(t*1.7)*12,col[0],top?.3:.2,top?320:260,0,true);
   for(let n=0,m=top?46:hi?28:12;n<m;n++){const k=(n*.618+t*(.025+(n%5)*.007))%1,ang=n*2.399+t*(.12+(n%3)*.05),rr=w*(.62+((n*.377)%1)*.55),tw=.5+.5*Math.sin(t*2.6+n*1.9);x.glow([p[0]+Math.cos(ang)*rr,p[1]+(k-.5)*h*1.7,Math.sin(ang)*rr*.6],1.4+(n%4)*.8,col[n%3],tw*Math.sin(k*Math.PI))}});return}
""")
# LR: 輪と台座をやめて宇宙に浮かぶ
rep("function gyro(x,c,rad,t,a=1){const{","function gyro(x,c,rad,t,a=1){if(inSpace())return;const{")
i=s.index("  x.draw('disc',of(T(p[0],floor,-30),RX(.3),RY(t*.35),S(165*on)),'#c98206',.5,7);"); j=s.index("  motes(x,[p[0],p[1],-cw*.55]",i); s=s[:i]+s[j:]
rep("x.draw('disc',of(T(...v),RX(.42),RY(t*(.9+eased*.4)),S(260*on*(1-end*.7))),'#e8960c',.7,7);","if(!inSpace())x.draw('disc',of(T(...v),RX(.42),RY(t*(.9+eased*.4)),S(260*on*(1-end*.7))),'#e8960c',.7,7);")
x=".c[data-r=SECRET],.d3[data-r=SECRET]{"
rep(x,"""#space{position:fixed;left:0;top:0;width:100vw;height:100%;z-index:5;pointer-events:none}
.rays{display:none!important}
body.inspace .urdim,body.inspace .urdim.lit,body.inspace .urdim.lrdim,body.inspace .urdim.lrdim.lit{background:transparent}
body.inspace #show,body.inspace #msg{position:relative;z-index:6}
body.inspace #msg{text-shadow:0 1px 8px #000,0 0 3px #000}
body.inspace #show>#big,body.inspace #show>.lrhold,body.inspace #show>.rank{animation-name:spacefloat;animation-duration:6.5s;animation-timing-function:ease-in-out;animation-iteration-count:infinite}
#pack.floaty,#pack.floaty.idle{animation:spacefloat 5.2s ease-in-out infinite}
@keyframes spacefloat{0%,100%{translate:0 0;rotate:0deg}25%{translate:7px -13px;rotate:2.2deg}50%{translate:-2px -3px;rotate:-.4deg}75%{translate:-8px 11px;rotate:-2.4deg}}
body.cutclose{touch-action:pan-y}
#show,#new,#result{touch-action:pan-y}
.autohint{position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom) + 74px);translate:-50% 0;z-index:100000;pointer-events:none;white-space:nowrap;font-size:.7rem;color:#fff;background:#000a;padding:5px 12px;border-radius:99px}
.closecut{position:fixed;width:140vmax;height:5px;margin:-2.5px 0 0 -70vmax;z-index:100001;pointer-events:none;border-radius:99px;background:linear-gradient(90deg,transparent,#bfe4ff 25%,#fff 50%,#bfe4ff 75%,transparent);box-shadow:0 0 18px 4px #7fc4ffaa}
#result::after{content:"指で画面の端まで切っても閉じます";display:block;width:100%;text-align:center;font-size:.68rem;opacity:.6;margin-top:6px}
"""+x)
open(p,'w',encoding='utf-8').write(s)
h=root+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定(開封演出): 昇格の輪っかと集中線はダサいので廃止。開けたら宇宙に放り出されてふわふわ浮いて昇格→結果。SPACE(専用WebGL: 星雲・星・惑星)、body.inspace中は ring/x.wave/gyro/魔法陣を出さない、.rays は非表示\n- 結果(またはカード最後の1枚)で指を画面の左右の端まで切ると閉じて次のパックへ(closecut)。さらにユーザー指定で自動でも閉じる(最後のカード7秒・結果画面5秒、画面を触るとその結果では停止、.autohint)。「画面端まで切れたら勝手に結果が閉じる」をこう解釈(要確認)\n\n## 別チャットへの引き継ぎ")
open(h,'w',encoding='utf-8').write(t)
