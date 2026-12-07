p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# 1) 流れ星の予告を廃止（高レアの「激アツ！」カットインは残す）
a=s.index("async function omen(){if(stats.skip||!BQ)return;");z=s.index("// 1枚ずつ見る画面の札（NEW・キラ）",a)
s=s[:a]+"""async function omen(){if(stats.skip||!BQ)return;const rs=got.map(i=>RANKS.indexOf(disguise(C[i][2]))),best=Math.max(...rs),top=got[rs.indexOf(best)];
 // 流れ星の予告は無し。SSR以上がある時、たまに「激アツ！」のカットインだけ出す
 if(best<3||Math.random()>.4||!IMG[C[top][1]])return;
 const col=R[RANKS[best===RANKS.indexOf('XR')?best-1:best]][0],o=el('div','omen');o.style.setProperty('--c',col);document.documentElement.append(o);let skip;const tapped=new Promise(r=>skip=r);o.onclick=skip;
 o.append(el('div','ocut',`<img src="${IMG[C[top][1]]}" alt=""${posAttr(C[top][1])}><strong>${best>=4?'超激アツ！！':'激アツ！'}</strong>`));se('cutin',1.4);flash(col,.7,400);shake(18);
 await Promise.race([wait(1000),tapped]);o.animate([{opacity:1},{opacity:0}],{duration:220,fill:'forwards'});await wait(220);o.remove()}
"""+s[z:]
# 2) 宇宙の中では画面を揺らさず、地球も動かさない
rep("function shake(n){","function shake(n){if(inSpace())return;")
rep("vec2 q=uv-vec2(.6,-.6)-vec2(sin(t*.07)*.012,cos(t*.09)*.012)-vec2(0.,(zoom-1.)*-.12);","vec2 q=uv-vec2(.6,-.6);")
rep("float an=t*.012;","float an=.0;")
rep("float a=sin(t*.11)*.04+t*.003;","float a=0.;")
rep("vec2 drift=vec2(sin(t*.21)*.02,cos(t*.17)*.018);","vec2 drift=vec2(0.);")
rep("gl.uniform1f(U.zoom,1+1.5*Math.exp(-t*2.1)-pulse*.06);","gl.uniform1f(U.zoom,1);")
# 3) 開けた瞬間の輪っかも出さない
rep("flash(lit);if(upAt!==0){ring(r.left+W/2,r.top+seam(),'#fff');ring(r.left+W/2,r.top+seam(),lit)}shake(14)","flash(lit);shake(14)")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: 開封前の流れ星の予告は廃止(激アツ！カットインのみ残す)。レアで地球が動くのは気持ち悪い→地球は完全に静止、inSpace中は画面shakeしない。開けた瞬間の輪も廃止\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
