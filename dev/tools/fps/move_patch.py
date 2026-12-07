import re
p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'function moveExtra(' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# ── カラーピッカー+テンプレート
m=re.search(r"const row=el\('div','ftools'\);\[[^\]]*\]\.forEach\(c=>\{.*?row\.append\(b\)\}\);",s,re.S)
assert m
NEW=r"""const PALS=[['ベーシック',['#2b2f45','#8c93a8','#ffffff','#e8443c','#ff9a2e','#ffd93d','#46c46a','#35a7ff','#8b5cff','#ff6fb0','#8a5a34']],['ミリタリー',['#3b4228','#5a6b3a','#8a8f5a','#c2b280','#6e5b3f','#2b2b2b','#4a4f55','#8d8d80']],['ネオン',['#ff2d95','#00f0ff','#b6ff00','#ffee00','#9d4dff','#ff6a00','#00ff9c','#ffffff']],['パステル',['#ffd1dc','#ffe5b4','#fff3b0','#c9f2c7','#bde7ff','#d6c8ff','#ffc8f0','#f4f4f4']],['メタル',['#1c1f24','#3a3f47','#6b7280','#9aa3ad','#c9d1d9','#e8ecef','#b08d57','#d4af37']],['ファイア',['#3d0c02','#8b1a0a','#d62d20','#ff6a13','#ffa41b','#ffd23d','#fff3b0','#2a2a2a']],['アイス',['#0b2545','#13315c','#1f6fb5','#35a7ff','#8ad8ff','#d6f3ff','#ffffff','#7a8aa0']],['カモ',['#4b5320','#6b7a3a','#2f3a1c','#8b7d4a','#3b3024','#a69b6a','#1e2414','#59603a']],['ゴールド',['#3a2a05','#7a5a10','#b8860b','#d4af37','#ffd700','#ffe680','#fff6c8','#ffffff']]];
 if(d.pal==null||d.pal>=PALS.length)d.pal=0;
 const row=el('div','ftools');PALS[d.pal][1].forEach(c=>{const b=el('button',!d.er&&d.col.toLowerCase()===c?'on':'');b.type='button';b.style.background=c;b.onclick=()=>{d.col=c;d.er=false;lobby()};row.append(b)});
 const cpk=el('label','fcpick','🎨 好きな色を選ぶ');const cp=document.createElement('input');cp.type='color';cp.value=/^#[0-9a-f]{6}$/i.test(d.col)?d.col:'#2b2f45';cp.oninput=()=>{d.col=cp.value;d.er=false;row.querySelectorAll('button').forEach(b=>b.classList.remove('on'));cpk.style.setProperty('--cc',cp.value)};cpk.style.setProperty('--cc',cp.value);cpk.append(cp);
 const pal=el('div','fseg','<small>色のテンプレート</small>');PALS.forEach(([n_],k)=>{const b=el('button',d.pal===k?'on':'',n_);b.type='button';b.onclick=()=>{d.pal=k;lobby()};pal.append(b)});"""
