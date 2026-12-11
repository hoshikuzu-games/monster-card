p='/home/claude/hoshi/index.html';s=open('/home/claude/tools/pre_fps.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep("  netRow(),no&&el('p','bwarn',","  bbtn('<b>STAR SHOOTER（FPS）</b><small>カードキャラが銃で戦う3対3・銃ガチャ・お絵描き銃</small>',()=>FPS.open(),'fpsbanner'),bbtn('<b>ほしくず冒険記（オープンワールド）</b><small>カードのキャラで広い大地を冒険・剣と魔法のアクション</small>',()=>ADV.open(),'advbanner'),bbtn('<b>STELLAR HARVEST ─ 10垓の星を刈る（3D）</b><small>宇宙の恒星10垓個を、一人称で集めつくす。探索・超新星・彗星・任務も</small>',()=>STAR3D.open(),'cosbanner'),netRow(),no&&el('p','bwarn',")
js=open('/home/claude/tools/fps/fps.js',encoding='utf-8').read();css=open('/home/claude/tools/fps/fps.css',encoding='utf-8').read()
i=s.rindex('</body>') if '</body>' in s else len(s)
s=s[:i]+'<style id="fpscss">\n'+css+'</style>\n<script id="fps-js">\n'+js+'</script>\n'+s[i:]
A_='/home/claude/tools/adv/';i=s.rindex('</body>') if '</body>' in s else len(s)
s=s[:i]+'<script id="three-js">\n'+open(A_+'three.min.js',encoding='utf-8').read()+'\n</script>\n<style id="advcss">\n'+open(A_+'adv.css',encoding='utf-8').read()+'</style>\n<script id="adv-js">\n'+open(A_+'adv.js',encoding='utf-8').read()+'</script>\n<style id="coscss2">.cosbanner{display:block;width:100%;margin:0 0 12px;padding:16px;border:2px solid #7fd8ff;border-radius:14px;background:linear-gradient(120deg,#05061e,#2a1a6a 55%,#6a1a6a);color:#fff;text-align:left;font-family:inherit;cursor:pointer}.cosbanner b{display:block;font-size:1.05rem;font-weight:900;color:#8eefff}.cosbanner small{display:block;font-size:.72rem}</style>\n<script id="cos-js">\n'+open('/home/claude/tools/star3d/embed.js',encoding='utf-8').read()+'</script>\n'+s[i:]
rep("netRow(),no&&el('p','bwarn',","netRow(),no&&el('p','bwarn',")
rep("chips.append(...Object.entries(BOARDS).map(([k,v])=>bbtn(v[0],()=>bRank(k),k===kind?'on':'')));","chips.append(...Object.entries(BOARDS).map(([k,v])=>bbtn(v[0],()=>bRank(k),k===kind?'on':'')),bbtn('🔫 FPS',()=>FPS.open('rank'),''));")
rep("[el('p','bsub','まだ誰もいません。名前を登録すると一番乗りです')]))}","[el('p','bsub','まだ誰もいません。名前を登録すると一番乗りです')]));window.fpsMark?.(list,top)}")
rep("const kt=kiraTier(i);if(kt)kiraSkin(d,kt);return d}","const kt=kiraTier(i);if(kt)kiraSkin(d,kt);window.fpsDeco?.(d,i);return d}")
rep("</dd></div>`:''}</dl>","</dd></div>`:''}</dl>${window.fpsDetail?.(i)||''}")
rep("say(note||greet());bow()}","say(note||window.fpsLine?.()||greet());bow()}")
open(p,'w',encoding='utf-8').write(s)
import json
r=json.load(open('/home/claude/tools/pre_rules.json'))
R=r['rules'];me="auth != null && auth.uid === $uid"
def n(lo,hi): return {".validate":f"newData.isNumber() && newData.val() >= {lo} && newData.val() <= {hi}"}
name={".validate":"newData.isString() && newData.val().length >= 1 && newData.val().length <= 12"}
now={".validate":"newData.val() === now"};no={".validate":False}
R['fpsRank']={".read":"auth != null",".indexOn":["rate"],"$uid":{".write":me,".validate":"newData.hasChildren(['name','rate','win','lose','kill','card','t'])","name":name,"rate":n(0,99999),"win":n(0,999999),"lose":n(0,999999),"kill":n(0,999999),"card":n(0,999),"t":now,"$other":no}}
R['incRank']={".read":"auth != null",".indexOn":["lg","asc"],"$uid":{".write":me,".validate":"newData.hasChildren(['name','lg','asc','icon','t'])","name":name,"lg":n(0,300),"asc":n(0,99999),"icon":n(0,999),"t":now,"$other":no}}
R['fpsSurv']={".read":"auth != null",".indexOn":["wave"],"$uid":{".write":me,".validate":"newData.hasChildren(['name','wave','kill','card','t'])","name":name,"wave":n(0,9999),"kill":n(0,99999),"card":n(0,999),"t":now,"$other":no}}
q=json.loads(json.dumps(R['queue']));u=q['$uid'];u[".validate"]="newData.hasChildren(['name','rate','t'])"
for k in ('power','icon'):u.pop(k)
R['fpsQueue']=q
mine=lambda w:{".write":f"auth != null && root.child('fpsRooms').child($code).child('{w}/uid').val() === auth.uid"}
R['fpsRooms']={"$code":{".read":"auth != null",".write":R['rooms']['$code']['.write'],
 "guest":{".write":"auth != null && !data.exists() && newData.child('uid').val() === auth.uid && root.child('rooms').child($code).child('host').exists()".replace("'rooms'","'fpsRooms'")},
 "p":{"h":{**mine('host'),".validate":"newData.isString() && newData.val().length < 300"},"g":{**mine('guest'),".validate":"newData.isString() && newData.val().length < 300"}},
 "quit":{"h":mine('host'),"g":mine('guest')}}}
json.dump(r,open('/home/claude/hoshi/database.rules.json','w'),ensure_ascii=False,indent=2)
