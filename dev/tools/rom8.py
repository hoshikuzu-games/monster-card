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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=2,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        W=pg.wait_for_timeout
        pg.set_default_timeout(90000)
        async def shot(n):
            try: await pg.screenshot(path=n,timeout=90000)
            except Exception: print('shotfail',n)
        await J("stats.fav=0;stats.romance={ends:{},cur:null,clear:0};saveStats();romance.open();document.querySelector('#romance [data-a=new]').click()"); await W(1900)
        for k,t,face,n in (('cafe','パンケーキ、半分こしませんか。','y,2','d5.png'),('hill','今日は、{n}さんの話を聞かせて。','s,1','d6.png')):
            await J("romance.S.queue=[['b','%s',1],['m','%s','%s']];romance.S.done();document.querySelector('#romance .rbox').click()"%(k,t,face)); await W(300); await J("romance.S.done&&romance.S.done()"); await W(2200); await shot(n)
        for ms,n in ((1900,'d8.png'),(7600,'d9.png')):
            await J("romance.memorial('hand',()=>{})"); await W(ms)
            await J("(()=>{const m=document.querySelector('.rmem'),p=m.querySelector('.mcap'),L=romance.MEM.hand.s[+m.dataset.cut||0][0];Object.defineProperty(p,'textContent',{get:()=>L,set:()=>{}});p.innerText=L})()"); await W(100); await shot(n); await J("document.querySelector('.rmem').remove();romance.S.mclear()")
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
