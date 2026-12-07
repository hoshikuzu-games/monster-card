p='/home/claude/tools/pre_fps.html';s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a))
    s=s.replace(a,b)
# 凸のページ: 完凸(ふつう)は覚醒ページ、覚醒が終わると神化ページ
rep("function zpanel(o,i,k){const m=o.querySelector('.merge');if(!m||!C[i][3])return;const l=vlv(i,k),",
"""// 完凸したら覚醒のページ、覚醒が終わったら神化のページ
const zphase=i=>(aw[i]||0)>=AWMAX?'god':'aw';
const zsteps=p=>`<div class="zsteps">${[['限界突破','lb'],['覚醒','aw'],['神化','god']].map(([t,k],n)=>{const at=p==='god'?2:1;return`<span class="${k} ${n<at?'done':n===at?'now':'lock'}">${n<at?'✓':n===at?'▶':'🔒'} ${t}</span>`}).join('')}</div>`;
function zpage(i){const p=zphase(i),god=p==='god',n=god?godOf(i):aw[i]||0,max=god?GODMAX:AWMAX,e=C[i][1];
 return el('div',`zpanel p${p}${god&&n>=max?' full':''}`,`${zsteps(p)}<div class="zhd"><span>${god?'ASCENSION':'AWAKENING'}<small>${god?'神化':'覚醒'}${god&&n>=max?' MAX':''}</small></span><b>${String(n).padStart(2,'0')}<small>/${max}</small></b></div><div class="zhero"><i class="zrays"></i><div class="zart">${IMG[e]?`<img src="${IMG[e]}" alt=""${posAttr(e)}>`:MOB}</div></div>${zpips(p,god?'✦':'◆',n,max)}`)}
// ページの切り替え演出。凸の全画面演出を閉じた後に出す
let zturnNext=null;
function zturn(){const t=zturnNext;zturnNext=null;const d=document.getElementById('detail');if(!t||!d||dk.i!==t.i)return;const god=t.to==='god';
 document.getElementById('zturn')?.remove();const o=el('div',t.to,`<i></i><i></i><i></i><div><small>${god?'ASCENSION PAGE':'AWAKENING PAGE'}</small><b>${god?'✦ 神化 解放':'◆ 覚醒 解放'}</b></div>`);o.id='zturn';o.onclick=ev=>ev.stopPropagation();document.body.append(o);se('open',1);
 setTimeout(()=>{const w=d.querySelector('.zpanel');if(!w)return;d.scrollTop+=w.getBoundingClientRect().top-12;w.classList.add('turned')},550);setTimeout(()=>o.remove(),1700)}
function zpanel(o,i,k){const m=o.querySelector('.merge');if(!m||!C[i][3])return;if(!k&&vlv(i,0)>=LVMAX){m.prepend(zpage(i));return}const l=vlv(i,k),""")
rep("w.append(zfilm(i,l,-1));if(!k&&l>=LVMAX)w.insertAdjacentHTML('beforeend',zpips('aw','◆',aw[i]||0,AWMAX)+((aw[i]||0)>=AWMAX?zpips('god','✦',godOf(i),GODMAX):''));m.prepend(w)}",
    "w.append(zfilm(i,l,-1));m.prepend(w)}")
rep("o.animate([{opacity:1},{opacity:0,transform:'scale(1.06)'}],{duration:200,fill:'forwards'}).onfinish=()=>o.remove()};",
    "o.animate([{opacity:1},{opacity:0,transform:'scale(1.06)'}],{duration:200,fill:'forwards'}).onfinish=()=>{o.remove();zturn()}};")
rep("zshow(i,'lb',ok,vlv(i,k),k);","zturnNext=ok&&!k&&vlv(i,0)>=LVMAX?{i,to:'aw'}:null;zshow(i,'lb',ok,vlv(i,k),k);")
rep("upDone();await charging_(o.querySelector('.dbox'));if(!o.isConnected)return;redetail(i);upResult(ok,'aw',i)}",
    "upDone();await charging_(o.querySelector('.dbox'));if(!o.isConnected)return;redetail(i);zturnNext=ok&&aw[i]>=AWMAX?{i,to:'god'}:null;upResult(ok,'aw',i)}")
rep("upDone();await charging_(o.querySelector('.dbox'));if(!o.isConnected)return;redetail(i);upResult(ok,'god',i)}",
    "upDone();await charging_(o.querySelector('.dbox'));if(!o.isConnected)return;redetail(i);zturnNext=null;upResult(ok,'god',i)}")
