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
        await J("(()=>{for(const i of [1,2,3,4,57,82])own[i]=3;stats.kira={1:2,2:1,57:1,82:1};stats.kira2={2:1,82:1};saveOwn();saveStats()})()")
        await pg.click('#tabs button[data-tab=book]'); await pg.wait_for_timeout(2500)
        S="[bookKind(),$('num').textContent,$('book').hidden,$('rackwrap').hidden,[...$('book').querySelectorAll('.c[data-i]')].length,$('book').querySelectorAll('.kfx').length,$('book').querySelectorAll('.kshine').length]"
        print('normal',await J(S)); await pg.screenshot(path='b0.png')
        await pg.click('#booktabs button[data-k="1"]'); await pg.wait_for_timeout(1000); print('kira',await J(S)); await pg.screenshot(path='b1.png')
        async def swipe(dx):
            await J("scrollTo(0,0)"); await pg.wait_for_timeout(2500); bb=await pg.locator("#book").bounding_box(); y=min(560,bb["y"]+120)
            print("at",round(y),await J("(()=>{const e=document.elementFromPoint(190,%d);return [e.tagName,e.className,e.closest('[data-view]')?.dataset.view,scrollY,bookKind()]})()"%y)); await J("window.ev=[];window.evon||(window.evon=1,['pointerdown','pointermove','pointercancel','pointerup','dragstart'].forEach(n=>addEventListener(n,e=>ev.push(n[7]||n),true)))"); await pg.mouse.move(190,y); await pg.mouse.down()
            for k in range(1,7):
                await pg.mouse.move(190+dx*k/6,y+k); await pg.wait_for_timeout(25)
            await pg.mouse.up(); await pg.wait_for_timeout(900); print("ev",await J("ev.join()"),await J("bookKind()"))
        await swipe(-150); print('swipe left',await J(S),await J("!!document.querySelector('#detail')")); await pg.screenshot(path='b2.png')
        c=pg.locator('#book .c[data-i]').first; await c.click(); await pg.wait_for_timeout(900); print('detail kk',await J("!!document.querySelector('#detail .kfx.k2')")); await pg.screenshot(path='b3.png'); await J("document.querySelector('#detail').remove()")
        await swipe(150); await swipe(150); print('swipe back',await J(S),await J("!!document.querySelector('#detail')"))
        await J("$('book').hidden&&$('bookmode').click()"); await pg.wait_for_timeout(500); await swipe(-150); print('from grid',await J(S))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
