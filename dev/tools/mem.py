p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
# 一覧は、絵の読み込みを見える所からにする
rep("d=card(i);kiraSkin(d,k);bookMarks(d,i,k);return d","d=card(i);kiraSkin(d,k);bookMarks(d,i,k);for(const m of d.querySelectorAll('img')){m.loading='lazy';m.decoding='async'}return d")
# 長い一覧を丸ごと動かすと巨大な描画面ができるので、切り替えの動きは展示室とタブだけ
rep("const t=$('book').hidden?$('gal'):$('book');","const t=$('book').hidden?$('gal'):$('booktabs');")
# 一覧表示の間は、隠れている展示室のカードを作らない
rep("bookView();galPlace(performance.now());galStart()}","bookView();if(stats.bookGrid){q.els.forEach(e=>e.o.remove());q.els.clear()}else{galPlace(performance.now());galStart()}}")
rep("$('bookmode').onclick=()=>{stats.bookGrid=!stats.bookGrid;saveStats();bookView()}}","$('bookmode').onclick=()=>{stats.bookGrid=!stats.bookGrid;saveStats();book()}}")
css='''<style id="bookmem">
/* 図鑑の一覧は軽くする(約100枚並ぶので、立体・影・常時アニメを付けるとiPhoneでページが落ちる) */
html #book:not([hidden]){perspective:none}
html #book .c,html #book .c:nth-child(n){transform:none!important;filter:none!important;content-visibility:auto;contain-intrinsic-size:auto 190px}
html #book .c:active{opacity:.7}
html #book .c,html #book .c *,html #book .c::before,html #book .c::after,html #book .c *::before,html #book .c *::after{animation:none!important;transition:none!important;will-change:auto!important;mix-blend-mode:normal!important}
html #book .kfx u{filter:none}html #book .kfx u:nth-of-type(n+4){display:none}
html.ui2 #book .c[data-r].canup::after{inset:2px 2px auto auto}
html.ui2 #book:not([hidden]){background:#0b0b0e}
html.ui2 [data-view=book]:not(.off){animation:none}
</style>
'''
i=s.rindex('</body>') if '</body>' in s else len(s);s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 修正: 図鑑一覧でiPhoneが落ちる(メモリ不足) → <style id=bookmem>: #book .cに立体/影/アニメを付けない+content-visibility、画像lazy、一覧中は展示室のカードを作らない。#bookに常時アニメや3D変形を足さないこと\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
