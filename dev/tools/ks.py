import base64,io
from PIL import Image, ImageOps
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:60],s.count(a));s=s.replace(a,b)
# 1) 図鑑一覧: 消失点をカード1枚ごとにする(長い一覧の端でひしゃげていた)
rep("#book:not([hidden]){perspective:900px}#book .c{transform:rotateX(5deg);transform-origin:50% 100%;filter:drop-shadow(0 9px 7px #000a)}#book .c:nth-child(3n+1){transform:rotateX(5deg) rotateY(9deg)}#book .c:nth-child(3n){transform:rotateX(5deg) rotateY(-9deg)}",
    "#book .c{transform:perspective(900px) rotateX(5deg);transform-origin:50% 100%;filter:drop-shadow(0 9px 7px #000a)}#book .c:nth-child(3n+1){transform:perspective(900px) rotateX(5deg) rotateY(9deg)}#book .c:nth-child(3n){transform:perspective(900px) rotateX(5deg) rotateY(-9deg)}")
# 2) 合成をふつう/キラ/キラキラで別々にする
rep("rateOf=i=>+(RATE[lv[i]||0]/(FRIEND[C[i][1]]?FRIEND_HARD:1)*KIRA_HARD[kiraTier(i)]).toFixed(1);",
    "rateOf=(i,k=0)=>+(RATE[vlv(i,k)]/(FRIEND[C[i][1]]?FRIEND_HARD:1)*KIRA_HARD[k]).toFixed(1);\n// 合成は ふつう(k=0)・キラ(1)・キラキラ(2) で別々。枚数も★もそれぞれ。力は一番高い★で決まる。ふつうの★は lv、キラ側の★は stats.klv\nconst varN=(i,k)=>{const o=own[i]||0,all=stats.kira?.[i]||0,two=Math.min(stats.kira2?.[i]||0,o),one=Math.min(Math.max(0,all-(stats.kira2?.[i]||0)),o-two);return k===2?two:k===1?one:o-two-one},vlv=(i,k)=>Math.min(5,k?stats.klv?.[i]?.[k-1]||0:lv[i]||0),topLv=i=>Math.max(vlv(i,0),vlv(i,1),vlv(i,2));")
