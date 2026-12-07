p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("['なるとダンス','85','LR',102],\n];","['なるとダンス','85','LR',102],\n['瑠紀','62','LR',102],\n];")
rep("const SECRET=C.findIndex(c=>c[2]==='SECRET'),secretRoll=()=>Math.random()<SECRET_RATE;",
"""const SECRET=C.findIndex(c=>c[2]==='SECRET'),secretRoll=()=>Math.random()<SECRET_RATE;
// 瑠紀の昇格: N の瑠紀を1万枚持つと LR に昇格。昇格した人は以後ずっと、排出も LR の瑠紀になる
const RUKI=C.findIndex(c=>c[0]==='瑠紀'&&c[2]==='N'),RUKIL=C.findIndex(c=>c[0]==='瑠紀'&&c[2]==='LR'),RUKI_NEED=10000;
const inPool=i=>i!==(stats.ruki?RUKI:RUKIL),poolOf=r=>C.map((c,i)=>i).filter(i=>C[i][2]===r&&inPool(i));""")
# 抽選
rep(""" const q=C.map((c,i)=>i).filter(i=>C[i][2]===r);return q[rnd(q.length)]}
// ── 実績 ──""",""" const q=poolOf(r);return q[rnd(q.length)]}
// ── 実績 ──""")
rep("const q=C.map((c,i)=>i).filter(i=>C[i][2]===r);stats.pt-=price;stats.pack='normal';","const q=poolOf(r);stats.pt-=price;stats.pack='normal';")
i=s.index("function drawPack(key,min=0){");j=s.index("let q=C.map((c,i)=>i).filter(i=>C[i][2]===r);",i);assert j-i<600
s=s[:j]+"let q=poolOf(r);"+s[j+len("let q=C.map((c,i)=>i).filter(i=>C[i][2]===r);"):]
# NPC の相手に、まだ見ぬ瑠紀は出さない
rep("const pool=C.map((c,i)=>i).filter(i=>n.pool.includes(C[i][2])),foes=[];","const pool=C.map((c,i)=>i).filter(i=>n.pool.includes(C[i][2])&&(i!==RUKIL||stats.ruki)),foes=[];")
rep("const all_=C.map((c,i)=>i).filter(i=>pool.includes(C[i][2])&&!skip.includes(i)),","const all_=C.map((c,i)=>i).filter(i=>pool.includes(C[i][2])&&!skip.includes(i)&&(i!==RUKIL||stats.ruki)),")
# 交換所と提供割合
rep("${ids_(i=>C[i][2]===hubRank).map(","${poolOf(hubRank).map(")
rep("count=r=>C.filter(c=>c[2]===r).length;","count=r=>poolOf(r).length;")
rep("keys.flatMap(r=>C.filter(c=>c[2]===r).map(c=>[tag(r),c[0],pct(R[r][1]/count(r))])))","keys.flatMap(r=>poolOf(r).map(i=>[tag(r),C[i][0],pct(R[r][1]/count(r))])))")
# 集める系の実績・セットには数えない（手に入れにくすぎるため）
rep("const have=r=>Object.keys(own).filter(i=>C[i]&&C[i][2]===r).length,all=r=>C.filter(c=>c[2]===r).length;",
    "const have=r=>Object.keys(own).filter(i=>C[i]&&+i!==RUKIL&&C[i][2]===r).length,all=r=>C.filter((c,i)=>c[2]===r&&i!==RUKIL).length;")
