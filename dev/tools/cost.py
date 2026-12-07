p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
rep("function cpow(i){return C[i][3]&&C[i][3]+(lv[i]||0)*LVUP+(aw[i]||0)}",
"""function cpow(i){return C[i][3]&&C[i][3]+(lv[i]||0)*LVUP+(aw[i]||0)}
// ── コスト制: コストは合成前の元の力で決まる(1〜10)。6枚の合計が上限まで ──
const COST_MAX=40,COST_STEP=[20,30,40,60,80,90,97,100,110];// 力がこの値以上になるごとに +1
const cost=i=>1+COST_STEP.filter(v=>(C[i]?.[3]||0)>=v).length,teamCost=ids=>ids.reduce((a,i)=>a+cost(i),0);
// 持っている安い6枚でも上限を超える人は、その合計までは使える(誰も出られなくならないように)
const costLimit=()=>Math.max(COST_MAX,teamCost(Object.keys(own).map(Number).filter(i=>C[i]).sort((a,b)=>cost(a)-cost(b)).slice(0,TEAM)));
// 上限内で点数の合計がいちばん高い6枚
function bestTeam(ids,score,max=costLimit()){const best=Array.from({length:TEAM+1},()=>Array(max+1));best[0][0]={v:0,t:[]};
 for(const i of ids){const c=cost(i),v=score(i);for(let n=TEAM-1;n>=0;n--)for(let w=max-c;w>=0;w--){const a=best[n][w];if(a&&!(best[n+1][w+c]?.v>=a.v+v))best[n+1][w+c]={v:a.v+v,t:[...a.t,i]}}}
 const top=best[TEAM].filter(Boolean).sort((a,b)=>b.v-a.v)[0];return top?top.t.sort((a,b)=>score(b)-score(a)):[]}""")
# カード表示と詳細
rep("""d.innerHTML=`<b>${r}</b>${lv[i]?`<small class="lv">""","""d.innerHTML=`<small class="cost">${cost(i)}</small><b>${r}</b>${lv[i]?`<small class="lv">""")
rep("<div><dt>力</dt><dd>${cpow(i)}</dd></div><div><dt>所持</dt>","<div><dt>力</dt><dd>${cpow(i)}</dd></div><div><dt>コスト</dt><dd>${cost(i)}</dd></div><div><dt>所持</dt>")
# 編成画面
rep("const toggle=i=>{const k=pick.indexOf(i);if(k>=0)pick.splice(k,1);else if(pick.length<TEAM)pick.push(i);else return;se('bsel',1.4);update()};",
    "const limit=costLimit(),meter=el('div','bcost');\n const toggle=i=>{const k=pick.indexOf(i);if(k>=0)pick.splice(k,1);else if(pick.length>=TEAM)return;else if(teamCost(pick)+cost(i)>limit){meter.animate([-8,8,-5,5,0].map(x=>({transform:`translateX(${x}px)`})),300);return}else pick.push(i);se('bsel',1.4);update()};")
rep("d.innerHTML=i===undefined?`<span>${nm}</span><b>＋</b>`:`<span>${nm}</span><div class=\"th\">","d.innerHTML=i===undefined?`<span>${nm}</span><b>＋</b>`:`<small class=\"cost\">${cost(i)}</small><span>${nm}</span><div class=\"th\">")
rep("for(const d of grid.children){const i=+d.dataset.i,k=pick.indexOf(i);d.classList.toggle('picked',k>=0);",
    "const used=teamCost(pick);meter.innerHTML=`<span>コスト <b>${used}</b> / ${limit}</span><i><i style=\"width:${Math.min(100,used/limit*100)}%\"></i></i>`;\n  for(const d of grid.children){const i=+d.dataset.i,k=pick.indexOf(i);d.classList.toggle('picked',k>=0);d.classList.toggle('overcost',k<0&&pick.length<TEAM&&used+cost(i)>limit);")
rep("start.disabled=pick.length!==TEAM;","start.disabled=pick.length!==TEAM||used>limit;")
rep("pick.splice(0,TEAM,...ids.slice().sort((a,b)=>score(b)-score(a)).slice(0,TEAM));update()};","pick.splice(0,TEAM,...bestTeam(ids,score,limit));update()};")
rep("bShow(head,slots,chips,grid,bar);update();scrollTo(0,0)}","bShow(head,meter,slots,chips,grid,bar);update();scrollTo(0,0)}")
# 古いタワー挑戦の補充もコストの安い順を考慮
rep("const NETV='b6-'+C.length;","const NETV='b6c-'+C.length;")
rep("<small>最初に選んだ6枚で挑戦。",f"<small>最初に選んだ6枚(コスト上限内)で挑戦。")
css=""".c>.cost,.bslot>.cost{position:absolute;left:3px;top:3px;z-index:5;min-width:19px;height:19px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#8ff0ff,#1673c9 60%,#08305c);border:1.5px solid #fff;color:#fff;font:900 .68rem/17px system-ui,sans-serif;text-align:center;text-shadow:0 1px 2px #000;box-shadow:0 2px 4px #0008}.c:has(>.cost),.bslot:has(>.cost){position:relative}#big>.cost,#big .half>.cost{left:9px;top:9px;min-width:34px;height:34px;font-size:1.15rem;line-height:31px}#big .half>.cost{position:absolute}
.bcost{padding:7px 12px;margin:6px 0;border-radius:12px;background:#0d2a4acc;border:1px solid #4ab8ff;font-weight:900;font-size:.85rem;text-align:center}.bcost b{font-size:1.2rem;color:#8ff0ff}.bcost>i{display:block;height:7px;margin-top:4px;border-radius:4px;background:#0008;overflow:hidden}.bcost>i>i{display:block;height:100%;background:linear-gradient(90deg,#35d6ff,#b8ff6a);transition:width .2s}.bdeck .c.overcost{opacity:.35;filter:grayscale(.7)}
"""
i=s.index('.omen{position:fixed');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- コスト制: cost(i)は元の力から1〜10(COST_STEP)、上限COST_MAX=40(安い6枚が超える人はその合計)。味方の編成のみ制限(NPCは制限なし)。bestTeamでおまかせ。進行中のタワーは対象外。NETV='b6c-'\\n\\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