rep("function cpow(i){return C[i][3]&&C[i][3]+(lv[i]||0)*LVUP+(aw[i]||0)}","function cpow(i){return C[i][3]&&C[i][3]+topLv(i)*LVUP+(aw[i]||0)}")
rep("ownIds().filter(i=>(lv[i]||0)>=LVMAX).length","ownIds().filter(i=>topLv(i)>=LVMAX).length")
# カードの★表示は一番高い★
rep("${lv[i]?`<small class=\"lv\"> ★${lv[i]}${aw[i]?' ◆'+aw[i]:''}</small>`:''}","${topLv(i)?`<small class=\"lv\"> ★${topLv(i)}${aw[i]?' ◆'+aw[i]:''}</small>`:''}")
rep("<small>力 ${cpow(i)}${lv[i]?'　★'+lv[i]:''}","<small>力 ${cpow(i)}${topLv(i)?'　★'+topLv(i):''}")
rep("<small>${'★'.repeat(lv[i]||0)||'HOSHIKUZU CARD'}</small>","<small>${'★'.repeat(topLv(i))||'HOSHIKUZU CARD'}</small>")
rep("text('力 '+cpow(i)+(lv[i]?'  ★'+lv[i]:'')","text('力 '+cpow(i)+(topLv(i)?'  ★'+topLv(i):'')")
# 詳細の合成欄
a=s.index("function mergeBox(i){");b=s.index("// 合成ボタン: 少し溜めてから結果を出す")
new='''let dk={i:-1,k:0};
const VNAME=['ふつう','✨キラ','🌈キラキラ'],hasKira=i=>varN(i,1)+varN(i,2)>0;
function mergeBox(i){const r=C[i][2];let k=dk.i===i?dk.k:0;if(k&&!varN(i,k))k=0;
 const tabs=hasKira(i)?`<div class="mtabs">${VNAME.map((n,v)=>!v||varN(i,v)?`<button type="button" class="mtab${v===k?' on':''}" data-k="${v}">${n}<small>${varN(i,v)}枚 ★${vlv(i,v)}</small></button>`:'').join('')}</div><small class="mnote">合成は種類ごとに別々です。力は一番高い★で決まります。</small>`:'';
 const l=vlv(i,k),need=NEED[r],spare=vspare(i,k);
 if(!k&&(!C[i][3]||l>=LVMAX))return tabs+maxBox(i);
 if(k&&(!C[i][3]||l>=LVMAX)){const v=SELL[r];return tabs+`<div class="merge max"><b>${VNAME[k]} ${C[i][3]?'★'+LVMAX+' 完凸':''}</b><small>余り ${spare}枚（1枚 ${v}pt に交換できます）</small><div class="sellrow"><button class="dsell" data-n="1"${spare?'':' disabled'}>1枚→${v}pt</button><button class="dsell" data-n="999"${spare?'':' disabled'}>全部→${spare*v}pt</button></div></div>`}
 const up=C[i][3]+Math.max(topLv(i),l+1)*LVUP+(aw[i]||0),ok=canMergeV(i,k);
 return tabs+`<div class="merge"><b>${k?VNAME[k]+'の':''}合成 ★${l} / ${LVMAX}</b><small>同じ${VNAME[k]}カード${need}枚で ★${l+1}　${up>cpow(i)?`力 ${cpow(i)} → ${up}`:'力は変わりません（他の種類の★の方が高い）'}<br><strong class="rate">成功率 ${rateOf(i,k)}%</strong>${FRIEND[C[i][1]]?'（友達カードは低め）':''}${k?`（${k===2?'キラキラ':'キラ'}は×${KIRA_HARD[k]}）`:''}（失敗すると使ったカードはなくなります）${stats.charm>0?`<br><strong>お守り使用で+${CHARM}%（残り${stats.charm}）</strong>`:''}<br>使える重複 ${spare}枚（1枚は残ります）</small><button class="dmerge" data-k="${k}"${ok?'':' disabled'}>${ok?`${need}枚使って合成する`:`あと${need-spare}枚で合成できる`}</button></div>`}
'''
s=s[:a]+new+s[b:]
rep("async function tryMerge(i,o){if(o.dataset.busy||!canMerge(i))return;","async function tryMerge(i,o){const k=+(o.querySelector('.dmerge')?.dataset.k||0);if(o.dataset.busy||!canMergeV(i,k))return;")
rep("kyuiin();const res=merge(i);if(!res)return;","kyuiin();const res=merge(i,k);if(!res)return;")
rep("word.textContent=ok?'成功！ ★'+lv[i]:'失敗…'","word.textContent=ok?'成功！ ★'+vlv(i,k):'失敗…'")
rep("function showDetail(i){const [n,e,r]=C[i],fr=FRIEND[e],o=document.createElement('div');document.getElementById('detail')?.remove();",
    "function showDetail(i){const [n,e,r]=C[i],fr=FRIEND[e],o=document.createElement('div');\n {const inBook=!document.querySelector('[data-view=book]').classList.contains('off');if(!document.getElementById('detail')||dk.i!==i)dk={i,k:inBook?bookKind():0};if(dk.k&&!varN(i,dk.k))dk.k=0}\n document.getElementById('detail')?.remove();")
