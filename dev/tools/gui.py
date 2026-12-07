p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
css='''<style id="gui2">
/* ── GUI刷新: ゲーム画面らしいステータス表示・ガチャ画面・バトル操作盤・一覧。すべて html.ui2 の中だけ ── */
html.ui2 #hud{display:flex;align-items:stretch;gap:6px;margin:0 0 10px;text-align:left}
html.ui2 :is(.locked,.fighting) #hud,html.ui2.locked #hud,html.ui2.fighting #hud{visibility:hidden}
html.ui2 body.inspace #hud{visibility:hidden}
html.ui2 #hud>div{position:relative;min-width:0;box-sizing:border-box;padding:5px 10px;border-radius:5px 16px 5px 16px;background:linear-gradient(160deg,#2b2562e6,#120f2ee6);border:1px solid #8fa8ff55;box-shadow:inset 0 1px 0 #ffffff22,0 6px 14px #0006}
html.ui2 #hud small{display:block;font-size:.52rem;font-weight:900;letter-spacing:.14em;color:#9fb4ff}
html.ui2 #hud b{display:block;font-size:.95rem;font-weight:900;white-space:nowrap;font-variant-numeric:tabular-nums}
html.ui2 #hud .hlv{flex:1.25;display:flex;align-items:center;gap:8px;padding-left:6px}
html.ui2 #hud .hhex{flex:none;display:flex;align-items:center;justify-content:center;width:38px;height:40px;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);background:linear-gradient(160deg,#9ff0ff,#6a5cff 55%,#c94fd8);font:900 1rem system-ui;text-shadow:0 1px 3px #000a}
html.ui2 #hud .hexp{flex:1;min-width:0}
html.ui2 #hud .hbar_{display:block;height:6px;margin-top:3px;border-radius:4px;background:#000a;overflow:hidden}
html.ui2 #hud .hbar_ i{display:block;height:100%;background:linear-gradient(90deg,#35d6ff,#b48cff);box-shadow:0 0 8px #6ad8ff;transition:width .5s}
html.ui2 #hud .hpt{flex:1}html.ui2 #hud .hpt b{color:#ffe27a}
html.ui2 #hud .hdex{flex:.8}html.ui2 #hud .hdex b{color:#8fffd0}
html.ui2 #ptline{display:none}
/* 見出し */
html.ui2 :is(.bhead,.achcat){position:relative;padding:4px 0 6px 18px;border:0;background:linear-gradient(90deg,#7b6bff44,transparent 80%);border-radius:4px 12px 12px 4px;text-align:left;letter-spacing:.06em}
html.ui2 :is(.bhead,.achcat)::before{content:'';position:absolute;left:5px;top:50%;width:7px;height:7px;margin-top:-4px;rotate:45deg;background:#8fe4ff;box-shadow:0 0 8px #8fe4ff}
/* ガチャ画面 */
html.ui2 .pchip{border-radius:6px 18px 6px 18px;box-shadow:inset 0 1px 0 #ffffff30,0 5px 12px #0006;transition:scale .15s,translate .2s}
html.ui2 .pchip.on{translate:0 -2px;box-shadow:0 0 0 2px #ffe27a,0 0 18px #ffd23d88,inset 0 1px 0 #ffffff50}
html.ui2 .pinfo{border-radius:6px 18px 6px 18px;border:1px solid #8fa8ff40}
html.ui2 #auto{display:block;width:min(270px,86%);margin:10px auto;padding:15px;font-size:1.1rem;letter-spacing:.12em;border-radius:8px 24px 8px 24px;border:2px solid #fff9;background:linear-gradient(105deg,#6a4dff,#c64fe0 55%,#ff8a5a);box-shadow:0 0 22px #a45cff99,0 8px 0 #2c1b72,inset 0 2px 0 #ffffff66;position:relative;overflow:hidden}
html.ui2 #auto::after{content:'';position:absolute;top:0;bottom:0;width:34%;left:-50%;transform:skewX(-22deg);background:linear-gradient(90deg,transparent,#ffffff70,transparent);animation:gsweep 2.8s ease-in-out infinite;pointer-events:none}
html.ui2 #auto:disabled{filter:saturate(.3) brightness(.7)}html.ui2 #auto:disabled::after{display:none}
@keyframes gsweep{0%,45%{left:-50%}85%,100%{left:130%}}
html.ui2 :is(#shopbtn,#slotbtn,#hubbtn){border-radius:6px 18px 6px 18px;font-weight:900;letter-spacing:.04em;box-shadow:inset 0 2px 0 #ffffff40,0 5px 0 #0007}
html.ui2 #modes .mode{border-radius:5px 14px 5px 14px}
/* バトル */
html.ui2 .bhp{background:linear-gradient(160deg,#1d2250ee,#090a1eee);border-top:1px solid #aac4ff66;border-bottom:1px solid #aac4ff33;box-shadow:0 8px 18px #000a,inset 0 1px 0 #ffffff20}
html.ui2 .bhp.foe{border-radius:4px 20px 4px 20px;box-shadow:-4px 0 16px #ff5a7666,0 8px 18px #000a}
html.ui2 .bhp.me{border-radius:20px 4px 20px 4px;box-shadow:4px 0 16px #4fb6ff66,0 8px 18px #000a}
html.ui2 .bhp .bar{height:11px;border-radius:2px;transform:skewX(-18deg);border-color:#ffffff80;box-shadow:inset 0 0 5px #000}
html.ui2 .bhp .gauge{height:6px;border-radius:2px;transform:skewX(-18deg)}
html.ui2 .bmsg2{position:relative;border-radius:5px 20px 5px 20px;border:1.5px solid #9fc0ffaa;background:linear-gradient(180deg,#222a66f2,#0c0e28f2);box-shadow:inset 0 0 22px #4a6cff40,0 6px 14px #0007}
html.ui2 .bmsg2::after{content:'▼';position:absolute;right:12px;bottom:3px;font-size:.6rem;color:#8fe4ff;animation:gnext .8s ease-in-out infinite alternate;pointer-events:none}
@keyframes gnext{to{translate:0 3px;opacity:.3}}
html.ui2 .cmd{position:relative;border-radius:7px 22px 7px 22px;box-shadow:inset 0 2px 0 #ffffff55,inset 0 -12px 18px #0003,0 5px 0 #0009,0 8px 16px #0007;overflow:hidden}
html.ui2 .cmd:active:not(:disabled){translate:0 3px;filter:brightness(1.2)}
html.ui2 .cmd.fight{background:linear-gradient(105deg,#ff8a4a,#f02d52 45%,#a5104a);box-shadow:inset 0 2px 0 #ffffff66,0 0 24px #ff3d6a77,0 6px 0 #5c0724}
html.ui2 .cmd.fight::after{content:'';position:absolute;top:0;bottom:0;width:30%;left:-50%;transform:skewX(-22deg);background:linear-gradient(90deg,transparent,#ffffff66,transparent);animation:gsweep 2.4s ease-in-out infinite;pointer-events:none}
/* 一覧(実績・提供割合) */
html.ui2 .ach{margin:7px 0;padding:10px 12px;border:1px solid #ffffff1c;border-radius:6px 18px 6px 18px;background:linear-gradient(160deg,#ffffff14,#ffffff06)}
html.ui2 .ach.ok{border-color:#ffd23d88;background:linear-gradient(160deg,#ffd23d30,#ffffff08);box-shadow:0 0 14px #ffc53d33}
html.ui2 .ach>span{display:flex;align-items:center;justify-content:center;flex:none;width:36px;height:36px;border-radius:50%;background:#0007;border:1px solid #ffffff30}
html.ui2 .ach i{height:6px;background:linear-gradient(90deg,#ff9f3d,#ffe27a);box-shadow:0 0 8px #ffc53d}
html.ui2 #table table{border-collapse:separate;border-spacing:0 3px}
html.ui2 #table :is(td){background:#ffffff0e}
html.ui2 #table td:first-child{border-radius:8px 0 0 8px}html.ui2 #table td:last-child{border-radius:0 8px 8px 0}
html.ui2 .bhero{border-radius:8px 28px 8px 28px;box-shadow:0 12px 26px #0007,inset 0 1px 0 #ffffff33}
html.ui2 :is(.bmode,.npc){border-radius:8px 22px 8px 22px}
html.ui2.lite :is(#auto,.cmd.fight)::after,html.ui2.lite .bmsg2::after{animation:none;display:none}
</style>
'''
js='''<script>
// 上部のステータス表示(レベル・経験値・pt・図鑑)。表示するだけで、データは変えない
(()=>{const h1=document.querySelector('h1');if(!h1)return;const box=document.createElement('div');box.id='hud';
 box.innerHTML='<div class="hlv"><span class="hhex"></span><span class="hexp"><small>召喚士レベル</small><span class="hbar_"><i></i></span></span></div><div class="hpt"><small>POINT</small><b></b></div><div class="hdex"><small>図鑑</small><b></b></div>';h1.after(box);
 let last='';function draw(){try{const l=levelOf(),a=expAt(l),b=expAt(l+1),w=Math.round(Math.max(0,Math.min(1,(exp()-a)/(b-a||1)))*100),pt=(stats.pt||0).toLocaleString('ja-JP'),dex=Object.keys(own).filter(i=>C[i]&&+i!==RUKIL).length+'/'+bookN(),key=[l,w,pt,dex].join();
  if(key===last)return;last=key;box.querySelector('.hhex').textContent=l;box.querySelector('.hbar_ i').style.width=w+'%';box.querySelector('.hpt b').textContent=pt;box.querySelector('.hdex b').textContent=dex}catch{}}
 draw();setInterval(draw,700)})();
</script>
'''
i=s.rindex('</body>') if '</body>' in s else len(s)
s=s[:i]+css+js+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- GUI刷新: <style id=gui2> と #hud(h1の直後、Lv/経験値/pt/図鑑を表示、#ptlineは非表示)。バトル操作盤・ガチャ画面・実績・提供割合の見た目\\n\\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
