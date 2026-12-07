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
        print(await J("[FRIEND['85'],posOf('83'),posOf('85')]"))
        for i in (82,84):
            await J("(()=>{const o=el('div','omen');o.id='tst';o.style.setProperty('--c','#ffd700');o.append(el('div','ocut',`<img src=\"${IMG[C[%d][1]]}\"${posAttr(C[%d][1])}><strong>超激アツ！！</strong>`));document.body.append(o)})()"%(i,i))
            await pg.wait_for_timeout(1200); await pg.screenshot(path='c%da.png'%i); await J("document.getElementById('tst').remove()")
            await J("void cutin([cutRow('me',%d,'勝負')],true,60000)"%i)
            await pg.wait_for_timeout(100); await J("document.getElementById('cutin').getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=30000})")
            await pg.wait_for_timeout(1200); await pg.screenshot(path='c%db.png'%i); await J("document.getElementById('cutin').remove()")
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
