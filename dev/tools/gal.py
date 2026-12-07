p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# ── カードラックを撤廃して、3Dの展示室に置き換える ──
a=s.index("// ── 図鑑のカードラック（WebGL）");z=s.index("// 開封結果は最高ランクから順に並べる",a)
js=r"""// ── 図鑑の展示室: 厚みのあるカードが宇宙の展示室に弧を描いて並ぶ。指で回し、中央のカードを押すと詳細 ──
const gal={pos:null,goal:null,v:0,ids:[],kind:0,els:new Map(),held:null,raf:0,seen:false,built:false,tx:0,ty:0,at:-1};
const galMax=()=>gal.ids.length-1,galClamp=k=>Math.max(0,Math.min(galMax(),k));
function galSlot(n){const i=gal.ids[n],k=gal.kind,have=kindCount(k,i),r=C[i][2],o=el('div','gslot'+(have?'':' lost'));o.dataset.n=n;o.style.setProperty('--k',R[r][0]);
 let c;if(!have)c=unknown(i);else{c=card(i);kiraSkin(c,k);if(k)c.querySelector('.pw').textContent=`力${cpow(i)}　×${have}`;else{if(canUp(i))c.classList.add('canup');if(canAw(i))c.classList.add('canaw')}}
 c.removeAttribute('data-i');
 const slab=el('div','gslab'),front=el('div','gface'),back=el('div','gback','<b>★</b><span>ほしくず召喚録</span><small>HOSHIKUZU CARD</small>'),ref=el('div','grefl');
 front.append(c);front.insertAdjacentHTML('beforeend','<i class="gglare"></i><i class="gshade"></i>');ref.append(c.cloneNode(true));
 slab.append(back,...['l','r','t','b'].map(e=>el('i','gedge '+e)),front,ref);o.append(slab);$('gal').append(o);
 return{o,slab,glare:front.querySelector('.gglare'),shade:front.querySelector('.gshade')}}
function galPlace(now){const q=gal,p=q.pos,t=now/1000,lite=isLite(),mid=Math.round(galClamp(p));
 for(const [n,e] of q.els)if(Math.abs(n-p)>5.2){e.o.remove();q.els.delete(n)}
 for(let n=Math.max(0,Math.floor(p)-4);n<=Math.min(galMax(),Math.ceil(p)+4);n++){let e=q.els.get(n);if(!e){e=galSlot(n);q.els.set(n,e)}
  const d=n-p,ad=Math.abs(d),near=Math.min(ad,1),sg=Math.sign(d),front=1-near;
  const x=sg*(near*138+Math.max(ad-1,0)*40),z=front*60-near*150-Math.max(ad-1,0)*55;
  const ry=-sg*near*56+front*(q.tx+(lite?0:Math.sin(t*.7)*7)),rx=front*(q.ty+(lite?0:Math.sin(t*.53)*2.5)),y=front*(lite?0:Math.sin(t*1.1)*4);
  e.o.style.transform=`translate3d(${x}px,${y}px,${z}px)`;e.o.style.zIndex=100-Math.round(ad*10);e.o.style.visibility=ad>4.4?'hidden':'visible';
  e.slab.style.transform=`rotateX(${rx}deg) rotateY(${ry}deg)`;e.o.classList.toggle('mid',n===mid);
  e.shade.style.opacity=Math.min(.78,near*.38+Math.max(ad-1,0)*.17);e.glare.style.backgroundPosition=`${50-ry*2.6}% ${50+rx*4}%`}
 if(mid!==q.at){q.at=mid;galInfo(mid)}}
function galInfo(n){const q=gal,i=q.ids[n];if(i===undefined)return;const k=q.kind,have=kindCount(k,i),r=C[i][2];
 $('galwrap').style.setProperty('--k',R[r][0]);
 $('galname').innerHTML=`<b>${r}</b><strong>${have?C[i][0]:'？？？'}</strong><small>${have?`力 ${cpow(i)}　×${have}${!k&&canUp(i)?'　<em>合成OK</em>':''}`:k?`この${k===2?'キラキラ':'キラ'}はまだ持っていません`:'まだ出会っていません'}</small><span>${n+1} / ${q.ids.length}</span>`;
 if(document.activeElement!==$('galbar'))$('galbar').value=n;
 for(const b of $('galjump').children)b.classList.toggle('on',b.dataset.r===r)}
function galFill(ids,kind){const q=gal;galBind();q.ids=ids;q.kind=kind;q.els.forEach(e=>e.o.remove());q.els.clear();q.at=-1;
 if(q.pos===null){const f=ids.findIndex(i=>own[i]);q.pos=q.goal=Math.max(0,f)}
 q.pos=galClamp(q.pos);q.goal=galClamp(q.goal??q.pos);$('galbar').max=galMax();
 $('galjump').replaceChildren(...['SECRET',...DESC].filter(r=>ids.some(i=>C[i][2]===r)).map(r=>{const b=el('button','',r==='SECRET'?'★':r);b.type='button';b.dataset.r=r;if(r==='SECRET')b.setAttribute('aria-label','シークレット');b.style.setProperty('--k',R[r][0]);
  b.onclick=()=>{const n=ids.findIndex(i=>C[i][2]===r);if(Math.abs(n-q.pos)>7)q.pos=n+(n>q.pos?-7:7);q.goal=n;q.v=0;se('pa',1.1);galStart()};return b}));
 bookView();galPlace(performance.now());galStart()}
function galStart(){const q=gal;if(q.raf)return;let last=performance.now();
 const tick=now=>{const dt=Math.max(0,Math.min(.05,(now-last)/1000));last=Math.max(last,now);
  if(!q.held){if(Math.abs(q.v)>.4){q.pos+=q.v*dt;q.v*=Math.exp(-dt*3.6);if(q.pos<0||q.pos>galMax()){q.pos=galClamp(q.pos);q.v=0}q.goal=galClamp(Math.round(q.pos+q.v*.22))}
   else{q.v=0;q.pos+=(q.goal-q.pos)*(1-Math.exp(-dt*11));if(Math.abs(q.goal-q.pos)<.002)q.pos=q.goal}
   q.tx*=Math.exp(-dt*5);q.ty*=Math.exp(-dt*5)}
  if(q.ids.length)galPlace(now);
  q.raf=q.seen&&!$('galwrap').hidden&&(!isLite()||q.held||q.v||q.pos!==q.goal)?requestAnimationFrame(tick):0};
 q.raf=requestAnimationFrame(tick)}
function galBind(){const q=gal,box=$('gal');if(q.built)return;q.built=true;
 new IntersectionObserver(a=>{q.seen=a[a.length-1].isIntersecting;if(q.seen)galStart()}).observe(box);
 box.addEventListener('pointerdown',e=>{q.held={id:e.pointerId,sx:e.clientX,sy:e.clientY,x:e.clientX,t:performance.now(),move:false,slot:e.target.closest('.gslot')};q.v=0;galStart()});
 box.addEventListener('pointermove',e=>{const h=q.held;if(!h||e.pointerId!==h.id)return;const dx=e.clientX-h.sx,dy=e.clientY-h.sy;
  if(!h.move){if(Math.hypot(dx,dy)<8)return;h.move=true;try{box.setPointerCapture(h.id)}catch{}}
  const now=performance.now(),step=-(e.clientX-h.x)/108;q.pos=Math.max(-.4,Math.min(galMax()+.4,q.pos+step));q.v=Math.max(-30,Math.min(30,step*1000/Math.max(16,now-h.t)));
  q.ty=Math.max(-22,Math.min(22,-dy*.16));q.tx=Math.max(-24,Math.min(24,(e.clientX-h.x)*1.4));h.x=e.clientX;h.t=now});
 const up=e=>{const h=q.held;if(!h||e.pointerId!==h.id)return;q.held=null;
  if(h.move){if(performance.now()-h.t>90)q.v=0;q.goal=galClamp(Math.round(q.pos+q.v*.2));galStart();return}
  if(e.type!=='pointerup'||!h.slot)return;const n=+h.slot.dataset.n,i=q.ids[n];
  if(n!==Math.round(q.pos)){q.goal=n;se('pa',1.1)}
  else if(kindCount(q.kind,i)){se('pa');setTimeout(()=>showDetail(i),30)}
  else h.slot.firstChild.animate([0,1,-1,.7,-.5,0].map(k=>({translate:`${k*12}px 0`})),380);
  galStart()};
 box.addEventListener('pointerup',up);box.addEventListener('pointercancel',up);
 box.addEventListener('wheel',e=>{e.preventDefault();q.goal=galClamp(Math.round(q.goal)+Math.sign(e.deltaY||e.deltaX));galStart()},{passive:false});
 $('galbar').oninput=e=>{q.pos=q.goal=+e.target.value;q.v=0;galStart()};
 $('galprev').onclick=()=>{q.goal=galClamp(Math.round(q.goal)-1);galStart()};$('galnext').onclick=()=>{q.goal=galClamp(Math.round(q.goal)+1);galStart()};
 $('bookmode').onclick=()=>{stats.bookGrid=!stats.bookGrid;saveStats();bookView()}}
function bookView(){const grid=!!stats.bookGrid;$('galwrap').hidden=grid;$('book').hidden=!grid;$('bulk').style.display=bookKind()?'none':'';$('bookmode').textContent=grid?'🪐 展示室で見る':'▦ 一覧で見る';if(!grid)galStart()}
"""
s=s[:a]+js+s[z:]
rep("bk.onclick=bulkOpen;rackFill(ids)}","bk.onclick=bulkOpen;galFill(ids,k)}")
rep(" const t=$('book').hidden?$('rackwrap'):$('book');"," const t=$('book').hidden?$('gal'):$('book');")
rep("!e.target.closest('#rackwrap,#detail')","!e.target.closest('#gal,#galbar,#detail')")
# HTML
i=s.index('<button id="bookmode" type="button"></button>');i=s.index('<div id="rac',i);j=s.index('<div id="book"',i)
html='<div id="galwrap"><div id="gal"></div><div id="galname"></div><div class="galctl"><button id="galprev" type="button" aria-label="前のカード">◀</button><input id="galbar" type="range" min="0" step="1" aria-label="カードを早送り"><button id="galnext" type="button" aria-label="次のカード">▶</button></div><div id="galjump"></div><small class="galhint">左右になぞって回す・中央のカードを押すと詳細</small></div>'
s=s[:i]+html+s[j:]
# CSS: ラックの見た目を消して展示室に
i=s.index("#bookmode{display:block");j=s.index("#rackwrap small{",i);j=s.index("\n",j)+1
css="""#bookmode{display:block;margin:8px 0 0 auto;padding:7px 14px;border:1px solid #fff4;border-radius:99px;background:#ffffff14;color:#fff;font-weight:bold;font-size:.78rem}
#galwrap[hidden],#book[hidden]{display:none}#galwrap{--k:#9aa0b5}
#gal{position:relative;height:478px;margin:8px -12px 0;overflow:hidden;border-radius:20px;perspective:1100px;perspective-origin:50% 42%;touch-action:pan-y;cursor:grab;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;
 background:radial-gradient(ellipse 46% 62% at 50% -4%,color-mix(in srgb,var(--k) 55%,transparent),transparent 100%),radial-gradient(ellipse 80% 15% at 50% 80%,color-mix(in srgb,var(--k) 38%,transparent),transparent 100%),linear-gradient(#03040c 0,#0a0d22 62%,#171b38 77%,#06070f 78%,#0b0d1c 100%);box-shadow:inset 0 0 0 1px #ffffff22,0 14px 30px #0009}
#gal::before{content:'';position:absolute;inset:0 0 22%;pointer-events:none;background:radial-gradient(circle 1px at 12% 18%,#fff 60%,transparent),radial-gradient(circle 1px at 83% 11%,#fff 60%,transparent),radial-gradient(circle 1.4px at 68% 33%,#cfe0ff 60%,transparent),radial-gradient(circle 1px at 23% 52%,#fff 60%,transparent),radial-gradient(circle 1.2px at 91% 57%,#fff 60%,transparent),radial-gradient(circle 1px at 6% 76%,#fff 60%,transparent),radial-gradient(circle 1px at 41% 9%,#fff 60%,transparent),radial-gradient(circle 1px at 57% 69%,#fff 60%,transparent)}
.gslot{position:absolute;left:50%;top:28px;width:196px;height:344px;margin-left:-98px;transform-style:preserve-3d}
.gslab{position:absolute;inset:0;transform-style:preserve-3d}
.gface,.gback{position:absolute;inset:0;border-radius:12px;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.gface{transform:translateZ(7px)}.gface>.c,.grefl>.c{position:relative;box-sizing:border-box;width:100%;height:100%;margin:0;display:flex;flex-direction:column;text-align:center;overflow:hidden;opacity:1}
.gface .art,.grefl .art{flex:1;aspect-ratio:auto;min-height:0}.gslot .c.unknown{align-items:stretch;gap:4px;background:linear-gradient(160deg,#1b1a36,#0a0a18)}.gslot .c.unknown .art span{font-size:4.6rem;text-shadow:0 0 22px var(--k)}
.gglare{position:absolute;inset:3px;z-index:5;border-radius:10px;pointer-events:none;background:linear-gradient(112deg,transparent 38%,#ffffff40 47%,#ffffff12 53%,transparent 62%);background-size:300% 300%;mix-blend-mode:screen}
.gshade{position:absolute;inset:0;z-index:6;border-radius:12px;pointer-events:none;background:#02030a;opacity:0}
.gback{transform:rotateY(180deg) translateZ(7px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;border:3px solid var(--k);background:radial-gradient(circle at 50% 42%,#3b2f7a,#120e2e 70%);color:#ffe9a8}.gback b{font-size:3rem;text-shadow:0 0 20px #ffd66b}.gback span{font-weight:900}.gback small{font-size:.58rem;letter-spacing:.2em;opacity:.7}
.gedge{position:absolute;display:block;background:linear-gradient(90deg,#12142a,var(--k) 45%,#fff 52%,var(--k) 60%,#12142a)}
.gedge.l,.gedge.r{top:8px;bottom:8px;width:14px;background:linear-gradient(#20233f,var(--k) 22%,#fff 31%,var(--k) 40%,#2a2d4e 75%,var(--k))}
.gedge.l{left:-7px;transform:rotateY(-90deg)}.gedge.r{right:-7px;transform:rotateY(90deg)}
.gedge.t,.gedge.b{left:8px;right:8px;height:14px}.gedge.t{top:-7px;transform:rotateX(90deg)}.gedge.b{bottom:-7px;transform:rotateX(-90deg)}
.grefl{position:absolute;left:0;top:calc(100% + 16px);width:100%;height:100%;transform:translateZ(7px) scaleY(-1);opacity:.3;pointer-events:none;-webkit-mask-image:linear-gradient(to top,#000,transparent 34%);mask-image:linear-gradient(to top,#000,transparent 34%)}
.gslot:not(.mid) .grefl{opacity:.14}.gslot.lost .grefl{opacity:.1}
.gslot.mid .gface>.c{box-shadow:0 0 28px color-mix(in srgb,var(--k) 70%,transparent),0 18px 30px #000c}
#galname{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:2px 10px;margin:10px 0 0;padding:9px 12px;border-radius:14px;text-align:left;border:1px solid color-mix(in srgb,var(--k) 70%,transparent);background:linear-gradient(120deg,color-mix(in srgb,var(--k) 24%,#0c0d20),#0c0d20 65%);box-shadow:0 6px 16px #0007}
#galname b{grid-row:span 2;font-size:1.3rem;font-weight:900;color:var(--k);text-shadow:0 0 12px var(--k);min-width:2.4em;text-align:center}#galname strong{font-size:.98rem;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#galname small{grid-column:2;font-size:.72rem;opacity:.85}#galname em{font-style:normal;font-weight:900;color:#6dffb0}#galname span{grid-column:3;grid-row:1/span 2;font-size:.72rem;opacity:.65}
.galctl{display:flex;align-items:center;gap:8px;margin:9px 0 0}.galctl button{flex:none;width:44px;height:36px;border:0;border-radius:10px;background:#ffffff1c;color:#fff;font-weight:900}#galbar{flex:1;min-width:0;accent-color:var(--k)}
#galjump{display:flex;gap:5px;margin:8px 0 4px}#galjump button{flex:1;min-width:0;padding:7px 0;border-radius:99px;border:2px solid var(--k);background:#0f0c29;color:var(--k);font-weight:900;font-size:.76rem}#galjump button.on{background:var(--k);color:#120c2a}
.galhint{display:block;text-align:center;opacity:.6;font-size:.68rem;margin-bottom:12px}
#book:not([hidden]){perspective:900px}#book .c{transform:rotateX(5deg);transform-origin:50% 100%;filter:drop-shadow(0 9px 7px #000a)}#book .c:nth-child(3n+1){transform:rotateX(5deg) rotateY(9deg)}#book .c:nth-child(3n){transform:rotateX(5deg) rotateY(-9deg)}#book .c:active{transform:scale(.95)}
html.lite .grefl,html.lite .gglare{display:none}html.lite #book .c{filter:none}
"""
s=s[:i]+css+s[j:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定(最新): カードラック(WebGL, rack*)は撤廃・削除済み。図鑑は3D展示室(gal*, #galwrap): 厚みのあるカードのカルーセル+床の映り込み、3ページ共通。stats.bookGridで一覧表示に切替。以前のラック・「キラは一覧のみ」の記述は古い\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read()
import re
t=t.rstrip('\n')+"\n図鑑は3Dの展示室です。左右になぞって回し、中央のカードを押すと詳細が出ます（一覧表示にも切り替え可）。以前のカードラックは廃止しました。\n";open(h,'w',encoding='utf-8').write(t)
