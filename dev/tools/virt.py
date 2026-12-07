p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
a=s.index(" $('book').replaceChildren(...ids.map(i=>{const n=kindCount(k,i);if(!n)return unknown(i);");b=s.index('\n',a)
s=s[:a]+" bookFill(ids,k);"+s[b:]
js='''// 一覧は画面の近くのカードだけを作り、離れたら消す(全部いっぺんに作るとiPhoneでページが落ちる)
let bookIO=null;
function bookCard(i,k){if(!kindCount(k,i))return unknown(i);const d=card(i);kiraSkin(d,k);bookMarks(d,i,k);for(const m of d.querySelectorAll('img'))m.decoding='async';return d}
function bookFill(ids,k){bookIO?.disconnect();const box=$('book');box.replaceChildren();
 bookIO=new IntersectionObserver(list=>{for(const e of list){const c=e.target;if(e.isIntersecting){if(!c.firstChild){c.append(bookCard(+c.dataset.n,k));c.style.minHeight=''}}
  else if(c.firstChild){const h=c.offsetHeight;if(h)c.style.minHeight=h+'px';c.replaceChildren()}}},{rootMargin:'350px 0px'});
 box.append(...ids.map(i=>{const c=el('div','vcell');c.dataset.n=i;return c}));for(const c of box.children)bookIO.observe(c)}
'''
rep("function book(){achievements();",js+"function book(){achievements();")
css='''<style id="bookvirt">
#book .vcell{display:grid;min-width:0;min-height:215px}
html #book .c,html #book .c:nth-child(n){content-visibility:visible;contain-intrinsic-size:none}
/* 一覧のキラは軽い描き方にする(大きな光や重ねた模様を付けない) */
html #book .c.kt1{background:linear-gradient(160deg,#ffe98a,#a8740c 55%,#d9a32a)!important;box-shadow:inset 0 0 0 2px #fff8d0!important}
html #book .c.kt2{background:linear-gradient(160deg,#ff5fa2,#ffb13b 22%,#ffee55 40%,#4ee89a 58%,#3cc4ff 76%,#8f6bff)!important;border:4px solid #fff!important;box-shadow:none!important}
html #book .kfx{background:none!important;box-shadow:none!important}html #book .kfx::after{display:none}
html #book .kfx u{filter:none!important}html #book .kfx u:nth-of-type(n+3){display:none}
html #book .kfx em{box-shadow:none;text-shadow:none}
html #book .c.god{box-shadow:none!important}
</style>
'''
i=s.rindex('</body>') if '</body>' in s else len(s);s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 図鑑一覧は仮想表示: bookFill/bookCard, #book>.vcell を IntersectionObserver で出し入れ(1回目の軽量化後もキラ切替でiPhoneが落ちたため)。一覧のキラは<style id=bookvirt>の軽い描き方\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