s=s[:m.start()]+NEW+s[m.end():]
rep(",wrap,row,row2,file,types,nm,go,",",wrap,pal,row,cpk,row2,file,types,nm,go,")
# ── スタミナ・ダッシュ・よじ登り
rep('<button type="button" class="pr">伏せ</button>','<button type="button" class="pr">伏せ</button><button type="button" class="ds">ダッシュ</button><div class="stam"><i></i></div>')
rep("function jump(){if(on||!P.alive||s.over||s.count>0)return;","function jump(){if(on||!P.alive||s.over||s.count>0||P.clm)return;")
rep("  P.eyeH+=([1.55,1.05,.5][P.stance]-P.eyeH)*Math.min(1,dt*12);P.sh=P.eyeH/1.55}","  moveExtra(dt);\n  P.eyeH+=([1.55,1.05,.5][P.stance]-P.eyeH)*Math.min(1,dt*12);P.sh=P.eyeH/1.55}\n"+r"""
 // ══ ダッシュ・スタミナ・よじ登り(ひとり用のみ) ══
 function dashToggle(){if(on||!P.alive||s.over||s.count>0||P.clm)return;if(P.tired||(P.stam??100)<12){center('<small>スタミナ切れ！</small>',600);return}if(P.stance)setStance(0);P.dash=P.dash?0:1}
 function dashInit(){if(on){q('.ds').style.display='none';q('.stam').style.display='none';return}q('.ds').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();dashToggle()},sig)}
 function moveExtra(dt){if(on)return;if(P.stam==null)P.stam=100;const k=s.keys,fx=(k.KeyD?1:0)-(k.KeyA?1:0)+stick.vx,fz=(k.KeyW||k.ArrowUp?1:0)-(k.KeyS||k.ArrowDown?1:0)-stick.vy,l=Math.hypot(fx,fz),sn=Math.sin(P.yaw),cs=Math.cos(P.yaw),dx=(sn*fz+cs*fx)/(l||1),dz=(-cs*fz+sn*fx)/(l||1),live=P.alive&&!s.over&&s.count<=0&&!s.paused;
  if(k.ShiftLeft&&!P._s){P._s=1;dashToggle()}if(!k.ShiftLeft)P._s=0;
  if(P.clm){const c=P.clm;c.t+=dt;const kk=Math.min(1,c.t/c.dur);if(kk<.6){P.jy=c.from+(c.to+.2-c.from)*(kk/.6)}else{P.jy=c.to+.02+Math.max(0,.18*(1-(kk-.6)/.4));const st=c.fw*dt/(c.dur*.4);P.x+=c.dx*st;P.z+=c.dz*st}P.vy=0;if(kk>=1||!P.alive){P.clm=null;P.jy=Math.max(hAt(P.x,P.z),P.jy-.02)}}
  else if(live&&l>.3&&!P.stance&&P.stam>=18&&!P.tired){const h=hAt(P.x+dx*.75,P.z+dz*.75);if(h>P.jy+.25&&h<=3.3&&h-P.jy<=2.6){P.clm={t:0,dur:.62,from:P.jy,to:h,dx,dz,fw:1.3};P.stam-=18;P.stT=0;P.dash=0;se('swish',.7);P.vy=0}}
  if(P.dash){if(!live||l<.3||fz<.2||P.stance||P.clm||s.zoom)P.dash=0;else{P.stam-=26*dt;P.stT=0;const sp2=5.2*.75*dt*Math.min(1,l);move(P,dx*sp2,dz*sp2);P.walk+=dt*5;if(P.stam<=0){P.stam=0;P.dash=0;P.tired=1}}}
  if(!P.dash&&!P.clm){P.stT=(P.stT||0)+dt;if(P.stT>.8)P.stam=Math.min(100,P.stam+22*dt);if(P.tired&&P.stam>=30)P.tired=0}
  const sb=q('.stam');if(sb){sb.firstChild.style.width=P.stam+'%';sb.classList.toggle('low',!!P.tired||P.stam<25);sb.classList.toggle('full',P.stam>=99.5)}const bd=q('.ds');if(bd){bd.classList.toggle('on',!!P.dash);bd.classList.toggle('dis',!!P.tired)}}
""")
rep("const autoLabel=()=>{","dashInit();const autoLabel=()=>{")
open(p,'w',encoding='utf-8').write(s)
css=open('/home/claude/tools/fps/fps_pre_world.css',encoding='utf-8').read()+"""
/* ダッシュ・スタミナ・カラーピッカー */
#fps .ds{position:absolute;left:8px;top:calc(env(safe-area-inset-top) + 424px);width:50px;height:50px;border-radius:50%;border:2px solid #fff8;background:#0a0b1e88;color:#fff;font-weight:900;font-size:.46rem;padding:0;touch-action:none}
#fps .ds.on{background:#e0782acc;box-shadow:0 0 12px #ffa94d}#fps .ds.dis{opacity:.45}
#fps .stam{position:absolute;left:14px;bottom:calc(env(safe-area-inset-bottom) + 54px);width:150px;height:9px;border-radius:9px;background:#0008;border:1px solid #fff5;overflow:hidden;transition:opacity .4s;pointer-events:none;z-index:4}
#fps .stam i{display:block;height:100%;width:100%;background:linear-gradient(90deg,#ffd23d,#ff9a2e)}#fps .stam.low i{background:#ff4d5e}#fps .stam.full{opacity:.25}
#fps .fcpick{display:flex;align-items:center;justify-content:center;gap:10px;margin:8px auto 0;padding:6px 14px;border-radius:999px;border:2px solid #fff5;color:#fff;font-weight:700;font-size:.8rem;width:max-content}
#fps .fcpick input{width:40px;height:28px;border:0;padding:0;background:none}
@media (orientation:landscape) and (max-height:520px){#fps .ds{top:calc(env(safe-area-inset-top) + 314px);width:46px;height:46px}#fps .stam{bottom:calc(env(safe-area-inset-bottom) + 52px);left:16px}}
"""
open('/home/claude/tools/fps/fps_pre_world.css','w',encoding='utf-8').write(css)
print('ok')
