p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# 1) 自動で閉じるのをやめる（指で端まで切る操作は残す）
a=s.index(" // 何もしなければ数秒後に自動で切れて閉じる");z=s.index(" addEventListener('pointerdown',e=>{st=ready()",a);s=s[:a]+s[z:]
a=s.index(".autohint{");z=s.index(".closecut{",a);s=s[:a]+s[z:]
# 2) 横からにゅるっと入る
a=s.index(" // 放り出される → 無重力でふわふわ");z=s.index(" const steps=RANKS.slice(1",a)
s=s[:a]+""" // 横からにゅるっと入ってくる
 const off=innerWidth/2+210;
 await el.animate([{opacity:1},{opacity:0}],{duration:220,fill:'forwards'}).finished;
 standing?.remove();el.getAnimations().forEach(a=>a.cancel());el.style.opacity='';el.classList.add('floaty');
 await el.animate([{transform:`translateX(${-off}px) scale(1.6,.68) skewX(-20deg)`},{transform:'translateX(-96px) scale(1.34,.8) skewX(-15deg)',offset:.46},{transform:'translateX(14px) scale(.86,1.12) skewX(8deg)',offset:.72},{transform:'translateX(-5px) scale(1.07,.95) skewX(-3deg)',offset:.87},{transform:'none'}],{duration:1600,easing:'cubic-bezier(.3,.55,.35,1)'}).finished;
"""+s[z:]
# 3) 昇格し終わったら反対側へにゅるっと退出
rep(" if(!steps.length){await el.animate([{transform:'none'},{transform:'rotate(-7deg) scale(.95)'},{transform:'rotate(6deg)'},{transform:'none'}],900).finished;await wait(200)}\n carry=true}",
""" if(!steps.length){await el.animate([{transform:'none'},{transform:'rotate(-7deg) scale(.95)'},{transform:'rotate(6deg)'},{transform:'none'}],900).finished;await wait(200)}
 $('msg').textContent='';se('swish',.7);
 await el.animate([{transform:'none'},{transform:'translateX(-40px) scale(.82,1.16) skewX(10deg)',offset:.3},{transform:'translateX(56px) scale(1.34,.8) skewX(-15deg)',offset:.56},{transform:`translateX(${off}px) scale(1.75,.62) skewX(-22deg)`}],{duration:1150,easing:'cubic-bezier(.45,.05,.7,.7)',fill:'forwards'}).finished;
 el.style.opacity=0;el.getAnimations().forEach(a=>a.cancel());
 carry=true}""")
# 4) 退出したら爆発もランク文字もはさまず、結果をそのまま表示
rep(" if(upAt===0){await wait(650);await charge();$('msg').textContent=''}\n",
""" if(upAt===0){await wait(650);await charge();$('shop').hidden=true;$('show').hidden=false;scrollTo(0,0);centerShow();at=0;endCharge();carry=asIs=true;return next()}
""")
rep(";centerShow();at=0;if(upAt===0)await showRank();next()}",";centerShow();at=0;next()}")
rep("flash(lit);ring(r.left+W/2,r.top+seam(),'#fff');ring(r.left+W/2,r.top+seam(),lit);shake(14)","flash(lit);if(upAt!==0){ring(r.left+W/2,r.top+seam(),'#fff');ring(r.left+W/2,r.top+seam(),lit)}shake(14)")
rep("let carry=false;\n","let carry=false,asIs=false;// asIs: 昇格のあと、結果をそのまま出す\n")
rep(" tiltBig(d);revealBadge(at-1,i,delay,d);\n"," const plain=asIs&&r!=='XR';asIs=false;\n tiltBig(d);revealBadge(at-1,i,plain?0:delay,d);\n")
rep(" if(r==='UR'||r==='LR')return urEntrance(d);\n",
""" if(plain){if(r==='N')se('pa');d.animate([{opacity:0},{opacity:1}],320);cardFx(d,r);setTimeout(()=>{if(!d.isConnected)return;d.onclick=next;if(cutKind==='scissors')sliceCard(d)},350);return}
 if(r==='UR'||r==='LR')return urEntrance(d);
""")
rep("#space{position:fixed;","html:has(body.charging),body.charging{overflow-x:clip}\n#space{position:fixed;")
rep("指で画面の端まで切っても閉じます","指で画面の端まで切ると閉じます")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
i=t.index('- 結果(またはカード最後の1枚)で指を');j=t.index('\n',i)
t=t[:i]+"- ユーザー訂正(最新): 1枚引きはパックが横から「にゅるっと」入る→浮きながら昇格→反対側へにゅるっと退出→爆発やランク文字を挟まず結果カードをそのまま表示(asIs)。LR/XRの専用演出とシークレットの蹴り飛ばしは残す。結果の自動クローズは不要(削除済み)。指で端まで切る操作は残す"+t[j:]
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read()
i=t.index('## 開封演出')
t=t[:i]+"## 開封演出\n1枚引きは、宇宙でパックが横からにゅるっと現れ、浮かびながら昇格して反対側へ退出し、結果が表示されます。結果は指で画面の端まで切っても閉じられます。\n"
open(h,'w',encoding='utf-8').write(t)
