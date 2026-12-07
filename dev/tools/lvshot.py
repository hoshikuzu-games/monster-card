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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=3,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1');if(!localStorage.getItem('hoshi2'))localStorage.setItem('hoshi2',JSON.stringify({own:{57:5,60:9,29:14,27:5,48:2},lv:{},used:{},aw:{}}))}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("stats.skip=1;stats.queue=[57,60,29,27,48];stats.pack='normal';stats.unlocked[5]=1;stats.mode=5;stats.pt=5000;saveStats();build()"); await pg.wait_for_timeout(800)
        await J("$('auto').click()")
        for n in range(80):
            if await J("state==='done'"): break
            await pg.wait_for_timeout(1000); await J("document.getElementById('show')?.click();document.querySelectorAll('#zshow,#cut').forEach(x=>x.click())")
        await pg.wait_for_timeout(5000)
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove());scrollTo(0,0)"); await pg.wait_for_timeout(500); await pg.screenshot(path='lv_open.png')
        print(await J("JSON.stringify([state,got,openNote,document.querySelectorAll('#new .rlv').length])"))
        await J("stats.xp[60]=1290;saveStats();setTab('book')"); await pg.wait_for_timeout(600)
        await pg.set_viewport_size({'width':375,'height':760})
        await J("showDetail(60)"); await pg.wait_for_timeout(2500)
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove());const q=document.querySelector('#detail .clvbox');let p=q.parentElement;while(p&&!(p.scrollHeight>p.clientHeight+5&&/auto|scroll/.test(getComputedStyle(p).overflowY)))p=p.parentElement;if(p)p.scrollTop+=q.getBoundingClientRect().bottom-740")
        await pg.wait_for_timeout(800); await pg.screenshot(path='lv_detail.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
