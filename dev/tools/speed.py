p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
# 1) 真っ二つのキラ
rep("const html=d.innerHTML;d.classList.add('cutcard');\n d.innerHTML=`<div class=\"half a\">${html}</div><div class=\"half b\">${html}</div>`;",
    "const html=d.innerHTML,kt=['kt1','kt2'].find(c=>d.classList.contains(c))||'';d.classList.remove('kt1','kt2');d.classList.add('cutcard');\n d.innerHTML=`<div class=\"half a ${kt}\">${html}</div><div class=\"half b ${kt}\">${html}</div>`;")
rep("function kiraSkin(d,t){const face","function kiraSkin(d,t){if(d.classList.contains('cutcard')){d.classList.remove('kt1','kt2');return d.querySelectorAll(':scope>.half').forEach(h=>kiraSkin(h,t))}const face")
rep(".half.b{position:absolute;inset:0;",".half.a{position:relative}#big .half:is(.kt1,.kt2)>b{display:table;margin:18px auto 2px}.half.b{position:absolute;inset:0;")
# 開封中のカードは「今回引いた段階」の見た目にする
rep("d=card(i),r=C[i][2],big=isHi(r),delay=r==='UR'?900","d=card(i);kiraSkin(d,kiraAt[k0]||0);const r=C[i][2],big=isHi(r),delay=r==='UR'?900")
# 2) 開封の速さ
rep("const SET0={music:50,sfx:100,bgm:'both',lite:0}","const SET0={music:50,sfx:100,bgm:'both',lite:0,spd:0,turn:0}")
i=s.index('<div data-view="set" id="settings"><h2>設定</h2>')+len('<div data-view="set" id="settings"><h2>設定</h2>')
btn=lambda k,l: ''.join(f'<button class="mode" data-{k}="{v}" style="flex:1">{t}</button>' for v,t in l)
row=('<div class="vrow"><div><b>開封の速さ</b></div><div class="vctl">'+btn('spd',[(0,'ふつう'),(1,'はやい(2倍)'),(2,'爆速(4倍)')])+'</div><small style="display:block;opacity:.7">開封中の演出が速くなります（効果音の長さは変わりません）</small></div>'
     '<div class="vrow"><div><b>複数引きのカードを自動でめくる</b></div><div class="vctl">'+btn('turn',[(0,'オフ'),(1,'オン')])+'</div></div>')
s=s[:i]+row+s[i:]
rep("box.querySelectorAll('[data-lite]').forEach(b=>b.classList.toggle('on',+b.dataset.lite===+o.lite));",
    "box.querySelectorAll('[data-lite]').forEach(b=>b.classList.toggle('on',+b.dataset.lite===+o.lite));\n for(const k of ['spd','turn'])box.querySelectorAll(`[data-${k}]`).forEach(b=>b.classList.toggle('on',+b.dataset[k]===+o[k]));")
rep("box.querySelectorAll('[data-lite]').forEach(b=>b.onclick=()=>setLite(+b.dataset.lite));",
    "box.querySelectorAll('[data-lite]').forEach(b=>b.onclick=()=>setLite(+b.dataset.lite));\n for(const k of ['spd','turn'])box.querySelectorAll(`[data-${k}]`).forEach(b=>b.onclick=()=>setOpt(k,+b.dataset[k]));")
clock='''// ── 開封の速さ: 開封中だけ時計(タイマー・描画・アニメ)を速く進める。宇宙の背景は realNow/realRAF で今まで通り ──
const SPD=[1,2,4],realNow=performance.now.bind(performance),realRAF=window.requestAnimationFrame.bind(window);
(()=>{const timer=window.setTimeout.bind(window),anim=Element.prototype.animate,fast=new Set;let k=1,base=realNow(),vbase=base,seen=null,since=0;
 const virt=t=>vbase+(t-base)*k;
 function sync(){let n=1;try{if(state==='open'||state==='ready'&&ripping)n=SPD[stats.set?.spd|0]||1}catch{}if(n===k)return;const t=realNow();vbase=virt(t);base=t;k=n;
  if(k===1){for(const a of fast)a.playbackRate=1;fast.clear()}}
 performance.now=()=>virt(realNow());
 window.requestAnimationFrame=f=>realRAF(t=>{sync();f(virt(t))});
 window.setTimeout=(f,ms,...a)=>{sync();return timer(f,(ms||0)/k,...a)};
 const speed=a=>{if(k>1&&a.playbackRate!==k){a.playbackRate=k;fast.add(a)}};
 Element.prototype.animate=function(...v){sync();const a=anim.apply(this,v);speed(a);return a};
 setInterval(()=>{sync();if(k>1)document.getAnimations().forEach(speed);
  // 自動でめくる: タップを待つ状態になったら少し見せて次へ
  let d=null;try{if(state==='open'&&stats.set?.turn&&got.length>1)d=document.getElementById('big')}catch{}
  if(!d||!d.onclick||document.querySelector('.omen,#glass,#detail,.prize3'))return void(seen=null);
  if(d!==seen){seen=d;since=realNow();return}
  if(realNow()-since>(isTop(d.dataset.r)?2400:1000)/Math.sqrt(k)){seen=null;next()}},60)})();
'''
rep("const wait=ms=>new Promise(f=>setTimeout(f,ms));",clock+"const wait=ms=>new Promise(f=>setTimeout(f,ms));")
# 宇宙の背景は実時間のまま
a=s.index("const SPACE=(()=>{");z=s.index("// ──",a+200) if False else s.index("function next(){clearUr()",a)
blk=s[a:z];e=blk.index("SPACE.kind") if False else None
end=blk.index("get kind()") if "get kind()" in blk else None
off=blk.index("off(){document.body.classList.remove('inspace')");off=blk.index("\n",off)
head=blk[:off];n1=head.count('performance.now()');n2=head.count('requestAnimationFrame(loop)')
head=head.replace('performance.now()','realNow()').replace('requestAnimationFrame(loop)','realRAF(loop)');print('space',n1,n2)
s=s[:a]+head+blk[off:]+s[z:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 修正: ハサミで切った時にキラの地が元の枠に残る(sliceCard/kiraSkinがhalfに対応)。開封中のカードは今回引いた段階の見た目\\n- 設定に「開封の速さ」(spd 0/1/2=1/2/4倍)と「自動でめくる」(turn)。開封中だけ performance.now/rAF/setTimeout/animate を倍速化(SPACEは realNow/realRAF)\\n\\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