rep("const kinds=()=>Object.keys(own).filter(i=>+i!==SECRET).length;","const kinds=()=>Object.keys(own).filter(i=>+i!==SECRET&&+i!==RUKIL).length;")
rep("kinds,C.length-1],","kinds,C.length-2],")
rep("const ids_=f=>C.map((c,i)=>i).filter(f);","const ids_=f=>C.map((c,i)=>i).filter(i=>i!==RUKIL&&f(i));")
rep("const bookN=()=>C.length-(own[SECRET]?0:1);","const bookN=()=>C.length-(own[SECRET]?0:1)-(own[RUKIL]?0:1);")
rep("elemOf=i=>ELK[(i*7+3)%5]","elemOf=i=>ELK[((i===RUKIL?RUKI:i)*7+3)%5]")
# 一括交換で瑠紀を減らさない
rep("const canSell=i=>(maxed(i)||!C[i][3])&&spareOf(i)>0;","const canSell=i=>(maxed(i)||!C[i][3])&&spareOf(i)>0;")
rep("sells=C.map((c,i)=>i).filter(i=>canSell(i)&&","sells=C.map((c,i)=>i).filter(i=>canSell(i)&&(i!==RUKI||stats.ruki)&&")
# 詳細画面
rep("<button class=\"dshare\">📤 画像付きで𝕏に共有</button>${mergeBox(i)}","<button class=\"dshare\">📤 画像付きで𝕏に共有</button>${rukiBox(i)}${mergeBox(i)}")
rep("function showDetail(i){","""function rukiBox(i){if(i!==RUKI)return'';if(stats.ruki)return'<div class="ruki"><b>👑 LRに昇格済み</b><small>これからは LR の瑠紀が出ます</small></div>';
 const n=own[i]||0,ok=n>=RUKI_NEED;return `<div class="ruki"><b>👑 LR昇格</b><small>瑠紀を${RUKI_NEED.toLocaleString('ja-JP')}枚持つと昇格できる（${Math.min(n,RUKI_NEED).toLocaleString('ja-JP')} / ${RUKI_NEED.toLocaleString('ja-JP')}）</small><i><i style="width:${Math.min(100,n/RUKI_NEED*100)}%"></i></i><button type="button" onclick="rukiPromote()"${ok?'':' disabled'}>${ok?'LRに昇格する！':'あと'+(RUKI_NEED-n).toLocaleString('ja-JP')+'枚'}</button></div>`}
function rukiPromote(){if(stats.ruki||(own[RUKI]||0)<RUKI_NEED)return;stats.ruki=1;own[RUKIL]=own[RUKIL]||1;
 // 先に決まっていた次のカードの中の N の瑠紀は、別の N に引き直す
 const swap=q=>(q||[]).map(i=>{if(i!==RUKI)return i;const n=poolOf('N');return n[rnd(n.length)]});stats.queue=swap(stats.queue);for(const k in stats.pq||{})stats.pq[k]=swap(stats.pq[k]);
 upDone();achievements();book();showDetail(RUKIL);se('lvup',1.4);flash(R.LR[0],.7,700);shake(18)}
function showDetail(i){""")
rep("</style>",""".ruki{margin:10px 0;padding:10px;border-radius:12px;border:2px solid #ffd700;background:#ffd70018;text-align:center}.ruki b{display:block;color:#ffd700}.ruki small{display:block;font-size:.7rem;margin:3px 0}.ruki>i{display:block;height:7px;border-radius:5px;background:#0008;overflow:hidden}.ruki>i>i{display:block;height:100%;background:#ffd700}.ruki button{width:100%;margin-top:8px;padding:10px;border:0;border-radius:10px;background:#ffd700;color:#251a00;font:inherit;font-weight:900}.ruki button:disabled{opacity:.45}
</style>""",2) if False else None
k=s.index("</style>");s=s[:k]+""".ruki{margin:10px 0;padding:10px;border-radius:12px;border:2px solid #ffd700;background:#ffd70018;text-align:center}.ruki b{display:block;color:#ffd700}.ruki small{display:block;font-size:.7rem;margin:3px 0}.ruki>i{display:block;height:7px;border-radius:5px;background:#0008;overflow:hidden}.ruki>i>i{display:block;height:100%;background:#ffd700}.ruki button{width:100%;margin-top:8px;padding:10px;border:0;border-radius:10px;background:#ffd700;color:#251a00;font:inherit;font-weight:900}.ruki button:disabled{opacity:.45}
"""+s[k:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: 瑠紀(N)を所持1万枚(RUKI_NEED)でLR昇格(stats.ruki)。LR版はC末尾(index85,力102=仮)。排出は inPool/poolOf で片方だけ。図鑑は未昇格だと「？」。LR版は種類数系の実績・セットに数えない。昇格で枚数は消費しない。一括交換は未昇格の瑠紀を除外\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
