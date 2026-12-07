p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:60],s.count(a));s=s.replace(a,b)
rep("const RATE=[90,75,60,45,30];","const RATE=[90,75,60,45,30,25,20,15,12,10];")
rep("LVMAX=5,LVUP=2;","LVMAX=10,LVUP=2;")
rep("vlv=(i,k)=>Math.min(5,k?","vlv=(i,k)=>Math.min(LVMAX,k?")
rep("let own={},lv={},used={},aw={};// aw=覚醒(★5の後)","let own={},lv={},used={},aw={};// aw=覚醒(★10の後)。その上の神化は stats.god")
rep("// ── 完凸(★5)した後の重複","// ── 完凸(★10)した後の重複")
rep("g=>`${g}枚を★5にする`","g=>`${g}枚を★10にする`")
rep("function cpow(i){return C[i][3]&&C[i][3]+topLv(i)*LVUP+(aw[i]||0)}",
    "// 神化: 覚醒◆10の上の段階。✦1つで力+2、最大✦5\nconst GODMAX=5,GODUP=2,GODCOST=3,godOf=i=>Math.min(GODMAX,stats?.god?.[i]||0),godTag=i=>godOf(i)?' ✦'+godOf(i):'';\nfunction cpow(i){return C[i][3]&&C[i][3]+topLv(i)*LVUP+(aw[i]||0)+godOf(i)*GODUP}")
rep("const up=C[i][3]+Math.max(topLv(i),l+1)*LVUP+(aw[i]||0),","const up=C[i][3]+Math.max(topLv(i),l+1)*LVUP+(aw[i]||0)+godOf(i)*GODUP,")
n=s.count("${aw[i]?' ◆'+aw[i]:''}");s=s.replace("${aw[i]?' ◆'+aw[i]:''}","${aw[i]?' ◆'+aw[i]:''}${godTag(i)}");print('tags',n)
rep("+(aw[i]?' ◆'+aw[i]:''),540,","+(aw[i]?' ◆'+aw[i]:'')+godTag(i),540,")
rep("(!k&&aw[i]?' ◆'+aw[i]:'')","(!k&&aw[i]?' ◆'+aw[i]:'')+(!k?godTag(i):'')")
rep("if(awTier(i))d.classList.add('aw'+awTier(i));","if(awTier(i))d.classList.add('aw'+awTier(i));if(godOf(i))d.classList.add('god');")
rep("if(!k&&canAw(i))d.classList.add('canaw')}","if(!k&&canAw(i))d.classList.add('canaw');if(!k&&canGod(i))d.classList.add('canaw','cangod')}")
rep("const canUp=i=>canMerge(i)||canMergeV(i,1)||canMergeV(i,2)||canAw(i);",
    "const canGod=i=>C[i][3]>0&&maxed(i)&&(aw[i]||0)>=AWMAX&&godOf(i)<GODMAX&&spareOf(i)>=NEED[C[i][2]]*GODCOST;\nfunction godOnce(i){if(!canGod(i))return false;const n=NEED[C[i][2]]*GODCOST;used[i]=spent(i)+n;own[i]-=n;stats.god={...stats.god,[i]:godOf(i)+1};saveStats();return true}\nconst canUp=i=>canMerge(i)||canMergeV(i,1)||canMergeV(i,2)||canAw(i)||canGod(i);")
