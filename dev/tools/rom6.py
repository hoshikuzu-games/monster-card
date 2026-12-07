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
        await J("stats.fav=0;stats.romance={ends:{},cur:null,clear:0};saveStats();romance.open()"); await W(3000); await shot('d1.png'); print('gl',await J("[romance.M3.ok,document.querySelectorAll('#romance canvas').length,!!document.querySelector('.rchar.has3d')]"),flush=True)
        await J("document.querySelector('#romance [data-a=new]').click()"); await W(1900); await J("romance.S.done()"); 
        await pg.mouse.move(180,300); await pg.mouse.down(); await pg.mouse.move(40,260,steps=4); await W(1500); await shot('d2.png'); print('yawL',await J("romance.M3.st.yaw.toFixed(3)"))
        await pg.mouse.move(340,330,steps=4); await W(1500); await shot('d3.png'); print('yawR',await J("romance.M3.st.yaw.toFixed(3)"))
        f=await J("romance.S.full"); await pg.mouse.up(); await W(300); print('drag no advance',await J("romance.S.full")==f)
        await pg.mouse.click(180,300); await W(1500); print('tap advance',await J("romance.S.full")!=f)
        for k,face,n in (('rain','s,1','d4.png'),('cafe','y,2','d5.png'),('hill','t,1','d6.png'),('xmas','w,1','d7.png')):
            await J("romance.S.queue=[['b','%s',%d],['m','背景と表情の確認です。','%s']];romance.S.done();document.querySelector('#romance .rbox').click()"%(k,0 if k=='rain' else 1,face)); await W(300); await J("romance.S.done&&romance.S.done()"); await W(2200); await shot(n)
        await J("romance.memorial('hand',()=>{})"); await W(2600); await shot('d8.png'); await W(5000); await shot('d9.png'); await J("document.querySelector('.rmem .mclose').click()"); await W(1000)
        print('back',await J("[!!document.querySelector('.rstage .rchar.has3d'),!!document.querySelector('.rstage canvas.m3')]"))
        await J("romance.close()"); await W(500); await J("romance.open()"); await W(2000); print('reopen',await J("[!!document.querySelector('.rchar.has3d'),document.querySelectorAll('canvas.m3').length]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
