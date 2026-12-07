p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('<button id="bulk" type="button"></button>','<div id="booktabs" role="tablist"></div><button id="bulk" type="button"></button>')
rep(""" $('num').textContent=ids.filter(i=>own[i]).length+'/'+ids.length;$('book').replaceChildren(...ids.map(i=>{if(!own[i])return unknown(i);const d=card(i);if(canUp(i))d.classList.add('canup');if(canAw(i))d.classList.add('canaw');return d}));""",
""" const k=bookKind();$('num').textContent=ids.filter(i=>kindCount(k,i)).length+'/'+ids.length;bookTabs(ids);
 $('book').replaceChildren(...ids.map(i=>{const n=kindCount(k,i);if(!n)return unknown(i);const d=card(i);kiraSkin(d,k);if(k)d.querySelector('.pw').textContent=`力${cpow(i)}　×${n}`;else{if(canUp(i))d.classList.add('canup');if(canAw(i))d.classList.add('canaw')}return d}));""")
rep("function book(){achievements();","""// 図鑑の切り替え: 0=ふつう 1=キラ 2=キラキラ。それぞれ別の場所に並べる
const BOOKS=['ふつう','✨キラ','🌈キラキラ'];
const bookKind=()=>stats.bookKind===1||stats.bookKind===2?stats.bookKind:0;
function kindCount(k,i){if(!own[i])return 0;if(!k)return own[i];const two=stats.kira2?.[i]||0;return k===2?two:Math.max(0,(stats.kira?.[i]||0)-two)}
function bookTabs(ids){$('booktabs').replaceChildren(...BOOKS.map((name,k)=>{const b=document.createElement('button');b.type='button';b.dataset.k=k;b.setAttribute('role','tab');b.setAttribute('aria-selected',bookKind()===k);if(bookKind()===k)b.className='on';
  b.innerHTML=`${name}<small>${ids.filter(i=>kindCount(k,i)).length}/${ids.length}</small>`;b.onclick=()=>bookGo(k);return b}))}
function bookGo(k){const from=bookKind();k=Math.max(0,Math.min(2,k));if(k===from)return;stats.bookKind=k;saveStats();se('pa',1.1);book();bookView();
 const t=$('book').hidden?$('rackwrap'):$('book');t.animate([{transform:`translateX(${k>from?60:-60}px)`,opacity:0},{transform:'none',opacity:1}],{duration:260,easing:'ease-out'})}
// 一覧を左右にスライドして切り替える（ラックは指で回すので対象外）
(()=>{let st=null,swiped=0;const box=()=>document.querySelector('[data-view=book]');
 addEventListener('pointerdown',e=>{st=box()?.contains(e.target)&&!e.target.closest('#rackwrap,#detail')?{x:e.clientX,y:e.clientY}:null},true);
 addEventListener('pointermove',e=>{if(!st)return;const dx=e.clientX-st.x,dy=e.clientY-st.y;if(Math.abs(dy)>40){st=null;return}if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.6){st=null;swiped=performance.now();bookGo(bookKind()+(dx<0?1:-1))}},true);
 addEventListener('pointercancel',()=>st=null,true);addEventListener('pointerup',()=>st=null,true);
 addEventListener('click',e=>{if(performance.now()-swiped<400&&box()?.contains(e.target)){e.stopPropagation();e.preventDefault()}},true)})();
function book(){achievements();""")
rep("function bookView(){const grid=rackS.dead||rackS.lost||(isLite()?stats.liteBook!=='rack':stats.bookView==='grid');$('rackwrap').hidden=grid;$('book').hidden=!grid;$('bookmode').hidden=!!(rackS.dead||rackS.lost);",
    "function bookView(){const only=bookKind()>0,grid=only||rackS.dead||rackS.lost||(isLite()?stats.liteBook!=='rack':stats.bookView==='grid');$('rackwrap').hidden=grid;$('book').hidden=!grid;$('bulk').style.display=only?'none':'';$('bookmode').hidden=only||!!(rackS.dead||rackS.lost);")
rep("if(stats.kira?.[i])kiraSkin(o.querySelector('.d3'),stats.kira2?.[i]?2:1);",
    "{const inBook=!document.querySelector('[data-view=book]').classList.contains('off'),t=inBook?bookKind():stats.kira2?.[i]?2:stats.kira?.[i]?1:0;if(t)kiraSkin(o.querySelector('.d3'),t)}")
rep(".closecut{","""[data-view=book]{touch-action:pan-y;min-height:75vh}[data-view=book] #book{touch-action:pan-y}
#booktabs{display:flex;gap:6px;margin:8px 0 4px}#booktabs button{flex:1;min-width:0;padding:8px 2px;border-radius:12px;border:2px solid #ffffff2e;background:#ffffff10;color:#fff;font-weight:900;font-size:.82rem;white-space:nowrap}#booktabs small{display:block;font-size:.62rem;opacity:.75}
#booktabs button.on{border-color:#fff;background:#ffffff26}#booktabs button.on[data-k="1"]{border-color:#ffe27a;box-shadow:0 0 10px #ffe27a77}#booktabs button.on[data-k="2"]{border-color:transparent;background:linear-gradient(90deg,#c23a6e,#b87a14,#1f9a64,#2a6ad8,#8a44d8)}
.closecut{""")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: 図鑑をふつう/キラ/キラキラの別々の場所に(タブ #booktabs ＋ 一覧の左右スライド)。stats.bookKind、kindCount()。キラ/キラキラは一覧表示のみ(3Dラックはふつうだけ)\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read().rstrip('\n')+"\n図鑑は「ふつう・キラ・キラキラ」に分かれていて、タブか左右のスライドで切り替えます。\n";open(h,'w',encoding='utf-8').write(t)
