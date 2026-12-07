p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
rep("const SPD=[1,2,4]","const SPD=[1,3,8]")
rep('>2倍</button>','>3倍</button>');rep('>4倍</button>','>8倍</button>')
# 自動めくり: 前の開封の残りカードには反応しない
rep("if(state==='open'&&stats.set?.turn&&got.length>1)d=document.getElementById('big')","if(state==='open'&&stats.set?.turn&&got.length>1&&at>0&&!$('show').hidden)d=document.getElementById('big')")
rep("if(realNow()-since>(isTop(d.dataset.r)?2400:900)/k+60){seen=null;next()}","if(realNow()-since>(isTop(d.dataset.r)?2400/k+300:600/k+40)){seen=null;next()}")
rep("async function burstRun(){if(state!=='ready')return;","async function burstRun(){if(state!=='ready')return;$('show').replaceChildren();")
# どこをタップしても次へ（飛び込んでくる途中のカードを外しても進む）
rep("const wait=ms=>new Promise(f=>setTimeout(f,ms));","""addEventListener('click',e=>{if(state!=='open'||at<1||$('show').hidden)return;const d=document.getElementById('big');
 if(!d?.onclick||d.contains(e.target)||e.target.closest?.('button,a,input,.omen,.prize3,.kickblock,#detail,#spanel,#glass,#fxcv'))return;next()});
// 次に出る絵を先に読み込んでおく（めくる時の引っかかり防止）
const warm=new Map;function warmArt(k){for(const i of got.slice(k,k+4)){const e=C[i]?.[1];if(!IMG[e]||warm.has(e))continue;const im=new Image;im.src=IMG[e];warm.set(e,im);im.decode?.().catch(()=>{})}}
const wait=ms=>new Promise(f=>setTimeout(f,ms));""")
rep("const k0=at++,i=C[got[k0]][2]","warmArt(at);const k0=at++,i=C[got[k0]][2]")
# 元のめくる速さ
rep("delay=r==='UR'?900:r==='SSR'?700:r==='SR'?300:0","delay=r==='UR'?900:r==='SSR'?700:r==='SR'?100:0")
rep("{duration:1100,easing:'cubic-bezier(.2,.6,.3,1)'})}\n  else d.animate([{opacity:0},{opacity:1}],320);","{duration:380,easing:'cubic-bezier(.2,.6,.3,1)'})}\n  else d.animate([{opacity:0},{opacity:1}],120);")
rep("if(cutKind==='scissors')sliceCard(d)},bk==='blackhole'||bk==='galaxy'?1150:350);return}","if(cutKind==='scissors')sliceCard(d)},60);return}")
rep("{duration:big?850:420,easing:'cubic-bezier(.2,.7,.3,1)'}","{duration:big?650:180,easing:'cubic-bezier(.2,.7,.3,1)'}")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- めくりを高速化: 倍率1/3/8、N/R/SRの登場アニメと待ちを短縮、開封中はどこをタップしても次へ、次の絵を先読み。自動めくりが前回の#bigに反応してカードが飛ぶ不具合を修正\\n\\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
