import asyncio,base64,re
from playwright.async_api import async_playwright
d='/home/claude/tools/prun/promo/'
u=lambda n:'data:image/png;base64,'+base64.b64encode(open('/home/claude/tools/r3d/'+n+'.png','rb').read()).decode()
css=re.search(r"css='''(.*?)'''",open('/home/claude/tools/'+'compose2.py' if False else '/home/claude/tools/compose.py').read(),re.S).group(1)
def two(h1,h2,a,b,la,lb):
    return f'<div class="bg"></div><div class="tag">UPDATE!</div><h1 style="font-size:80px">{h1}</h1><h2>{h2}</h2><div class="ph" style="left:62px;top:360px;transform:rotate(-2.5deg)"><img src="{u(a)}"></div><div class="ph" style="left:630px;top:390px;transform:rotate(2.5deg)"><img src="{u(b)}"></div><div class="lab" style="left:80px;top:1335px">{la}</div><div class="lab" style="left:690px;top:1345px">{lb}</div><div class="foot">#ほしくず召喚録</div>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1200,'height':1500})
        for n,h in (('17_replay',two('いつでも演出が見られる！','カード詳細の右上「🎬演出」ボタン','d18','d19','右上の演出ボタン','全カードで再生できる')),('18_ui',two('もっと遊びやすく！','引くボタンは上へ・くじはミオの前へ','d20','d21','開けるボタンが上に','くじの結果をミオが教える'))):
            await pg.set_content(f'<style>{css}</style>{h}'); await pg.wait_for_timeout(1000); await pg.screenshot(path=d+f'hoshikuzu_{n}.png')
        await b.close()
asyncio.run(main())
