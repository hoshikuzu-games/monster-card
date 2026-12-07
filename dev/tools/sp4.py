import re,sys,subprocess,asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
root=sys.argv[1]
s=open(root+'/index.html',encoding='utf-8').read()
for i,m in enumerate(re.finditer(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)):
    open(f's{i}.js','w').write(m.group(1))
    r=subprocess.run(['node','--check',f's{i}.js'],capture_output=True,text=True); print('script',i,r.returncode,r.stderr[:500])
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(viewport={'width':375,'height':720})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(8000)
        print('boot left:',await pg.evaluate("!!document.querySelector('#boot')"))
        await pg.screenshot(path='top.png')
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        async def go(extra):
            await J("document.querySelector('#trial')?.classList.remove('off');build();"+extra+";showSkip();build()"); await pg.wait_for_timeout(600); await J("void burst()")
        # シークレット(単発): 自動で進めても蹴り飛ばしが出る
        await go("stats.mode=1;stats.skip=false;stats.queue=[SECRET]")
        last=None;shot=0
        for i in range(60):
            await pg.wait_for_timeout(700)
            v=await J("[state,!!document.querySelector('.kickblock'),!!document.querySelector('.enthroned'),!!document.querySelector('.autohint')]")
            if v!=last: print('K',i,v); last=v
            if v[1] and shot<3: await pg.screenshot(path='K%d.png'%shot); shot+=1
            if v[0]=='ready' and i>5: break
        # 10連: 最後のカードの自動クローズは一覧へ、一覧は10秒で閉じる
        await go("stats.mode=10;stats.unlocked={10:true};stats.paid={10:true};stats.skip=false;stats.queue=[1,2,3,4,5,6,7,8,9,C.findIndex(c=>c[2]==='SR')]")
        last=None
        for i in range(150):
            await pg.wait_for_timeout(700)
            v=await J("[state,at,got.length,!!document.querySelector('.autohint')]")
            if v[1]<10 and v[0]=='open': await J("void document.querySelector('#show #big')?.onclick?.()")
            if v!=last: print('T',i,v); last=v
            if v[0]=='done' and v[3]: await pg.screenshot(path='T.png')
            if v[0]=='ready' and i>5: break
        # 手で端まで切る(単発の結果カード)
        await go("stats.mode=1;stats.skip=false;stats.queue=[1]")
        for i in range(40):
            await pg.wait_for_timeout(500)
            if await J("at>=got.length&&!!$('show').querySelector('#big')?.onclick&&!document.body.classList.contains('charging')"): break
        await pg.mouse.move(180,500); await pg.mouse.down()
        for x in (140,100,60,30,5):
            await pg.mouse.move(x,480); await pg.wait_for_timeout(30)
        await pg.mouse.up(); await pg.wait_for_timeout(1500)
        print('swipe',await J("[state,!!document.querySelector('.kickblock'),inSpace()]"))
        await pg.screenshot(path='after.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
