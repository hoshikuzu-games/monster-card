import sys
p=sys.argv[1]+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("for(const id of ['book','new'])document.getElementById(id).addEventListener('click',ev=>{const c=ev.target.closest('.c[data-i]');if(c)showDetail(+c.dataset.i)});",
"""// 結果一覧が出た直後は、開封中の連打がカードに当たるので無視する（連打が続く間は延長し、少し手を止めれば押せる）
let newGuard=0;const guardNew=()=>{newGuard=performance.now()+700};
for(const id of ['book','new'])document.getElementById(id).addEventListener('click',ev=>{const c=ev.target.closest('.c[data-i]');if(!c)return;
 if(id==='new'&&performance.now()<newGuard){newGuard=Math.max(newGuard,performance.now()+450);return}
 showDetail(+c.dataset.i)});""")
rep("if(at>=got.length){state='done';","if(at>=got.length){state='done';guardNew();")
open(p,'w',encoding='utf-8').write(s)
h=sys.argv[1]+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 修正: 開封中の連打で結果一覧のカード詳細が開く不具合 → newGuard(結果表示から0.7秒、連打中は0.45秒ずつ延長。図鑑は対象外)\n\n## 別チャットへの引き継ぎ")
open(h,'w',encoding='utf-8').write(t)
