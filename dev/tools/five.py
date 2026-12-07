p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("// ── NPCバトル：集めたカード3枚のチームでコマンドバトル ──","// ── NPCバトル：集めたカード5枚のチームでコマンドバトル ──\nconst TEAM=5,SLOTN=['先頭','2番手','3番手','4番手','5番手'];")
rep("while(foes.length<3){const i=pool[rnd(pool.length)]","while(foes.length<TEAM){const i=pool[rnd(pool.length)]")
rep("function npcTeam(n){if(!n.boss)return pickCards(n.pool,n.el,3);const b=pickCards(n.boss.pool,n.el,1);return[...pickCards(n.pool,n.el,2,b),b[0]]}",
    "function npcTeam(n){const face=n.mode==='story'?[n.face]:[];if(!n.boss)return pickCards(n.pool,n.el,TEAM,face);const b=pickCards(n.boss.pool,n.el,1,face);return[...pickCards(n.pool,n.el,TEAM-1,[...b,...face]),b[0]]}")
rep("b.disabled=kinds<3||!!locked;return b}","b.disabled=kinds<TEAM||!!locked;return b}")
rep("total=(w.w||0)+(w.l||0),no=kinds<3;","total=(w.w||0)+(w.l||0),no=kinds<TEAM;")
rep("<small>3体のチームで戦うコマンドバトル</small>","<small>5体のチームで戦うコマンドバトル</small>")
rep("バトルにはカードが3種類必要です","バトルにはカードが5種類必要です")
rep("ready=!!m.name&&kinds>=3;","ready=!!m.name&&kinds>=TEAM;")
rep("kinds<3?'カードが3種類必要です':''","kinds<TEAM?'カードが5種類必要です':''")
rep("else if(pick.length<3)pick.push(i);else return;se('bsel',1.4)","else if(pick.length<TEAM)pick.push(i);else return;se('bsel',1.4)")
rep("slots.replaceChildren(...[0,1,2].map(k=>{","slots.replaceChildren(...SLOTN.map((nm,k)=>{")
rep("<span>${['先頭','2番手','3番手'][k]}</span>","<span>${nm}</span>",2)
rep("start.disabled=pick.length!==3;start.textContent=pick.length===3?'勝負！':`あと${3-pick.length}枚`};",
    "start.disabled=pick.length!==TEAM;start.textContent=pick.length===TEAM?'勝負！':`あと${TEAM-pick.length}枚`};")
rep("pick.splice(0,3,...ids.slice().sort((a,b)=>score(b)-score(a)).slice(0,3));","pick.splice(0,TEAM,...ids.slice().sort((a,b)=>score(b)-score(a)).slice(0,TEAM));")
rep("const f=bt.team.foe[2],x=n.boss;","const f=bt.team.foe[TEAM-1],x=n.boss;")
rep("if(n.mode==='story'){const k=n.boss?2:0,","if(n.mode==='story'){const k=n.boss?TEAM-1:0,")
rep("最初に選んだ3枚で挑戦","最初に選んだ5枚で挑戦")
rep("tw().run={floor:1,team:pick,hp:[1,1,1],","tw().run={floor:1,team:pick,hp:Array(TEAM).fill(1),")
# 3人で挑戦中のタワーは、強いカードを2枚足して続きから
rep("const tw=()=>stats.tower||={best:0,run:null};",
"""const tw=()=>stats.tower||={best:0,run:null};
function towerGrow(){const run=tw().run;if(!run||run.team.length>=TEAM)return;const add=Object.keys(own).map(Number).filter(i=>C[i]&&!run.team.includes(i)).sort((a,b)=>cpow(b)-cpow(a)).slice(0,TEAM-run.team.length);
 if(run.team.length+add.length<TEAM)tw().run=null;else{run.team.push(...add);run.hp.push(...add.map(()=>1));run.foes=null}saveStats()}""")
rep("function towerFight(){const run=tw().run;","function towerFight(){towerGrow();const run=tw().run;")
rep("function bTower(){netLeave();bt=null;const t=tw(),","function bTower(){netLeave();bt=null;towerGrow();const t=tw(),")
# オンライン
rep("const NETV='b3-'+C.length;","const NETV='b5-'+C.length;")
rep(".slice(0,3).map(([i,pw])=>",".slice(0,TEAM).map(([i,pw])=>")
rep("if(a.length!==3)throw new Error('team');","if(a.length!==TEAM)throw new Error('team');")
# 交代は2列
rep("d.disabled=now||f.hp<=0;return d}),!forced&&bBack())}","d.disabled=now||f.hp<=0;return d}),!forced&&bBack());b.panel.classList.add('squad')}")
# 見た目
rep(".bslots{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}",".bslots{display:grid;grid-template-columns:repeat(5,1fr);gap:5px}")
rep(".vsc{display:block;width:84px;height:122px;",".vsc{display:block;flex:0 1 66px;min-width:0;height:100px;")
i=s.index("</style>");s=s[:i]+("""#battle .bslots .bslot{padding:3px 1px}
.bfoe .party{gap:4px}.bfoe .party>span{min-width:0}.bfoe .party .echip{padding:0 3px;font-size:.58rem}
.tteam{gap:4px}.tteam>span{padding:3px}.tteam .th{height:56px}
.bpanel.list.squad{grid-template-columns:1fr 1fr}#battle .squad .cmd.row{gap:4px;padding-left:5px;padding-right:5px;min-width:0}.squad .cmd .ri small{font-size:.55rem;white-space:nowrap}.squad .cmd em{font-size:.58rem}
""")+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: バトルは5体対5体(const TEAM)。必要カード5種類、NETV='b5-'+C.length(Firebaseルール変更なし)。3体で挑戦中のタワーはtowerGrow()で2枚自動追加。ランキング戦力と戦力称号は上位3枚のまま\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read().replace('3体のチーム','5体のチーム').replace('3枚のチーム','5枚のチーム').replace('3体チーム','5体チーム');open(h,'w',encoding='utf-8').write(t)
