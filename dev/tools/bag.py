p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("const POUCH=[['potion','キズぐすり',[500,1000,2000]],['power','ちからの実',[800,2000]],['revive','げんきのかけら',[3000]]];",
"""// 持ち込み道具は使うとなくなる。[キー, 名前, 1個の値段, 1戦で追加で持ち込める数]
const POUCH=[['potion','キズぐすり',100,3],['power','ちからの実',150,2],['revive','げんきのかけら',300,1]],BAG_MAX=99;
const bagCarry=()=>Object.fromEntries(POUCH.map(([k,,,cap])=>[k,Math.min(cap,stats.bag?.[k]||0)]));
const bagStart=c=>({potion:2+c.potion,revive:1+c.revive,power:1+c.power});
// 無料分から先に使い、持ち込んだ分を使った時だけ手持ちが減る
function bagUse(b,k){if(!b.paid?.[k]||b.items.me[k]>=b.paid[k])return;b.paid[k]--;stats.bag={...stats.bag,[k]:Math.max(0,(stats.bag?.[k]||0)-1)};saveStats()}
// 以前の「ずっと有効」の持ち込み+は、払ったptをそのまま返して終了
if(!stats.bagV2){const old={potion:[500,1000,2000],power:[800,2000],revive:[3000]};let v=0;for(const k in old)v+=old[k].slice(0,stats.bag?.[k]||0).reduce((a,x)=>a+x,0);stats.pt+=v;stats.bag={};stats.bagV2=1;if(v)stats.bagBack=v;saveStats()}""")
rep(" <h4>バトル道具の持ち込み数（NPC戦・オンライン）</h4>${POUCH.map(([k,name,cost])=>{const n=bag[k]||0,price=cost[n];return item('b'+k,name+' +1',`追加 ${n}/${cost.length}（ずっと有効）`,price||0,price?'':'最大')}).join('')}",
" <h4>バトル道具（使うとなくなる）</h4>${stats.bagBack?`<p class=\"snote\">持ち込み道具は消費式になりました。以前の購入分 ${stats.bagBack}pt はお返ししました。</p>`:''}${POUCH.map(([k,name,price,cap])=>{const n=bag[k]||0,full=n>=BAG_MAX;return item('b'+k,name+' ×1',`手持ち ${n}個・1戦で+${cap}個まで持ち込み`,full?0:price,full?'最大':'')}).join('')}")
rep("   const q=POUCH.find(x=>'b'+x[0]===k),n=bag[q[0]]||0,price=q[2][n];if(!price||stats.pt<price)return;stats.pt-=price;stats.bag={...bag,[q[0]]:n+1};ding();upDone();shopOpen(q[1]+'の持ち込みが増えた')})};",
"   const q=POUCH.find(x=>'b'+x[0]===k),n=bag[q[0]]||0,price=q[2];if(n>=BAG_MAX||stats.pt<price)return;stats.pt-=price;stats.bag={...bag,[q[0]]:n+1};ding();upDone();shopOpen(q[1]+'を手に入れた（手持ち '+(n+1)+'個）')})};")
# NPC戦
rep("  items:{me:{potion:2+(stats.bag?.potion||0),revive:1+(stats.bag?.revive||0),power:1+(stats.bag?.power||0)},foe:",
    "  paid:bagCarry(),items:{me:bagStart(bagCarry()),foe:")
# タワー（持ち込んだ分も挑戦中は持ち越し）
rep("n.begin=(pick,f)=>{const bag=stats.bag||{};tw().run={floor:1,team:pick,hp:[1,1,1],items:{potion:2+(bag.potion||0),revive:1+(bag.revive||0),power:1+(bag.power||0)},",
    "n.begin=(pick,f)=>{const carry=bagCarry();tw().run={floor:1,team:pick,hp:[1,1,1],paid:carry,items:bagStart(carry),")
rep(" b.items.me={...run.items};if(run.gauge)",""" b.items.me={...run.items};b.paid={...run.paid};for(const k in b.paid){const lack=b.paid[k]-(stats.bag?.[k]||0);if(lack>0){b.paid[k]-=lack;b.items.me[k]=Math.max(0,b.items.me[k]-lack)}}if(run.gauge)""")
rep("run.items={...b.items.me};run.earned+=b.n.win;","run.items={...b.items.me};run.paid={...b.paid};run.earned+=b.n.win;")
# オンライン（通信の形は同じ）
rep("// ショップで買った道具の持ち込み+は、オンラインでも有効。","// ショップで買った道具は、オンラインにも持ち込める（使った分だけ減る）。")
rep("const bagData=()=>({potion:stats.bag?.potion||0,power:stats.bag?.power||0,revive:stats.bag?.revive||0});","const bagData=()=>bagCarry();")
rep("items:{me:bagItems(mine.bag),foe:bagItems(other.bag)},turn:0,busy:true};",
    "items:{me:bagItems(mine.bag),foe:bagItems(other.bag)},paid:{potion:num(mine.bag?.potion,0,3,0),revive:num(mine.bag?.revive,0,1,0),power:num(mine.bag?.power,0,2,0)},turn:0,busy:true};")
# 使った時
rep("const it=ITEMS[a.k];b.items[s][a.k]--;if(s==='me')count('item');","const it=ITEMS[a.k];b.items[s][a.k]--;if(s==='me'){bagUse(b,a.k);count('item')}")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: 道具の持ち込みは消費式。POUCH=[キー,名前,単価(100/150/300=仮),1戦の追加上限3/2/1]、stats.bag=手持ち、bagUse()は無料分を先に使う。旧永久分はpt全額返却(stats.bagV2)。オンラインの通信形式・Firebaseルールは変更なし\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read().rstrip('\n')+"\nバトル道具はptショップで買う消費アイテムです（使うとなくなります。無料分が先に使われます）。\n";open(h,'w',encoding='utf-8').write(t)