rep("if(ev.target.closest('.dmerge'))tryMerge(i,o);","const mt=ev.target.closest('.mtab');if(mt&&!o.dataset.busy){dk={i,k:+mt.dataset.k};se('pa',1.1);return redetail(i)}\n  if(ev.target.closest('.dmerge'))tryMerge(i,o);")
rep("twice(sb,'もう一度で交換',()=>{if(sellDup(i,+sb.dataset.n)){","twice(sb,'もう一度で交換',()=>{if(sellDup(i,+sb.dataset.n,dk.k)){")
rep("t=inBook?bookKind():stats.kira2?.[i]?2:stats.kira?.[i]?1:0;if(t)","t=hasKira(i)?dk.k:inBook?bookKind():0;if(t)")
# 合成の処理
a=s.index("// 1回分の合成（画面の更新はしない）");b=s.index("function mergeDone(){")
new='''// 1回分の合成（画面の更新はしない）
// 使った分を減らす。キラ側はキラの枚数も一緒に減らす
function useCopies(i,k,n){if(k){let one=varN(i,1),two=varN(i,2);if(k===2)two-=n;else one-=n;stats.kira={...stats.kira,[i]:one+two};if(stats.kira2?.[i]!==undefined)stats.kira2={...stats.kira2,[i]:two}}own[i]-=n}
function mergeOnce(i,bonus=0,k=0){if(!canMergeV(i,k))return false;
 const need=NEED[C[i][2]],l=vlv(i,k),ok=Math.random()*100<rateOf(i,k)+bonus;used[i]=spent(i)+need;useCopies(i,k,need);
 if(ok){if(k){const a=[...(stats.klv?.[i]||[0,0])];a[k-1]=l+1;stats.klv={...stats.klv,[i]:a}}else lv[i]=l+1}if(k)saveStats();count(ok?'mok':'mfail');return ok?'ok':'fail'}
'''
s=s[:a]+new+s[b:]
rep("function merge(i){const charm=stats.charm>0&&canMerge(i),res=mergeOnce(i,charm?CHARM:0);","function merge(i,k=0){const charm=stats.charm>0&&canMergeV(i,k),res=mergeOnce(i,charm?CHARM:0,k);")
rep("const spareOf=i=>Math.max(0,(own[i]||0)-1),maxed","const vspare=(i,k)=>Math.max(0,varN(i,k)-1),spareOf=i=>vspare(i,0),maxed")
rep("const canUp=i=>canMerge(i)||canAw(i);","const canUp=i=>canMerge(i)||canMergeV(i,1)||canMergeV(i,2)||canAw(i);")
i0=s.index("const canMerge=i=>C[i][3]>0");i1=s.index('\n',i0)
s=s[:i0]+"const canMergeV=(i,k)=>C[i][3]>0&&vlv(i,k)<LVMAX&&vspare(i,k)>=NEED[C[i][2]],canMerge=i=>canMergeV(i,0);// それぞれ1枚は必ず手元に残す"+s[i1:]
rep("function sellDup(i,n){n=Math.min(n,canSell(i)?spareOf(i):0);if(n<=0)return 0;own[i]-=n;","function sellDup(i,n,k=0){const can=k?!C[i][3]||vlv(i,k)>=LVMAX:canSell(i);n=Math.min(n,can?vspare(i,k):0);if(n<=0)return 0;useCopies(i,k,n);")
# 一括合成は開いている図鑑の種類だけ
rep("const mergeable=()=>C.map((c,i)=>i).filter(canMerge)","const mergeable=(k=bookKind())=>C.map((c,i)=>i).filter(i=>canMergeV(i,k))")
rep("function bulkRun(){const list=[];for(const i of mergeable()){const row={i,from:lv[i]||0,ok:0,fail:0,cards:0};","function bulkRun(){const k=bookKind(),list=[];for(const i of mergeable(k)){const row={i,from:vlv(i,k),ok:0,fail:0,cards:0};")
rep("for(let res;(res=mergeOnce(i));){row[res]++;row.cards+=NEED[C[i][2]]}row.to=lv[i]||0;","for(let res;(res=mergeOnce(i,0,k));){row[res]++;row.cards+=NEED[C[i][2]]}row.to=vlv(i,k);")
rep("Math.floor((own[i]-1)/NEED[C[i][2]])","Math.floor(vspare(i,bookKind())/NEED[C[i][2]])")
rep("成功率は1回ずつ★で決まります（友達カードは通常の1/${FRIEND_HARD}、キラ持ちは×${KIRA_HARD[1]}、キラキラ持ちは×${KIRA_HARD[2]}）","${VNAME[bookKind()]}カードだけを合成します。成功率は1回ずつ★で決まります（友達カードは通常の1/${FRIEND_HARD}、キラは×${KIRA_HARD[1]}、キラキラは×${KIRA_HARD[2]}）")
rep("table(['合成の成功率（持っているキラの段階）','倍率'],[['ふつうだけ','そのまま'],['✨キラを持っている','×'+KIRA_HARD[1]],['🌈キラキラを持っている','×'+KIRA_HARD[2]]])",
    "table(['合成の種類（別々に合成）','成功率の倍率'],[['ふつう','そのまま'],['✨キラ','×'+KIRA_HARD[1]],['🌈キラキラ','×'+KIRA_HARD[2]]])")
# 図鑑の表示
rep("$('bulk').style.display=bookKind()?'none':'';","$('bulk').style.display='';")
rep("c=card(i);kiraSkin(c,k);if(k)c.querySelector('.pw').textContent=`力${cpow(i)}　×${have}`;else{if(canUp(i))c.classList.add('canup');if(canAw(i))c.classList.add('canaw')}",
    "c=card(i);kiraSkin(c,k);bookMarks(c,i,k)")
