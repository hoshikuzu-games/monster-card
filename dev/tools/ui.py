import urllib.parse
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def icon(d):
    svg=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'>{d}</svg>"
    return 'url("data:image/svg+xml,'+urllib.parse.quote(svg)+'")'
I={'gacha':"<path d='M12 3l2.2 5.6L20 11l-5.8 2.4L12 19l-2.2-5.6L4 11l5.8-2.4z'/><path d='M19 17v4M17 19h4'/>",
'battle':"<path d='M4 4h4l10 10-4 4L4 8z'/><path d='M20 4h-4L6 14l4 4L20 8z'/><path d='M4 20l3-3M20 20l-3-3'/>",
'book':"<path d='M12 6c-2-1.600-5-2-8-1v13c3-1 6-.600 8 1 2-1.600 5-2 8-1V5c-3-1-6-.600-8 1zM12 6v13'/>",
'ach':"<path d='M8 4h8v5a4 4 0 01-8 0zM8 6H4c0 3 2 4.500 4 4.500M16 6h4c0 3-2 4.500-4 4.500M12 13v4M8 20h8M9.500 17h5'/>",
'rates':"<path d='M18 6L6 18'/><circle cx='7.500' cy='7.500' r='2.500'/><circle cx='16.500' cy='16.500' r='2.500'/>",
'look':"<path d='M12 3a9 9 0 100 18c1.500 0 2-1 1.500-2.200-.600-1.500.400-2.800 2-2.800H18a3 3 0 003-3c0-5.500-4-10-9-10z'/><circle cx='8' cy='11' r='1'/><circle cx='12' cy='7.500' r='1'/><circle cx='16' cy='10' r='1'/>",
'set':"<circle cx='12' cy='12' r='3'/><path d='M12 2.500v3M12 18.500v3M2.500 12h3M18.500 12h3M5.300 5.300l2.100 2.100M16.600 16.600l2.100 2.100M18.700 5.300l-2.100 2.100M7.400 16.600l-2.100 2.100'/>"}
css='''<style id="ui2">
/* ── UI刷新(2026-12): 見た目と動きの層。すべて html.ui2 の中だけに効く ── */
html.ui2 body{font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;padding-bottom:calc(86px + env(safe-area-inset-bottom));-webkit-tap-highlight-color:transparent}
html.ui2 body:not([data-bg]),html.ui2 body[data-bg=night]{background:radial-gradient(ellipse 90% 45% at 12% 4%,#5a3fd055,transparent 70%),radial-gradient(ellipse 80% 40% at 96% 30%,#1d8fd044,transparent 70%),radial-gradient(ellipse 90% 45% at 40% 100%,#b23a9a2e,transparent 70%),linear-gradient(#131033,#07060f) fixed;min-height:100vh}
html.ui2 h1{font-size:1.15rem;letter-spacing:.14em;margin:6px 0 10px;font-weight:900}
html.ui2 body:not([data-title]) h1{background:linear-gradient(100deg,#fff 20%,#c9baff 45%,#8fe4ff 60%,#fff 80%);-webkit-background-clip:text;background-clip:text;color:transparent}
html.ui2 h2{font-weight:900;letter-spacing:.08em}
/* 下のタブバー(親指が届く位置) */
html.ui2 #tabs{position:fixed;left:50%;translate:-50% 0;bottom:calc(8px + env(safe-area-inset-bottom));width:min(432px,calc(100% - 14px));box-sizing:border-box;margin:0;padding:5px;gap:2px;z-index:9;border-radius:22px;background:linear-gradient(180deg,#2a2458f2,#14112ef7);border:1px solid #ffffff26;box-shadow:0 10px 28px #000a,inset 0 1px 0 #ffffff1f}
html.ui2 #tabs button{display:flex;flex-direction:column;align-items:center;gap:3px;min-width:0;padding:7px 0 5px;border-radius:17px;font-size:.57rem;letter-spacing:-.03em;color:#b9b4e0;transition:background .25s,color .25s,scale .15s}
html.ui2 #tabs button::before{content:'';width:22px;height:22px;background:currentColor;-webkit-mask:var(--ic) center/contain no-repeat;mask:var(--ic) center/contain no-repeat;transition:translate .25s cubic-bezier(.3,1.8,.5,1)}
html.ui2 #tabs button.on{color:#fff;background:linear-gradient(160deg,var(--acc,#8b6bff),#4a6dff);box-shadow:0 4px 14px color-mix(in srgb,var(--acc,#7c5cff) 65%,transparent),inset 0 1px 0 #ffffff55}
html.ui2 #tabs button.on::before{translate:0 -1px}
TABICONS
html.ui2 #battle .bstick,html.ui2 .bstick{bottom:calc(70px + env(safe-area-inset-bottom));padding-bottom:9px}
/* 押した時の手ごたえ */
html.ui2 :is(button,.btn){transition:scale .14s ease,filter .14s ease,background-color .2s,border-color .2s,box-shadow .2s;touch-action:manipulation}
html.ui2 :is(.btn,.mode,.bmode,.npc,#tabs button,.pchips button,.dbox button):active:not(:disabled):not(.lever){scale:.95;filter:brightness(1.18)}
/* パネルとボタン */
html.ui2 .btn{background:linear-gradient(160deg,var(--acc,#8b6bff),#4f63f0);font-weight:800;box-shadow:0 6px 16px #0005,inset 0 1px 0 #ffffff45}
html.ui2 .btn:disabled{box-shadow:none;filter:saturate(.5)}
html.ui2 .mode{border-radius:14px;border:1px solid #ffffff24;background:linear-gradient(165deg,#ffffff24,#ffffff0d);box-shadow:inset 0 1px 0 #ffffff1c}
html.ui2 .mode.on{background:linear-gradient(160deg,var(--acc,#8b6bff),#4a6dff);border-color:#ffffffb0;box-shadow:0 5px 16px color-mix(in srgb,var(--acc,#7c5cff) 55%,transparent),inset 0 1px 0 #ffffff55}
html.ui2 :is(.vrow,.bchart){border-radius:18px;border:1px solid #ffffff1f;background:linear-gradient(165deg,#ffffff18,#ffffff08);box-shadow:0 8px 22px #0004,inset 0 1px 0 #ffffff14}
html.ui2 :is(.bmode,.npc){border-radius:18px;box-shadow:0 8px 20px #0005,inset 0 1px 0 #ffffff22}
html.ui2 .bslot{border-radius:16px}
html.ui2 .bcost{border-radius:16px;box-shadow:inset 0 1px 0 #ffffff1c}
html.ui2 .dbox{border-width:2px;border-radius:24px;box-shadow:0 18px 50px #000b,0 0 22px color-mix(in srgb,var(--k,#7c5cff) 55%,transparent)}
html.ui2 .dbox button{border-radius:999px}
html.ui2 :is(input:not([type=range]),select,textarea){border-radius:14px;transition:border-color .2s,box-shadow .2s}
html.ui2 :is(input:not([type=range]),select,textarea):focus{outline:0;border-color:#8fe4ff;box-shadow:0 0 0 3px #4ac8ff40}
html.ui2 input[type=range]{accent-color:var(--acc,#8b6bff)}
html.ui2 :is(#share,#mute){background:#1c1840cc;border:1px solid #ffffff2b;box-shadow:0 4px 12px #0006}
/* 画面の切り替えと表示の動き */
html.ui2 [data-view]:not(.off){animation:ui2in .26s ease-out}
html.ui2 :is(#detail,#spanel) .dbox{animation:ui2pop .26s cubic-bezier(.25,1.35,.5,1)}
html.ui2 #battle :is(.npc,.bmode){animation:ui2in .3s ease-out}
@keyframes ui2in{from{opacity:0}}
@keyframes ui2pop{from{opacity:0;scale:.9}}
html.ui2.lite :is([data-view],.dbox,.npc,.bmode){animation:none!important}
html.ui2.lite #tabs button::before{transition:none}
@media (prefers-reduced-motion:reduce){html.ui2 *{transition-duration:0s!important}}
</style>
'''
tabs=''.join(f'html.ui2 #tabs [data-tab={k}]{{--ic:{icon(v)}}}\n' for k,v in I.items())
css=css.replace('TABICONS\n',tabs)
assert s.count('<html lang="ja">')==1;s=s.replace('<html lang="ja">','<html lang="ja" class="ui2">')
i=s.rindex('</body>') if '</body>' in s else len(s)
s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
