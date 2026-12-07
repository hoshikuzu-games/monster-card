p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'const fx={' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rep('<canvas class="gl"></canvas><div class="vig"></div>','<canvas class="gl"></canvas><div class="vig"></div><div class="fxl"></div>')
rep(" function hurt(v,from,dmg,head,crit,gs){"," "+r'''const fxo=(css,kf,ms)=>{const l=q('.fxl');if(!l)return;const d=document.createElement('div');d.style.cssText='position:absolute;pointer-events:none;'+css;l.append(d);const a=d.animate(kf,{duration:ms,easing:'ease-out',fill:'forwards'});a.onfinish=()=>d.remove();return d};
 const fx={
  flash(c,ms=120,o=.8){fxo(`inset:0;background:${c}`,[{opacity:o},{opacity:0}],ms)},
  inv(ms=70){if(lite())return;const g=q('.gl');g&&g.animate([{filter:'invert(1) contrast(1.6)'},{filter:'invert(1) contrast(1.6)',offset:.7},{filter:'none'}],{duration:ms})},
  tint(ms=260){const g=q('.gl');g&&g.animate([{filter:'saturate(2.2) hue-rotate(-25deg) contrast(1.3)'},{filter:'none'}],{duration:ms})},
  pulse(k=1.05,ms=220){const g=q('.gl');g&&g.animate([{scale:k},{scale:1}],{duration:ms,easing:'ease-out'})},
  jit(px=10,ms=260){const g=q('.gl');if(!g)return;const kf=[];for(let i=0;i<8;i++)kf.push({translate:`${rand(-px,px)}px ${rand(-px,px)}px`,offset:i/8});kf.push({translate:'0 0'});g.animate(kf,{duration:ms})},
  slash(n=3,col='#ff2040'){for(let i=0;i<n;i++)fxo(`left:-10%;top:${rand(15,85)}%;width:120%;height:${rand(3,7)}px;background:linear-gradient(90deg,#0000,${col},#fff,${col},#0000);rotate:${rand(-18,18)}deg;box-shadow:0 0 14px ${col}`,[{scale:'0 1',opacity:1},{scale:'1 1',opacity:1,offset:.35},{scale:'1 1',opacity:0}],380+i*70)},
  text(t,col='#ff2a4a',ms=1000,size=44,top='30%'){const d=fxo(`left:0;right:0;top:${top};text-align:center;font:900 ${size}px/1 system-ui,sans-serif;letter-spacing:.08em;color:#fff;font-style:italic;text-shadow:-4px 0 #00e5ff,4px 0 ${col},0 0 22px ${col}`,[{opacity:0,scale:1.8},{opacity:1,scale:1,offset:.12},{opacity:1,offset:.75},{opacity:0,scale:1.1}],ms);if(d){d.textContent=t;d.animate([{translate:'0 0'},{translate:'-6px 2px'},{translate:'5px -2px'},{translate:'-3px 0'},{translate:'0 0'}],{duration:ms,easing:'steps(5)'})}},
  bars(col='#ff2040',ms=900){fxo(`left:0;right:0;top:0;height:9%;background:linear-gradient(${col},#0000)`,[{opacity:1,translate:'0 -100%'},{opacity:1,translate:'0 0',offset:.15},{opacity:0}],ms);fxo(`left:0;right:0;bottom:0;height:9%;background:linear-gradient(#0000,${col})`,[{opacity:1,translate:'0 100%'},{opacity:1,translate:'0 0',offset:.15},{opacity:0}],ms)},
  burst(col='#ffd23d'){fxo(`left:50%;top:50%;width:40px;height:40px;margin:-20px;border-radius:50%;border:4px solid ${col};box-shadow:0 0 16px ${col}`,[{scale:.3,opacity:1},{scale:5,opacity:0}],360)}};
 function hurt(v,from,dmg,head,crit,gs){'''.replace('\n','\n',1))
rep("num(v,dmg,head||crit)}","num(v,dmg,head||crit);if(head||crit){fx.flash('#fff',70,.25);fx.burst()}}")
rep("if(v.me){s.shake=.25;","if(v.me){s.shake=.25;fx.flash('#ff0030',170,.35);fx.jit(8,220);fx.tint(260);")
rep("center(head?'<b>HEADSHOT</b>':'<b>撃破！</b>',900)}","""center('<small>撃破！</small>',700);s.stk=(s.stk||0)+1;const sk=s.stk;fx.inv(65);fx.flash(head?'#fff':'#ff2040',140,.5);fx.slash(head||sk>2?5:3,head?'#ffd23d':'#ff2040');fx.pulse(1.06);fx.burst(head?'#ffd23d':'#ff2a4a');fx.text(head?'HEADSHOT':sk===2?'DOUBLE KILL':sk===3?'TRIPLE KILL':sk===4?'QUAD KILL':sk>4?sk+' KILL STREAK':'ELIMINATED',head?'#ffd23d':'#ff2a4a',900,head?48:40)}""")
rep("if(v.me){se('down',1);","if(v.me){se('down',1);s.stk=0;fx.inv(90);fx.flash('#ff0020',320,.6);fx.bars('#ff0020',1400);fx.jit(16,420);")
rep("center(`<b>WAVE ${w}</b><small>${boss?'ボス登場！':'敵 '+n+' 体'}</small>`,1800);","center(`<small>${boss?'ボス登場！':'敵 '+n+' 体'}</small>`,1800);fx.bars(boss?'#ff0020':'#62e8ff',1600);fx.flash('#fff',110,.4);fx.text(boss?'BOSS WAVE '+w:'WAVE '+w,boss?'#ff2a4a':'#62e8ff',1500,46,'22%');if(boss){fx.slash(5);fx.jit(10,400)}")
rep("q('.muz').animate([{opacity:1,scale:1.2},{opacity:0,scale:.4}],{duration:80});","q('.muz').animate([{opacity:1,scale:1.3,rotate:'0deg'},{opacity:0,scale:.4,rotate:'40deg'}],{duration:90});fx.pulse(st.pel>1?1.025:w.gun.t==='snipe'?1.035:1.008,130);")
open(p,'w',encoding='utf-8').write(s)
c=open('/home/claude/tools/fps/fps_pre_world.css',encoding='utf-8').read()
if '.fxl' not in c:
    c+="\n#fps .fxl{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:4}\n#fps .muz{background:radial-gradient(#fff,#ffd86a 26%,#ff7a2000 66%),repeating-conic-gradient(#fffc 0 5deg,#0000 5deg 30deg);-webkit-mask-image:radial-gradient(#000 38%,#0000 72%);mask-image:radial-gradient(#000 38%,#0000 72%);width:96px;height:96px;margin:-48px}\n"
    open('/home/claude/tools/fps/fps_pre_world.css','w',encoding='utf-8').write(c)
print('ok')