rep("d=card(i);kiraSkin(d,k);if(k)d.querySelector('.pw').textContent=`力${cpow(i)}　×${n}`;else{if(canUp(i))d.classList.add('canup');if(canAw(i))d.classList.add('canaw')}return d","d=card(i);kiraSkin(d,k);bookMarks(d,i,k);return d")
rep("${!k&&canUp(i)?'　<em>合成OK</em>':''}","${(k?canMergeV(i,k):canMerge(i)||canAw(i))?'　<em>合成OK</em>':''}")
rep("<small>${have?`力 ${cpow(i)}　×${have}","<small>${have?`力 ${cpow(i)}　×${varN(i,k)}")
rep("function book(){achievements();","// 図鑑では、その種類の枚数・★・合成できるかを出す\nfunction bookMarks(d,i,k){d.querySelector('.pw').textContent=`力${cpow(i)}　×${varN(i,k)}`;let m=d.querySelector('.lv');const t=(vlv(i,k)?' ★'+vlv(i,k):'')+(!k&&aw[i]?' ◆'+aw[i]:'');\n if(t&&!m){m=el('small','lv');d.querySelector(':scope>b')?.after(m)}if(m)m.textContent=t;if(k?canMergeV(i,k):canMerge(i)||canAw(i))d.classList.add('canup');if(!k&&canAw(i))d.classList.add('canaw')}\nfunction book(){achievements();")
css='''<style id="ksplit">
#detail .mtabs{display:flex;gap:6px;margin:0 0 4px}#detail .mtab{flex:1;margin:0;padding:6px 2px;border-radius:10px;border:1.5px solid #ffffff33;background:#ffffff0d;color:#fff;font-weight:bold;font-size:.74rem}#detail .mtab small{display:block;font-size:.62rem;opacity:.8}#detail .mtab.on{border-color:#ffd23d;background:#ffd23d2e}#detail .mnote{display:block;margin:0 0 6px;font-size:.66rem;opacity:.75}
</style>
'''
# 3) たろーくんの画像(ユーザー提供の手描き)
im=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/f4b80b36-image.jpg')).convert('RGB')
W,H=im.size;k=W/2048
crop=im.crop(tuple(int(v*k) for v in (260,250,1790,1150)))
cw,ch=crop.size
# 紙の色で2:3に余白を足し、中央の正方形に絵が収まるようにする
paper=crop.resize((1,1),Image.BOX).getpixel((0,0))
side=cw
base=im.crop(tuple(int(v*k) for v in (260,700-765,1790,700+765))) if False else None
sq=im.crop((int(260*k),max(0,int((700-765)*k)),int(1790*k),max(0,int((700-765)*k))+int(1530*k)))
canvas=Image.new('RGB',(480,720),sq.resize((1,1),Image.BOX).getpixel((0,0)))
art=sq.resize((480,480),Image.LANCZOS);art=ImageOps.autocontrast(art,cutoff=.3)
bg=art.resize((1,1),Image.BOX).getpixel((0,0));canvas=Image.new('RGB',(480,720),bg)
mask=Image.new('L',(480,480),255);px=mask.load()
for y in range(480):
    f=min(1,min(y,479-y)/50)
    for x in range(480):px[x,y]=int(255*f)
canvas.paste(art,(0,120),mask);canvas.save('/home/claude/tools/taro.jpg',quality=86)
uri='data:image/jpeg;base64,'+base64.b64encode(open('/home/claude/tools/taro.jpg','rb').read()).decode()
import re
row=re.search(r"\['たろーくん','([^']+)'",s).group(1)
assert "IMG['%s']="%row not in s
rep("\nIMG['62']=","\nIMG['%s']='%s';\nIMG['62']="%(row,uri))
rep("const SQUARE=[","const SQUARE=['%s',"%row)
i=s.rindex('</body>') if '</body>' in s else len(s);s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 修正: 図鑑一覧のカードがひしゃげる → #bookのperspectiveをやめ各カードのtransformにperspective(900px)\n- 合成はふつう/キラ/キラキラ別々: varN(i,k)=枚数, vlv(i,k)=★(ふつうはlv, キラ側はstats.klv[i]=[k1,k2]), 力はtopLv。覚醒はふつう側のみ。詳細に.mtabs、一括合成は開いている図鑑の種類だけ。オンラインの形式は変更なし\n- たろーくんの画像=ユーザー提供の手描き\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
print(row)
