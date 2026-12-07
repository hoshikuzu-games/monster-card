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
        await pg.click('#tabs button[data-tab=look]'); await pg.wait_for_timeout(500)
        el=pg.locator('[data-look="space:blackhole"]'); await el.scroll_into_view_if_needed(); await pg.screenshot(path='lk.png')
        await el.click(); await pg.wait_for_timeout(1800); await pg.screenshot(path='pv_bh.png')
        await J("document.querySelector('#spaceclose').click()"); await pg.wait_for_timeout(600)
        print('preview closed',await J("[inSpace(),!!document.querySelector('#space'),lookNow('space')]"))
        for k in ('galaxy','star','earth'):
            await J("previewSpace('%s')"%k); await pg.wait_for_timeout(1800); await pg.screenshot(path='pv_%s.png'%k)
            await J("document.querySelector('#spaceclose').click()"); await pg.wait_for_timeout(600)
        await pg.click('#tabs button[data-tab=gacha]')
        for k in ('blackhole','star','galaxy'):
            await J("stats.look={...stats.look,space:'%s'};stats.mode=1;stats.skip=false;stats.queue=[C.findIndex(c=>c[2]==='SR')];showSkip();applyLook();build()"%k); await pg.wait_for_timeout(700)
            await J("window.grab=null;void burst()")
            n=0;outshot=0
            for i in range(80):
                await pg.wait_for_timeout(350)
                v=await J("[$('msg').textContent,!!standing,!!$('show').querySelector('#big')?.onclick&&!document.body.classList.contains('charging')&&at===1,SPACE.kind]")
                if i==9: await pg.screenshot(path='%s_a.png'%k)
                if v[1] and v[0]=='' and i>14 and outshot<5: await pg.screenshot(path='%s_o%d.png'%(k,outshot)); outshot+=1
                if v[2]: break
            await pg.wait_for_timeout(1500); await pg.screenshot(path=k+'_z.png'); print(k,v,i)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
