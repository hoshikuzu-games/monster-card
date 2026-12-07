p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
i=s.index("// ── ログインとクラウドセーブ");j=s.index("function setTab(t){")
b=s[i:j];n=b.count('snapshot(');b=b.replace('snapshot(','cloudData(');print('renamed',n);s=s[:i]+b+s[j:]
# 念のため: 開封演出で何か失敗しても、止まらずに結果画面へ進む
a="async function burst(){if(state!=='ready')return;";assert s.count(a)==1
s=s.replace(a,"""async function burst(){try{await burstRun()}catch(e){console.error(e);if(state==='ready')return build();
 try{endCharge();standing?.remove();clearUr();SPACE.off();unlockView();$('pack').style.opacity='';$('shop').hidden=true;at=got.length;next()}catch(e2){console.error(e2);build()}}}
async function burstRun(){if(state!=='ready')return;""")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 不具合修正: ログイン追加時の関数名 snapshot() が開封用 snapshot() を上書きし、開封が固まっていた→クラウド側を cloudData() に改名。burst() は失敗しても結果画面へ進む。今後、関数を足したら同名の重複を確認し、開封テストも流す\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
