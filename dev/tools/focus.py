import sys,re
root=sys.argv[1]; p=root+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
m=re.search(r"const SQUARE=\[[^\]]*\];[^\n]*\n",s); assert m
s=s[:m.end()]+"""// 顔の高さ(%)。横長に切り抜くカットインなどで顔が中心に来るようにする
const FOCUS={'83':52,'85':18};
const posOf=e=>FOCUS[e]!=null?`50% ${FOCUS[e]}%`:SQUARE.includes(e)?'50% 50%':'';
const posAttr=e=>posOf(e)?` style="object-position:${posOf(e)}"`:'';
"""+s[m.end():]
rep("""${SQUARE.includes(e)?' style="object-position:50% 50%"':''}>`:MOB}</div><span class="nm">""","""${posAttr(e)}>`:MOB}</div><span class="nm">""")
rep("""draggable="false"${SQUARE.includes(C[i][1])?' style="object-position:50% 50%"':''}>`;""","""draggable="false"${posAttr(C[i][1])}>`;""")
rep("""art:known?(IMG[e]?`<img src="${IMG[e]}" alt=""${SQUARE.includes(e)?' class="mid"':''}>`:MOB)""","""art:known?(IMG[e]?`<img src="${IMG[e]}" alt=""${posAttr(e)}>`:MOB)""")
rep("""o.append(el('div','ocut',`<img src="${IMG[C[top][1]]}" alt="">""","""o.append(el('div','ocut',`<img src="${IMG[C[top][1]]}" alt=""${posAttr(C[top][1])}>""")
rep("""<div class="pc"><div class="pf"><img src="${IMG[C[i][1]]}" alt="">""","""<div class="pc"><div class="pf"><img src="${IMG[C[i][1]]}" alt=""${posAttr(C[i][1])}>""")
i=s.index('class="vsc" style="--k:'); seg=s[i:i+400]
a="""${SQUARE.includes(e)?' class="mid"':''}"""; assert a in seg, seg
s=s[:i]+seg.replace(a,"${posAttr(e)}",1)+s[i+400:]
rep("const FRIEND={'85':{rank:'LR',followers:7060},","const FRIEND={'85':{rank:'LR',followers:7060,x:'naruto_dance'},")
open(p,'w',encoding='utf-8').write(s)
h=root+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace('followers7060 リンクなし','followers7060 x:naruto_dance').replace('## 別チャットへの引き継ぎ',"- カットインの顔位置: FOCUS(画像番号→顔の高さ%)と posAttr()。新しい絵で顔が中央でない時はFOCUSに足す\n\n## 別チャットへの引き継ぎ")
open(h,'w',encoding='utf-8').write(t)
