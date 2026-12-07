import re
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def block(i,new):
    global s
    s,n=re.subn(r'<style id="%s">.*?</style>\n'%i,lambda m:new,s,flags=re.S);assert n==1,i
block('bookmem','''<style id="bookmem">
/* 落ちない工夫: 長い図鑑を丸ごと動かさない(カードの見た目は元のまま。一覧は bookFill が近くの分だけ作る) */
html.ui2 [data-view=book]:not(.off){animation:none}
</style>
''')
block('bookvirt','''<style id="bookvirt">
#book .vcell{display:grid;min-width:0;min-height:215px}
</style>
''')
a="{rootMargin:'350px 0px'}";assert s.count(a)==1;s=s.replace(a,"{rootMargin:'150px 0px'}")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザーの希望(お試し): 一覧の見た目(立体・影・キラの動き)は元に戻し、落ちない工夫は仮想表示(rootMargin 150px)・長い一覧を丸ごと動かさない・一覧中は展示室を作らない だけ。また落ちたら pre_restore の軽い描き方(bookmem/bookvirt)に戻す\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
