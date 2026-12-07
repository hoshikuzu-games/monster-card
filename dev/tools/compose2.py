import asyncio,base64
from playwright.async_api import async_playwright
d='/home/claude/tools/lpr/';o='/home/claude/tools/prun/promo/'
u=lambda n:'data:image/png;base64,'+base64.b64encode(open(d+n+'.png','rb').read()).decode()
src=open('/home/claude/tools/compose.py').read();css=src[src.index("css='''")+7:src.index("'''\na=f")]
face=lambda n,x,y,t,rot:f'<div style="position:absolute;left:{x}px;top:{y}px;width:490px;border:8px solid #fff;border-radius:30px;overflow:hidden;transform:rotate({rot}deg);box-shadow:0 20px 50px #000a"><img style="display:block;width:100%" src="{u(n)}"></div><div class="lab" style="left:{x+110}px;top:{y+440}px;border-color:#ff8ab8">{t}</div>'
a=f'''<div class="bg"></div><div class="tag" style="background:#ff8ab8">UPDATE!</div><h1>店員ミオ、照れる。</h1><h2 style="color:#ffb3d1">親密度はLv.999まで！反応もいろいろ</h2>
{face('m1',75,355,'びっくり！',-2)}{face('m3',635,365,'にっこり赤面',2)}{face('m4',75,865,'照れ照れ…',2)}{face('m5',635,877,'うるうる',-2)}<div class="foot" style="background:#ff8ab8">#ほしくず召喚録</div>'''
b=f'''<div class="bg"></div><div class="tag">UPDATE!</div><h1>ガチャも超進化！</h1><h2>銃ガチャ新演出 ＆ キラキラアップ</h2>
<div class="ph" style="left:70px;top:360px;width:500px;transform:rotate(-2.5deg)"><img src="{u('gun')}"></div>
<div style="position:absolute;left:610px;top:520px;width:550px;border:6px solid #ffd23d;border-radius:24px;overflow:hidden;background:#17133a;padding:14px 8px;transform:rotate(2deg);box-shadow:0 20px 50px #000a"><img style="display:block;width:100%" src="{u('chips')}"></div>
<div style="position:absolute;left:610px;width:550px;top:960px;text-align:center;font-size:56px;line-height:1.5">✨キラ <span style="color:#ffd23d">60%</span><br>🌈キラキラ <span style="color:#ff8ab8">45%</span></div>
<div class="lab" style="left:130px;top:1335px">立体の銃が回って登場！</div><div class="lab" style="left:700px;top:1220px">新パック2種類</div><div class="foot">#ほしくず召喚録</div>'''
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1200,'height':1500})
        for n,h in (('hoshikuzu_3_mio',a),('hoshikuzu_4_gacha',b)):
            await pg.set_content(f'<meta charset="utf-8"><style>{css}</style><body>{h}');await pg.wait_for_timeout(800);await pg.screenshot(path=o+n+'.png')
        await br.close()
asyncio.run(main())
