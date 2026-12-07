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
        async def shot(n): await pg.screenshot(path=n,timeout=90000)
        await J("stats.romance={ends:{love:1},cur:null,clear:1};saveStats();romance.open()"); await W(800)
        await J("document.querySelector('#romance [data-a=album]').click();document.querySelector('#romance .ralbum .got').click()"); await W(2200)
        for n in range(40):
            if await J("romance.S.cur==='m'&&document.querySelector('#romance').dataset.bg==='store'&&romance.S.full.includes('まぶしい')"): break
            await J("romance.S.done&&romance.S.done();document.querySelector('#romance .rbox').click()"); await W(120)
        await J("romance.S.done()"); await W(2500); await shot('end.png')
        print(await J("JSON.stringify([document.querySelector('.rchar').getBoundingClientRect().toJSON(),document.querySelector('.rg').getBoundingClientRect().toJSON(),document.querySelector('.rchar').className,document.querySelector('.rchar').dataset])"))
        await J("romance.close();romance.open();document.querySelector('#romance [data-a=new]').click()"); await W(2200)
        await J("romance.S.queue=[['b','daypark',1],['m','昼の公園もいいですね。あ、月が出てる。','s,0,k']];romance.S.done&&romance.S.done();document.querySelector('#romance .rbox').click()"); await W(300); await J("romance.S.done()"); await W(2000); await shot('day.png')
        # ミニゲームを文字送り中に押しても止まらないこと
        await J("romance.S.queue=[['g','テストの説明文はわざと長くしておきます。これが流れている間にボタンを押します。',[['n','成功']],[['n','失敗']]]];document.querySelector('#romance .rbox').click()"); await J("document.querySelector('.rmini button').click()"); await W(2500)
        print('mini',await J("JSON.stringify([romance.S.cur,romance.S.full,!!document.querySelector('.rmini')])"))
        await J("romance.close()")
        print('lines',await J("JSON.stringify([5,6].map(t=>Object.fromEntries(['stare','talk','night','gift','invite'].map(k=>[k,mio.lines[t][k].length]))))"))
        print('persist',await J("localStorage.getItem('hoshi2stats').includes('romance')"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
