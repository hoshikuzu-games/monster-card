import asyncio,functools,threading,http.server,json,re
from playwright.async_api import async_playwright
names=[l.split('|')[0] for l in re.search(r'`\n(.*?)`',open('/home/claude/tools/fps/arms/models.js',encoding='utf-8').read(),re.S).group(1).strip().split('\n')]
ix=lambda n:names.index(n)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=1.5,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
        async def r(x):
            u=x.request.url
            if u.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("for(let i=0;i<30;i++)own[i]=1;FPS.open()");await pg.wait_for_timeout(800)
        gs=[('AA-12',3),('M870'if 0 else '870ポンプ',0),('AK-12',2),('バレットM82',4),('M29マグナム',2),('MG42',3)]
        L=[]
        for k,(n,r) in enumerate(gs):
            m=ix(n);L.append({'id':'t%d'%k,'t':None,'r':r,'a':[],'n':n,'m':m})
        await J("(L=>{const g=FPS.G();g.list=L.map(x=>({...x,t:x.n==='AA-12'?'asg':x.n==='870ポンプ'?'shot':x.n==='AK-12'?'ar':x.n==='バレットM82'?'snipe':x.n==='M29マグナム'?'revolver':'lmg',a:[['power',20]]}));g.eq=['t0','t3'];FPS.G().seq=9;stats.pt=99999})(%s)"%json.dumps(L))
        async def tab(n):
            await J("n=>{[...document.querySelectorAll('#fps nav button')].find(b=>b.textContent===n).click()}",n);await pg.wait_for_timeout(700)
        await tab('武器庫');await pg.screenshot(path='w1.png')
        await tab('銃ガチャ');await J("document.querySelector('#fps .fgo.gold').click()");await pg.wait_for_timeout(300);await J("document.querySelector('#fps .fgo.gold').click()");await pg.wait_for_timeout(2500);await pg.screenshot(path='w2.png')
        await J("[...document.querySelectorAll('button,div')].find(b=>/SKIP/.test(b.textContent)&&b.children.length<3)?.click()");await pg.wait_for_timeout(1500);await pg.screenshot(path='w2b.png')
        for _ in range(12):
            await J("document.querySelector('.fgacha,.gacha,#fps [class*=gsh]')?.click();[...document.querySelectorAll('button')].filter(b=>/閉じる|とじる|OK|もどる|戻る/.test(b.textContent)&&!b.classList.contains('fx')).forEach(b=>b.click())")
            await pg.wait_for_timeout(400)
        await J("document.querySelectorAll('body > div').forEach(d=>{if(d.className&&/gs|gacha|gsh|ov/.test(d.className))d.remove()})")
        await tab('お絵描き');await J("[...document.querySelectorAll('#fps .fseg button')].find(b=>b.textContent==='フルオートショットガン').click()");await pg.wait_for_timeout(300)
        await J("[...document.querySelectorAll('#fps .fseg button')].find(b=>b.textContent.startsWith('下絵')).click()");await pg.wait_for_timeout(500);await pg.screenshot(path='w3.png')
        await tab('出撃');await J("FPS.G().mode=0;FPS.G().map=0");await J("FPS.start()")
        await pg.wait_for_timeout(9000);await pg.screenshot(path='w4.png',timeout=150000)
        print(await J("(()=>{const s=FPS.state;const w=s.me.guns[s.me.cur];return [w.gun.n,w.gun.t,w.s.dmg,w.s.mag,w.s.rps]})()"),errs);await b.close()
asyncio.run(main())
