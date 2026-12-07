import asyncio,re
from playwright.async_api import async_playwright
exec(open('check.py').read().split('async def main')[0]) if False else None
src=open('check.py').read()
launch=re.search(r'launch\(.*\)',src).group(0)
async def main():
    async with async_playwright() as p:
        b=await eval('p.chromium.'+launch)
        cx=await b.new_context(viewport={'width':375,'height':720})
        async def h(route):
            u=route.request.url
            if u.startswith('https://hoshikuzu-games.github.io/monster-card/'): return await route.fulfill(path='/home/claude/hikkoshi/index.html',content_type='text/html')
            if u.startswith('https://lomxgame.github.io/monster-card/'):
                rest=u.split('monster-card/')[1].split('#')[0].split('?')[0]
                if not rest: return await route.fulfill(path='/home/claude/hoshi/index.html',content_type='text/html')
                return await route.fulfill(path='/home/claude/hoshi/'+rest)
            await route.abort()
        await cx.route('**/*',h)
        pg=await cx.new_page(); errs=[]; dl=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        async def dlg(d): dl.append(d.message); await d.accept()
        pg.on('dialog',lambda d:asyncio.ensure_future(dlg(d)))
        OLD='https://hoshikuzu-games.github.io/monster-card/';NEW='https://lomxgame.github.io/monster-card/'
        ready="typeof cloud!=='undefined'"
        # 昔: データなし → 新へ
        await pg.goto(OLD); await pg.wait_for_url(NEW,timeout=90000); await pg.wait_for_function(ready,timeout=90000); print('empty ok',pg.url)
        # 新で少し遊んだ状態
        await pg.evaluate("(()=>{own={1:1};saveOwn();stats.pt=5;saveStats()})()")
        await pg.goto(OLD.replace('monster-card/','monster-card/?x'),wait_until='domcontentloaded') if False else None
        # 昔のサイトにセーブを入れる
        pg2=await cx.new_page()
        await pg2.add_init_script("if(location.hostname==='hoshikuzu-games.github.io'&&!sessionStorage.s){sessionStorage.s=1;localStorage.setItem('hoshi2',JSON.stringify({own:{1:3,2:1,95:2},lv:{1:2},used:{},aw:{}}));localStorage.setItem('hoshi2stats',JSON.stringify({pt:7777,look:{}}));localStorage.setItem('hoshi_net',JSON.stringify({name:'たろう😀'}))}")
        pg2.on('pageerror',lambda e:errs.append(str(e)[:200])); pg2.on('dialog',lambda d:asyncio.ensure_future(dlg(d)))
        await pg2.goto(OLD); await pg2.wait_for_timeout(800)
        if pg2.url.startswith(NEW): print('redirected without data?')
        await pg2.screenshot(path='mv.png')
        await pg2.click('#go'); await pg2.wait_for_url(NEW+'**',timeout=90000); await pg2.wait_for_function(ready,timeout=90000); await pg2.wait_for_timeout(2500)
        print(await pg2.evaluate("[location.hash,Object.keys(own).join(),own[1],stats.pt,JSON.parse(localStorage.hoshi_net).name,!!localStorage.hoshi_premove]"))
        print(dl)
        # 偽のリンクからは取り込まない
        dl.clear()
        await pg2.goto('about:blank'); await pg2.goto(NEW+'#move=eyJob3NoaTIiOiJ7fSJ9',wait_until='domcontentloaded'); await pg2.wait_for_function(ready,timeout=90000)
        print('nofrom',await pg2.evaluate("[stats.pt>=7777,Object.keys(own).length]"),dl)
        print('errors',errs[:5]); await b.close()
asyncio.run(main())
