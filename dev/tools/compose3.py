import asyncio,base64,re
from playwright.async_api import async_playwright
d='/home/claude/tools/prun/promo/'
u=lambda n:'data:image/png;base64,'+base64.b64encode(open('/home/claude/tools/clvt/'+n+'.png','rb').read()).decode()
css=re.search(r"css='''(.*?)'''",open('/home/claude/tools/'+'compose2.py' if False else '/home/claude/tools/compose.py').read(),re.S).group(1)
def page(h1,h2,img,l):
    return f'<div class="bg"></div><div class="tag">UPDATE!</div><h1>{h1}</h1><h2>{h2}</h2><div class="ph" style="left:337px;top:365px;width:526px;height:1000px;border-color:#7dffb0"><img src="{u(img)}"></div><div class="lab" style="left:{l[1]}px;top:1320px">{l[0]}</div><div class="foot">#ほしくず召喚録</div>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1200,'height':1500})
        for n,h in (('5_level',page('カードレベル登場！','引くだけで自動レベルアップ⬆️','lv_open',('力もHPもぐんぐん成長！',330))),('6_nolimit',page('レベル上限なし♾️','推しをどこまでも育てよう','lv_detail',('枚数がたまれば確定でUP',335)))):
            await pg.set_content(f'<style>{css}</style>{h}'); await pg.wait_for_timeout(800); await pg.screenshot(path=d+f'hoshikuzu_{n}.png')
        await b.close()
asyncio.run(main())