rep("(k?canMergeV(i,k):canMerge(i)||canAw(i))?'　<em>合成OK</em>'","(k?canMergeV(i,k):canMerge(i)||canAw(i)||canGod(i))?'　<em>合成OK</em>'")
rep("if(k?canMergeV(i,k):canMerge(i)||canAw(i))d.classList.add('canup')","if(k?canMergeV(i,k):canMerge(i)||canAw(i)||canGod(i))d.classList.add('canup')")
# 完凸後の欄
a=s.index("const up=!C[i][3]?'':a>=AWMAX?");b=s.index('\n',a)
new="""const g=godOf(i),gn=need*GODCOST,up=!C[i][3]?'':a>=AWMAX?`<div class="godbox"><b>✦ 神化 ${g} / ${GODMAX}</b>${g>=GODMAX?'<small>神化も最大です！これ以上ない最強の姿！</small>':`<small>同じカード${gn}枚で神化（必ず成功）　力 ${cpow(i)} → ${cpow(i)+GODUP}</small><button class="dgod"${canGod(i)?'':' disabled'}>${canGod(i)?`✦ ${gn}枚使って神化する`:`あと${gn-sp}枚で神化できる`}</button>`}</div>`:`<small>同じカード${need}枚で覚醒（必ず成功）　力 ${cpow(i)} → ${cpow(i)+1}<br>◆1で金の枠、◆5で水色、◆${AWMAX}で虹色の枠<br>◆${AWMAX}になると、その上の「✦神化」が解放</small><button class="daw"${canAw(i)?'':' disabled'}>${canAw(i)?`◆ ${need}枚使って覚醒する`:`あと${need-sp}枚で覚醒できる`}</button>`;"""
s=s[:a]+new+s[b:]
rep("if(ev.target.closest('.daw'))tryAwaken(i,o);","if(ev.target.closest('.daw'))tryAwaken(i,o);\n  if(ev.target.closest('.dgod'))tryGod(i,o);")
rep("function buyCopy(i){","async function tryGod(i,o){if(o.dataset.busy||!canGod(i))return;o.dataset.busy=1;kyuiin();godOnce(i);upDone();await charging_(o.querySelector('.dbox'));if(!o.isConnected)return;redetail(i);\n const n=document.getElementById('detail'),w=el('div','mres ok','神化！ ✦'+godOf(i));n.append(w);flash('#fff',.7,700);shake(16);w.animate([{transform:'translate(-50%,-50%) scale(2.6)',opacity:0},{transform:'translate(-50%,-50%) scale(1)',opacity:1,offset:.15},{transform:'translate(-50%,-50%) scale(1)',opacity:1,offset:.8},{transform:'translate(-50%,-80%) scale(.95)',opacity:0}],{duration:1900,fill:'forwards'}).onfinish=()=>w.remove();mergeWin(n.querySelector('.dbox'))}\nfunction buyCopy(i){")
rep("(!C[i][3]||(aw[i]||0)>=AWMAX)),gain=","(!C[i][3]||(aw[i]||0)>=AWMAX&&godOf(i)>=GODMAX)),gain=")
rep("num(pw,0,C[i][3]+LVMAX*LVUP+AWMAX)","num(pw,0,C[i][3]+LVMAX*LVUP+AWMAX+GODMAX*GODUP)")
rep("'b6c-'+C.length","'b6d-'+C.length")
css='''<style id="god">
.c.god{outline:4px solid #fff8d8;outline-offset:1px;box-shadow:0 0 0 7px #d9a52e,0 0 22px 8px #fff3b0aa!important;animation:godg 1.8s ease-in-out infinite!important}
@keyframes godg{50%{outline-color:#ffd23d;filter:brightness(1.18)}}
html.lite .c.god{animation:none!important}
.c>.lv,.c>b>.lv{font-size:.62rem;letter-spacing:-.03em}
#book .c.canup.cangod::after{content:'✦ 神化OK';background:#fff3b0}
#detail .godbox{margin:6px 0;padding:8px;border-radius:12px;border:1.5px solid #ffe9a0;background:linear-gradient(160deg,#5a420c88,#1d153f);box-shadow:0 0 14px #ffd23d55}#detail .godbox>b{display:block;color:#fff3b0;letter-spacing:.1em}
#detail .godbox button{width:100%;margin-top:6px;padding:11px;border:0;border-radius:99px;background:linear-gradient(90deg,#ffd23d,#fff6c8,#ffd23d);color:#251a00;font-weight:900;font-size:.95rem}#detail .godbox button:disabled{background:#ffffff22;color:#fff9}
</style>
'''
i=s.rindex('</body>') if '</body>' in s else len(s);s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 完凸は★10(LVMAX=10, RATE=[90,75,60,45,30,25,20,15,12,10])。覚醒◆10の上に神化✦5(stats.god, GODCOST=NEED×3, 力+2ずつ)。NETV='b6d-'\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
