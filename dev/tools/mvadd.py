p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
js='''<script>
// 引っ越し: 昔のリンク(hoshikuzu-games)から渡されたセーブを、ゲームが読み込む前に取り込む
(()=>{const m=location.hash.match(/^#move=(.+)$/);if(!m)return;try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}
 if(!document.referrer.startsWith('https://hoshikuzu-games.github.io/'))return alert('引っ越しできませんでした。昔のリンクを開いて、ボタンから移動してください。');
 try{const d=JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(decodeURIComponent(m[1])),c=>c.charCodeAt(0)))),KEYS=['hoshi2','hoshi2stats','hoshi_net','hoshi_cloud'];
  for(const k of KEYS)if(k in d)JSON.parse(d[k]);if(!d.hoshi2&&!d.hoshi2stats)throw 0;
  const count=v=>{try{return Object.keys(JSON.parse(v).own||{}).length}catch(e){return 0}},now=localStorage.getItem('hoshi2');
  if(count(now)&&!confirm('今のデータ（カード'+count(now)+'種類）を、昔のリンクのデータ（カード'+count(d.hoshi2)+'種類）に置き換えますか？'))return;
  const keep={};for(const k of KEYS){const v=localStorage.getItem(k);if(v)keep[k]=v}localStorage.setItem('hoshi_premove',JSON.stringify(keep));
  if(d.hoshi_net&&!d.hoshi_cloud)localStorage.removeItem('hoshi_cloud');
  for(const k of KEYS)if(d[k])localStorage.setItem(k,d[k]);
  alert('お引っ越し完了！カード'+count(d.hoshi2)+'種類を引き継ぎました。')}catch(e){alert('引っ越しデータを読み込めませんでした。昔のリンクからもう一度試してください。')}})();
</script>
'''
i=s.index('<meta charset');i=s.index('>',i)+1
s=s[:i]+'\n'+js+s[i:];open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 公開URLが https://lomxgame.github.io/monster-card/ に変更(昔: https://hoshikuzu-games.github.io/monster-card/)。昔のURLに置く引っ越しページが #move= でセーブを渡し、head内のスクリプトが取り込む(referrer確認)\\n\\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
