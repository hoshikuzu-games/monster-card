p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
# 合成の結果は全画面の演出に
a=s.index("async function tryMerge(i,o){");a0=s.index("const word=document.createElement('div');word.className='mres '+res;",a);b=s.index("// ── 詳細の立体カード",a0)
s=s[:a0]+"zshow(i,'lb',ok,vlv(i,k),k);if(ok)setTimeout(()=>box.isConnected&&mergeWin(box),750)}\n"+s[b:]
a=s.index("// 覚醒・神化の結果。失敗は合成の失敗と同じ揺れ方");b=s.index("async function tryAwaken(i,o){")
s=s[:a]+"// 覚醒・神化の結果\nfunction upResult(ok,kind,i){const box=document.querySelector('#detail .dbox');zshow(i,kind,ok,kind==='aw'?aw[i]||0:godOf(i),0);if(ok)setTimeout(()=>box.isConnected&&mergeWin(box),750)}\n"+s[b:]
rep("upResult(ok,'覚醒！ ◆'+aw[i])","upResult(ok,'aw',i)")
rep("if(ok){flash('#fff',.7,700);shake(16)}upResult(ok,'神化！ ✦'+godOf(i))","upResult(ok,'god',i)")
rep("document.body.append(o);spin3d(o.querySelector('.d3'),i);","zpanel(o,i,dk.k);document.body.append(o);spin3d(o.querySelector('.d3'),i);")
js='''// ── 凸の見た目: 絵を10コマのフィルムにして、★が上がるたびに1コマずつ現れる ──
function zfilm(i,n,fresh){const e=C[i][1],f=el('div','zfilm');for(let c=0;c<10;c++){const cell=el('i',c<n?'on':'');if(c===fresh)cell.classList.add('new');
 cell.innerHTML=(c<n||c===fresh?`<u style="left:-${c%5*100}%;top:-${(c/5|0)*100}%">${IMG[e]?`<img src="${IMG[e]}" alt=""${posAttr(e)}>`:MOB}</u>`:'')+`<s>${String(c+1).padStart(2,'0')}</s>`;f.append(cell)}return f}
const zpips=(cls,mark,n,max,fresh=-1)=>`<div class="zpips ${cls}">${Array.from({length:max},(_,c)=>`<i class="${c<n?'on':''}${c===fresh?' new':''}">${mark}</i>`).join('')}</div>`;
function zpanel(o,i,k){const m=o.querySelector('.merge');if(!m||!C[i][3])return;const l=vlv(i,k),w=el('div','zpanel k'+k,`<div class="zhd"><span>LIMIT BREAK<small>${VNAME[k]}</small></span><b>${String(l).padStart(2,'0')}<small>/${LVMAX}</small></b></div>`);
 w.append(zfilm(i,l,-1));if(!k&&l>=LVMAX)w.insertAdjacentHTML('beforeend',zpips('aw','◆',aw[i]||0,AWMAX)+((aw[i]||0)>=AWMAX?zpips('god','✦',godOf(i),GODMAX):''));m.prepend(w)}
// 全画面の凸演出。kind: lb=合成 / aw=覚醒 / god=神化。タップで閉じる
function zshow(i,kind,ok,n,k=0){document.getElementById('zfx')?.remove();const T={lb:['LIMIT BREAK','限界突破！','★'],aw:['AWAKENING','覚醒！','◆'],god:['ASCENSION','神化！','✦']}[kind],r=C[i][2];
 const o=el('div',`${kind} ${ok?'ok':'ng'}`,`<div class="zdots"></div><div class="zband a"><span>${((ok?T[0]:'FAILED')+' // ').repeat(8)}</span></div><div class="zband b"><span>${('HOSHIKUZU // '+r+' // ').repeat(8)}</span></div><div class="zmid"></div><div class="zfoot"><div class="znum"><em>${T[2]}</em><b>${String(n).padStart(2,'0')}</b></div><div class="zstamp">${ok?T[1]:'失敗…'}</div><div class="zname"><b>${r}</b>${C[i][0]}<small>力 ${cpow(i)}</small></div></div><div class="ztap">TAP TO CLOSE</div>`);
 o.id='zfx';o.setAttribute('role','dialog');o.style.setProperty('--r',R[r][0]);
 const mid=o.querySelector('.zmid');
 if(kind==='lb')mid.append(zfilm(i,ok?n:n,ok?n-1:n<10?n:-1));else{mid.append(zfilm(i,10,-1));mid.insertAdjacentHTML('beforeend',kind==='aw'?zpips('aw','◆',n,AWMAX,ok?n-1:n):zpips('god','✦',n,GODMAX,ok?n-1:n))}
 const born=Date.now(),close=()=>{if(!o.isConnected||o.dataset.out)return;o.dataset.out=1;o.animate([{opacity:1},{opacity:0,transform:'scale(1.06)'}],{duration:200,fill:'forwards'}).onfinish=()=>o.remove()};
 let down=false;o.onpointerdown=()=>down=Date.now()-born>400;o.onclick=ev=>{ev.stopPropagation();if(down||!ev.detail)close()};
 document.body.append(o);try{navigator.vibrate?.(ok?[30,700,90]:[30,650,200])}catch{}
 setTimeout(close,ok?(kind==='god'?4600:3600):2600)}
'''
rep("// ── 詳細の立体カード",js+"// ── 詳細の立体カード")
ob="clip-path:polygon(10px 0,100% 0,100% calc(100% - 10px),calc(100% - 10px) 100%,0 100%,0 10px)"
css='''<style id="zui">
/* ── 街っぽい黒×蛍光イエローの凸画面と図鑑 ── */
html{--zl:#d8ff2e;--zo:#ff7a1a;--zk:#0b0b0e}
.zfilm{display:grid;grid-template-columns:repeat(5,1fr);gap:3px;padding:7px 3px;background:#000;border-block:3px dashed #ffffff40;aspect-ratio:5/4.3;box-sizing:border-box}
.zfilm i{position:relative;overflow:hidden;font-style:normal;background:repeating-linear-gradient(45deg,#17171c 0 6px,#101014 6px 12px);border:1px solid #333;min-height:0}
.zfilm u{position:absolute;width:500%;height:200%;text-decoration:none;display:block}.zfilm u>*{display:block;width:100%;height:100%;object-fit:cover}
.zfilm s{position:absolute;left:2px;bottom:1px;z-index:2;text-decoration:none;font:italic 900 .6rem system-ui,sans-serif;color:#666}
.zfilm i.on{border-color:var(--zl)}.zfilm i.on s{color:#000;background:var(--zl);padding:0 4px}
.zpips{display:flex;justify-content:center;gap:3px;padding:6px 0 0}.zpips i{font-style:normal;font-size:1.05rem;color:#3a3a44;line-height:1}.zpips.aw i.on{color:#6ff4ff;text-shadow:0 0 8px #3ad8ff}.zpips.god i{font-size:1.5rem}.zpips.god i.on{color:#ffe27a;text-shadow:0 0 10px #ffb800}
.zpanel{margin:0 0 8px;text-align:left}.zpanel .zhd{display:flex;justify-content:space-between;align-items:flex-end;padding:2px 8px;background:var(--zl);color:#000}.zpanel.k1 .zhd{background:linear-gradient(90deg,#ffd23d,#fff3b0)}.zpanel.k2 .zhd{background:linear-gradient(90deg,#ff7ab8,#ffd23d,#7affc0,#7ac4ff)}
.zpanel .zhd span{font:italic 900 .95rem system-ui,sans-serif;letter-spacing:.04em}.zpanel .zhd span small{display:block;font-size:.6rem}.zpanel .zhd b{font:italic 900 1.9rem/1 system-ui,sans-serif}.zpanel .zhd b small{font-size:.8rem}
/* 全画面の演出 */
#zfx{position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:14px;overflow:hidden;background:var(--zk);color:#fff;cursor:pointer;--ac:var(--zl);animation:zin .18s steps(3)}
#zfx.aw{--ac:#4ff0ff}#zfx.god{--ac:#ffd23d}#zfx.ng{--ac:#ff3b4e}
@keyframes zin{from{clip-path:polygon(0 48%,100% 38%,100% 52%,0 62%)}to{clip-path:polygon(0 0,100% 0,100% 100%,0 100%)}}
#zfx .zdots{position:absolute;inset:0;background:radial-gradient(#ffffff1f 1.3px,transparent 1.8px) 0 0/11px 11px;-webkit-mask:linear-gradient(150deg,#000,transparent 55%,#000);mask:linear-gradient(150deg,#000,transparent 55%,#000)}
#zfx .zband{position:absolute;left:-20%;width:140%;overflow:hidden;white-space:nowrap;background:var(--ac);color:#000;font:italic 900 1.5rem/1.5 system-ui,sans-serif;rotate:-9deg;animation:zbandin .4s cubic-bezier(.2,.9,.2,1) both}
#zfx .zband span{display:inline-block;animation:zrun 7s linear infinite}#zfx .zband.a{top:9%}#zfx .zband.b{bottom:7%;background:#fff;font-size:.9rem;animation-direction:reverse}#zfx .zband.b span{animation-direction:reverse}
@keyframes zbandin{from{translate:-110% 0}}@keyframes zrun{to{transform:translateX(-45%)}}
#zfx .zmid{position:relative;width:min(300px,80vw);rotate:-3deg;box-shadow:10px 10px 0 var(--ac);background:#000;animation:zpop .45s .12s cubic-bezier(.2,1.5,.4,1) both}
@keyframes zpop{from{opacity:0;scale:.6;rotate:8deg}}
#zfx .zfilm i.new{z-index:3;animation:znew .55s .72s cubic-bezier(.2,1.6,.4,1) both}
@keyframes znew{0%{transform:scale(1)}30%{transform:scale(1.55) rotate(6deg);filter:brightness(2.6);border:3px solid #fff}100%{transform:scale(1);filter:none;border:3px solid var(--ac);box-shadow:0 0 14px var(--ac)}}
#zfx .zfilm i.new u{animation:zrev .2s .86s both}@keyframes zrev{from{opacity:0}}
#zfx .zpips{padding:7px 0;background:#000}#zfx .zpips i.new{animation:zpip .7s .8s cubic-bezier(.2,1.8,.4,1) both}@keyframes zpip{40%{scale:2.6;color:#fff}}
#zfx .zfoot{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;margin-top:6px}
#zfx .znum{display:flex;align-items:baseline;gap:4px;font:italic 900 5.4rem/.95 system-ui,sans-serif;text-shadow:5px 5px 0 #000,8px 8px 0 var(--ac);animation:zslam .32s .92s cubic-bezier(.3,1.6,.5,1) both}#zfx .znum em{font-size:2.4rem;color:var(--ac)}
@keyframes zslam{from{opacity:0;scale:3}}
#zfx .zstamp{padding:2px 22px;background:var(--ac);color:#000;font-size:1.7rem;font-weight:900;font-style:italic;letter-spacing:.08em;rotate:-4deg;box-shadow:5px 5px 0 #fff;animation:zstamp .3s 1.2s cubic-bezier(.2,1.8,.4,1) both}
@keyframes zstamp{from{opacity:0;translate:90px 0;scale:1.4}}
#zfx .zname{margin-top:8px;font-weight:900;font-size:.95rem;animation:zstamp .3s 1.38s both}#zfx .zname b{margin-right:8px;padding:0 7px;background:var(--r);color:#000}#zfx .zname small{margin-left:10px;color:var(--ac);font-size:.85rem}
#zfx .ztap{position:absolute;right:14px;bottom:calc(env(safe-area-inset-bottom) + 12px);font:italic 900 .66rem system-ui,sans-serif;letter-spacing:.2em;opacity:.6}
#zfx.ng .zmid{animation:zpop .45s .12s both,zshake .5s .85s}#zfx.ng .zfilm i.new{animation:zbad .6s .75s both}#zfx.ng .zfilm i.new u{animation:zgone .6s .75s both}#zfx.ng .zpips i.new{animation:zshake .5s .8s;color:#ff3b4e}
@keyframes zshake{20%,60%{translate:-11px 0}40%,80%{translate:11px 0}}@keyframes zbad{40%{border:3px solid #ff3b4e;background:#5a0610}}@keyframes zgone{0%{opacity:0}40%{opacity:.7}100%{opacity:0}}
#zfx.god .zmid{box-shadow:10px 10px 0 var(--ac),0 0 50px #ffd23d99}
html.lite #zfx .zband span{animation:none}html.lite #zfx .zdots{display:none}
/* 凸の画面(カード詳細) */
html.ui2 #detail .dbox[data-r]{border:2px solid #000;border-radius:4px 22px 4px 22px;background:radial-gradient(#ffffff12 1px,transparent 1.5px) 0 0/10px 10px,linear-gradient(165deg,#1c1c22,#0b0b0e 60%);box-shadow:0 0 0 2px var(--zl),9px 9px 0 2px #000}
html.ui2 #detail .dbox[data-r] h3{font-style:italic;font-weight:900;letter-spacing:.03em;text-shadow:3px 3px 0 #000}
html.ui2 #detail .dbox[data-r] dl>div{background:#000;border-radius:0;border-bottom:3px solid var(--zl);transform:skewX(-6deg)}
html.ui2 #detail .dbox[data-r] .mtabs{gap:4px}html.ui2 #detail .dbox[data-r] .mtab{border:0;border-radius:0;background:#26262e;transform:skewX(-10deg);font-style:italic}html.ui2 #detail .dbox[data-r] .mtab.on{background:var(--zl);color:#000}
html.ui2 #detail .dbox[data-r] .merge{padding:8px;border-radius:0;background:#121216;border:1px solid #3a3a44;border-left:5px solid var(--zl)}
html.ui2 #detail .dbox[data-r] .godbox{border-radius:0;border:2px solid #ffd23d;background:repeating-linear-gradient(-45deg,#2a200655 0 10px,#14102055 10px 20px)}
html.ui2 #detail .dbox[data-r] .rate{color:var(--zl);font-style:italic;font-size:1.05rem}
html.ui2 #detail .dbox[data-r] :is(.dmerge,.daw,.dgod,.dbuy,.dshare,.dclose,.dsell){border-radius:0;CUT;font-style:italic;font-weight:900;letter-spacing:.04em}
html.ui2 #detail .dbox[data-r] :is(.dmerge,.daw,.dgod):not(:disabled){color:#000;background:repeating-linear-gradient(-45deg,#0000 0 9px,#00000014 9px 18px),var(--zl)}
html.ui2 #detail .dbox[data-r] .daw:not(:disabled){background-color:#4ff0ff}html.ui2 #detail .dbox[data-r] .dgod:not(:disabled){background-color:#ffd23d}
html.ui2 #detail .dbox[data-r] :is(.dmerge,.daw,.dgod):disabled{background:#2a2a32;color:#888}
/* 図鑑 */
html.ui2 [data-view=book]>h2{display:flex;align-items:center;justify-content:space-between;margin:8px 0;padding:6px 12px;text-align:left;font-style:italic;font-weight:900;color:#000;text-shadow:none;background:var(--zl);CUT;-webkit-text-fill-color:#000}
html.ui2 [data-view=book]>h2::before{content:'COLLECTION //';font:italic 900 .7rem system-ui,sans-serif;letter-spacing:.14em;margin-right:auto;order:2;padding-left:10px;opacity:.65}html.ui2 [data-view=book]>h2 #num{order:3}
html.ui2 #booktabs{gap:5px;padding:0 5px}html.ui2 #booktabs button{border:0;border-radius:0;background:#17171d;transform:skewX(-11deg);font-style:italic;box-shadow:inset 0 -4px 0 #3a3a44}
html.ui2 #booktabs button.on{background:var(--zl);color:#000;box-shadow:4px 4px 0 #000}html.ui2 #booktabs button.on[data-k="1"]{background:linear-gradient(90deg,#ffd23d,#fff3b0)}html.ui2 #booktabs button.on[data-k="2"]{background:linear-gradient(90deg,#ff7ab8,#ffd23d,#7affc0,#7ac4ff)}
html.ui2 #gal{border-radius:4px 24px 4px 24px;box-shadow:0 0 0 2px #000,0 0 0 4px var(--zl)}
html.ui2 #galname{border:0;border-radius:0;border-left:7px solid var(--zl);background:#0e0e12;box-shadow:6px 6px 0 #000;font-style:italic}
html.ui2 .galctl button{border-radius:0;background:var(--zl);color:#000;CUT}html.ui2 #galbar{accent-color:var(--zl)}
html.ui2 #galjump button{border-radius:0;transform:skewX(-11deg);background:#0e0e12;font-style:italic}html.ui2 #galjump button.on{background:var(--k);color:#000}
html.ui2 [data-view=book] :is(#bookmode,#bulk){border:0;border-radius:0;CUT;font-style:italic;font-weight:900}
html.ui2 [data-view=book] #bookmode{background:#fff;color:#000}html.ui2 [data-view=book] #bulk:not(:disabled){color:#000;background:repeating-linear-gradient(-45deg,#0000 0 9px,#00000016 9px 18px),var(--zl)}html.ui2 [data-view=book] #bulk:disabled{background:#1c1c22;color:#888}
html.ui2 #book:not([hidden]){padding:10px 6px;background:radial-gradient(#ffffff14 1px,transparent 1.5px) 0 0/10px 10px,#0b0b0ed9;border-radius:4px 22px 4px 22px;box-shadow:0 0 0 2px var(--zl)}
html.ui2 #book .c{border-radius:3px 15px 3px 15px}html.ui2 #book .c .nm{display:block;margin:3px -2px 0;background:#000;font-style:italic;font-weight:900;transform:skewX(-8deg)}
html.ui2 #book .c.unknown{border-style:dashed;background:repeating-linear-gradient(-45deg,#19191f 0 8px,#0f0f13 8px 16px)}
html.ui2 #book .c[data-r].canup::after{border-radius:0;font-style:italic;transform:skewX(-10deg)}
</style>
'''.replace('CUT',ob)
i=s.rindex('</body>') if '</body>' in s else len(s);s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 凸演出と凸画面・図鑑の見た目(ZZZの方向性、素材は自作): zfilm(10コマで絵が現れる)/zpanel/zshow(#zfx全画面)。CSSは<style id=zui>(html.ui2)\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
