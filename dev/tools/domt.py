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
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        await J("(()=>{for(let i=0;i<99;i+=2)own[i]=2;stats.pt=12345;saveStats();setTab('battle');bStart(withDiff(NPCS2[0]),bestTeam(Object.keys(own).map(Number),cpow))})()")
        await pg.wait_for_timeout(10000)
        dom="(()=>{const out=[];(function w(e,d){if(d>4)return;out.push(' '.repeat(d)+e.tagName+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().replace(/\\s+/g,'.'):''));[...e.children].slice(0,7).forEach(c=>w(c,d+1))})(document.getElementById('%s'),0);return out.join('\\n')})()"
        print(await J(dom%'bfull'))
        await pg.click('#bfull .bmain') if await J("!!document.querySelector('#bfull .bmain')") else await pg.get_by_text('たたかう').click()
        await pg.wait_for_timeout(800); await pg.screenshot(path='bt_moves.png'); print(await J(dom%'bfull'))
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        print(await J(dom%'shop')); await J("setTab('ach')"); print(await J("document.querySelector('[data-view=ach]').innerHTML.slice(0,700)"))
        print(await J("[typeof levelOf,typeof expAt,typeof exp,bookN()]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
