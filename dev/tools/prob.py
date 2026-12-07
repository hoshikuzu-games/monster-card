p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
rep("function awakenOnce(i){if(!canAw(i))return false;own[i]-=NEED[C[i][2]];used[i]=spent(i)+NEED[C[i][2]];aw[i]=(aw[i]||0)+1;return true}",
    "// 覚醒と神化の成功率(%)。今の段階が上がるほど下がる。失敗すると使ったカードはなくなる(段階は下がらない)\nconst AWRATE=[80,70,60,50,45,40,35,30,25,20],GODRATE=[40,30,20,15,10],awRate=i=>AWRATE[aw[i]||0]||0,godRate=i=>GODRATE[godOf(i)]||0;\nfunction awakenOnce(i){if(!canAw(i))return false;const ok=Math.random()*100<awRate(i);own[i]-=NEED[C[i][2]];used[i]=spent(i)+NEED[C[i][2]];if(ok)aw[i]=(aw[i]||0)+1;return ok?'ok':'fail'}")
rep("function godOnce(i){if(!canGod(i))return false;const n=NEED[C[i][2]]*GODCOST;used[i]=spent(i)+n;own[i]-=n;stats.god={...stats.god,[i]:godOf(i)+1};saveStats();return true}",
    "function godOnce(i){if(!canGod(i))return false;const ok=Math.random()*100<godRate(i),n=NEED[C[i][2]]*GODCOST;used[i]=spent(i)+n;own[i]-=n;if(ok)stats.god={...stats.god,[i]:godOf(i)+1};saveStats();return ok?'ok':'fail'}")
# 結果の表示(覚醒・神化)
a=s.index("async function tryAwaken(i,o){");b=s.index("function buyCopy(i){")
new='''// 覚醒・神化の結果。失敗は合成の失敗と同じ揺れ方
function upResult(ok,text){const n=document.getElementById('detail'),box=n.querySelector('.dbox'),w=el('div','mres '+(ok?'ok':'fail'),ok?text:'失敗…');n.append(w);
 w.animate([{transform:'translate(-50%,-50%) scale(2.4)',opacity:0},{transform:'translate(-50%,-50%) scale(1)',opacity:1,offset:.15},{transform:'translate(-50%,-50%) scale(1)',opacity:1,offset:.8},{transform:'translate(-50%,-80%) scale(.95)',opacity:0}],{duration:ok?1800:1100,fill:'forwards'}).onfinish=()=>w.remove();
 if(ok)mergeWin(box);else{box.animate([{filter:'grayscale(1) brightness(.5)',transform:'translateX(-9px)'},{filter:'grayscale(1) brightness(.55)',transform:'translateX(7px)'},{filter:'grayscale(.8) brightness(.7)',transform:'translateX(-3px)'},{filter:'none',transform:'none'}],700);try{navigator.vibrate?.(180)}catch{}}}
async function tryAwaken(i,o){if(o.dataset.busy||!canAw(i))return;o.dataset.busy=1;kyuiin();const ok=awakenOnce(i)==='ok';upDone();await charging_(o.querySelector('.dbox'));if(!o.isConnected)return;redetail(i);upResult(ok,'覚醒！ ◆'+aw[i])}
async function tryGod(i,o){if(o.dataset.busy||!canGod(i))return;o.dataset.busy=1;kyuiin();const ok=godOnce(i)==='ok';upDone();await charging_(o.querySelector('.dbox'));if(!o.isConnected)return;redetail(i);if(ok){flash('#fff',.7,700);shake(16)}upResult(ok,'神化！ ✦'+godOf(i))}
'''
s=s[:a]+new+s[b:]
rep("同じカード${gn}枚で神化（必ず成功）　力 ${cpow(i)} → ${cpow(i)+GODUP}","同じカード${gn}枚で神化　力 ${cpow(i)} → ${cpow(i)+GODUP}<br><strong class=\"rate\">成功率 ${godRate(i)}%</strong>（失敗すると使ったカードはなくなります）")
rep("同じカード${need}枚で覚醒（必ず成功）　力 ${cpow(i)} → ${cpow(i)+1}","同じカード${need}枚で覚醒　力 ${cpow(i)} → ${cpow(i)+1}<br><strong class=\"rate\">成功率 ${awRate(i)}%</strong>（失敗すると使ったカードはなくなります）")
rep("<small>覚醒できる ${aws.length}種類</small>","<small>覚醒できる ${aws.length}種類（確率で失敗・カードは消費）</small>")
rep("if(k==='allaw'){let n=0;for(const i of aws)while(awakenOnce(i))n++;if(n)se('lvup',1.4);upDone();return shopOpen(n+'回 覚醒した！')}",
    "if(k==='allaw'){let n=0,f=0;for(const i of aws)for(let r;(r=awakenOnce(i));)r==='ok'?n++:f++;if(n)se('lvup',1.4);upDone();return shopOpen('覚醒 成功'+n+'回・失敗'+f+'回')}")
rep("table(['合成の種類（別々に合成）','成功率の倍率'],","table(['覚醒の段階',...AWRATE.map((v,k)=>'◆'+(k+1)).slice(0,5)],[['成功率',...AWRATE.slice(0,5).map(v=>v+'%')]])\n  +table(['覚醒の段階',...[6,7,8,9,10].map(k=>'◆'+k)],[['成功率',...AWRATE.slice(5).map(v=>v+'%')]])\n  +table(['神化の段階',...GODRATE.map((v,k)=>'✦'+(k+1))],[['成功率',...GODRATE.map(v=>v+'%')]])\n  +table(['合成の種類（別々に合成）','成功率の倍率'],")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 覚醒と神化は確率制: AWRATE=[80,70,60,50,45,40,35,30,25,20], GODRATE=[40,30,20,15,10]。失敗はカード消費のみ(段階は下がらない)。友達/キラの補正やお守りは掛からない\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
