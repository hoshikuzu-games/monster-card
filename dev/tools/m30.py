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
        await J("stats.pt=2000;stats.mode=1;stats.unlocked={3:1,5:1,10:1};delete stats.unlocked[30];showModes();build()"); await pg.wait_for_timeout(600)
        await pg.screenshot(path='m1.png')
        await pg.locator('#modes button').nth(4).click(); await pg.wait_for_timeout(900)
        print('unlock',await J("[stats.mode,stats.pt,got.length,[...$('modes').children].map(b=>b.textContent).join('/')]"))
        await pg.screenshot(path='m2.png')
        await J("stats.skip=true;showSkip();build()"); await pg.wait_for_timeout(500); await J("void burst()"); await pg.wait_for_timeout(2500)
        print('skip30',await J("[state,$('new').children.length,$('msg').textContent,document.documentElement.scrollWidth]")); await pg.screenshot(path='m3.png')
        await J("stats.skip=false;showSkip();build()"); await pg.wait_for_timeout(500); await J("void burst()")
        for i in range(260):
            await pg.wait_for_timeout(250)
            v=await J("[state,at,!!$('show').querySelector('#big,.lrhold')?.onclick]")
            if v[0]=='done': break
            if v[2]: await J("void $('show').querySelector('#big,.lrhold').onclick()")
            else: await J("document.querySelector('.omen')?.onclick?.()")
        print('real30',v,await J("$('new').children.length"))
        # きせかえから選んだ時の試し見
        await J("build()"); await pg.click('#tabs button[data-tab=look]'); await pg.wait_for_timeout(400)
        el=pg.locator('[data-look="space:blackhole"]'); await el.scroll_into_view_if_needed(); await el.click()
        for i,w in enumerate((300,1200,2500)):
            await pg.wait_for_timeout(w); await pg.screenshot(path='pc%d.png'%i)
        print(await J("[SPACE.kind,document.querySelectorAll('#space').length,[...document.querySelectorAll('body *,html>*')].filter(e=>getComputedStyle(e).position==='fixed'&&+getComputedStyle(e).opacity>0&&getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().height>500).map(e=>e.tagName+'#'+e.id+'.'+e.className+' z'+getComputedStyle(e).zIndex)]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
