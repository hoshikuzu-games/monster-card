import asyncio,base64
from playwright.async_api import async_playwright
d='/home/claude/tools/prun/promo/'
u=lambda n:'data:image/png;base64,'+base64.b64encode(open(d+n+'.png','rb').read()).decode()
css='''*{margin:0;box-sizing:border-box}body{width:1200px;height:1500px;overflow:hidden;font-family:system-ui,sans-serif;color:#fff;background:#0b0b12;position:relative;font-style:italic;font-weight:900}
.bg{position:absolute;inset:0;background:repeating-linear-gradient(-45deg,#ffffff08 0 18px,#0000 18px 36px),radial-gradient(circle at 50% 20%,#2c2270,#0b0b12 70%)}
.tag{position:absolute;left:50px;top:42px;background:#d8ff2e;color:#000;font-size:44px;padding:6px 30px;transform:skewX(-10deg)}
h1{position:absolute;left:0;right:0;top:140px;text-align:center;font-size:92px;line-height:1.15;white-space:nowrap}h2{position:absolute;left:0;right:0;top:270px;text-align:center;font-size:52px;color:#d8ff2e;white-space:nowrap}
.ph{position:absolute;width:505px;border:8px solid #fff;border-radius:38px;overflow:hidden;box-shadow:0 30px 70px #000a}.ph img{display:block;width:100%}
.foot{position:absolute;left:0;right:0;bottom:0;height:90px;background:#d8ff2e;color:#000;display:flex;align-items:center;justify-content:center;font-size:42px}
.lab{position:absolute;font-size:34px;padding:6px 24px;background:#000;border:3px solid #d8ff2e;transform:skewX(-10deg);white-space:nowrap}
.pn{position:absolute;width:535px;border:6px solid #111;box-shadow:0 30px 70px #000a}.pn img{display:block;width:100%}'''
a=f'''<div class="bg"></div><div class="tag">UPDATE!</div><h1>FPS「STAR SHOOTER」</h1><h2>オンライン1対1 ＆ ランキング登場！</h2>
<div class="ph" style="left:62px;top:355px;transform:rotate(-2.5deg)"><img src="{u('game1')}"></div>
<div class="ph" style="left:630px;top:385px;transform:rotate(2.5deg)"><img src="{u('online')}"></div>
<div class="lab" style="left:90px;top:1335px">カードキャラで撃ち合う！</div><div class="lab" style="left:700px;top:1345px">部屋番号で友達と対戦</div><div class="foot">#ほしくず召喚録</div>'''
b=f'''<div class="bg"></div><div class="tag">UPDATE!</div><h1>完凸の、その先へ。</h1><h2>覚醒ページ ▶ 神化ページが解放！</h2>
<div class="pn" style="left:40px;top:430px;border-color:#4ff0ff;transform:rotate(-2deg)"><img src="{u('aw')}"></div>
<div class="pn" style="left:625px;top:520px;border-color:#ffd23d;transform:rotate(2deg)"><img src="{u('god')}"></div>
<div class="lab" style="left:90px;top:1270px;border-color:#4ff0ff">◆ 覚醒を10段階</div><div class="lab" style="left:735px;top:1340px;border-color:#ffd23d">✦ 極めると神化</div><div class="foot">#ほしくず召喚録</div>'''
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1200,'height':1500})
        for n,h in (('hoshikuzu_1_fps',a),('hoshikuzu_2_awaken',b)):
            await pg.set_content(f'<meta charset="utf-8"><style>{css}</style><body>{h}');await pg.wait_for_timeout(800);await pg.screenshot(path=d+n+'.png')
        await br.close()
asyncio.run(main())