# 中身: 見出しはページ側に移す
rep("""const head=C[i][3]?`<b>★${LVMAX} 完凸　<span class="awn">覚醒 ◆${a}/${AWMAX}</span></b>`:'<b>力0のカード（合成できません）</b>';""",
    """const head=C[i][3]?'':'<b>力0のカード（合成できません）</b>';""")
rep("""`<div class="godbox"><b>✦ 神化 ${g} / ${GODMAX}</b>${g>=GODMAX""","""`<div class="godbox">${g>=GODMAX""")
rep("◆${AWMAX}になると、その上の「✦神化」が解放","◆${AWMAX}で「✦神化」のページに切り替わる")
css='''<style id=zpage>
.zpanel .zsteps{display:flex;gap:3px;margin-bottom:5px}.zpanel .zsteps span{flex:1;padding:4px 0;text-align:center;font:italic 900 .68rem system-ui,sans-serif;background:#23232b;color:#777;transform:skewX(-10deg);white-space:nowrap}
.zpanel .zsteps span.done{background:#d8ff2e33;color:#d8ff2e}.zpanel .zsteps span.now{background:var(--zl);color:#000}
.zpanel.paw{--zl:#4ff0ff}.zpanel.pgod{--zl:#ffd23d}.zpanel.pgod .zhd{background:linear-gradient(90deg,#ffb800,#fff6c8,#ffd23d)}
.zpanel .zhero{position:relative;overflow:hidden;aspect-ratio:5/4;background:radial-gradient(circle at 50% 45%,#0d5a66,#050b12 72%);border-block:3px solid var(--zl)}
.zpanel.pgod .zhero{background:radial-gradient(circle at 50% 45%,#8a6400,#150e02 72%)}
.zpanel .zrays{position:absolute;left:50%;top:50%;width:170%;aspect-ratio:1;translate:-50% -50%;background:repeating-conic-gradient(#4ff0ff26 0 7deg,#0000 7deg 20deg);border-radius:50%;animation:zrot 24s linear infinite}
.zpanel.pgod .zrays{background:repeating-conic-gradient(#ffe27a40 0 6deg,#0000 6deg 15deg)}@keyframes zrot{to{rotate:360deg}}
.zpanel .zart{position:absolute;left:50%;top:7%;bottom:7%;aspect-ratio:2/3;translate:-50% 0;overflow:hidden;border:3px solid var(--zl);box-shadow:0 0 22px var(--zl);background:#7d84a8}
.zpanel .zart>*{display:block;width:100%;height:100%;object-fit:cover}
.zpanel.pgod .zart{clip-path:polygon(12% 0,88% 0,100% 8%,100% 92%,88% 100%,12% 100%,0 92%,0 8%)}.zpanel.full .zhero{border-block-color:#fff}
.zpanel.paw .zpips{gap:2px}.zpanel.paw .zpips i{font-size:1.15rem}.zpanel.pgod .zpips i{font-size:2.1rem;padding:0 3px}
.zpanel.turned{animation:zpin .6s cubic-bezier(.2,1.3,.4,1)}@keyframes zpin{from{transform:translateX(60%) skewX(-8deg);opacity:0}}
html.lite .zpanel .zrays{animation:none}
#zturn{position:fixed;inset:0;z-index:10050;overflow:hidden;--tc:#4ff0ff;display:flex;align-items:center;justify-content:center}#zturn.god{--tc:#ffd23d}
#zturn>i{position:absolute;left:-30%;width:160%;height:36%;background:var(--tc);transform:translateX(110%) skewY(-8deg);animation:zwipe 1.6s cubic-bezier(.3,.9,.3,1) forwards}
#zturn>i:nth-child(1){top:-2%}#zturn>i:nth-child(2){top:32%;background:#0b0b10;animation-delay:.05s}#zturn>i:nth-child(3){top:66%;animation-delay:.1s}
#zturn>div{position:relative;text-align:center;color:#fff;font-style:italic;animation:zword 1.6s forwards}#zturn small{display:block;font:italic 900 .9rem system-ui,sans-serif;letter-spacing:.3em;color:var(--tc)}#zturn b{display:block;font:italic 900 2.3rem system-ui,sans-serif;white-space:nowrap}
@keyframes zwipe{0%{transform:translateX(110%) skewY(-8deg)}28%,68%{transform:translateX(0) skewY(-8deg)}100%{transform:translateX(-110%) skewY(-8deg)}}
@keyframes zword{0%,12%{opacity:0;transform:scale(1.6)}32%,70%{opacity:1;transform:none}90%,100%{opacity:0;transform:translateX(-40px)}}
</style>
'''
i=s.rindex('</body>');s=s[:i]+css+s[i:]
open(p,'w').write(s)
