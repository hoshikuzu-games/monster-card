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
        ctx=await b.new_context(viewport={'width':375,'height':720},has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("(()=>{for(let i=0;i<99;i++)own[i]=500;lv[98]=5;saveOwn();stats.kira={98:40};stats.bookGrid=true;saveStats()})()")
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        await pg.click('#tabs button[data-tab=book]'); await pg.wait_for_timeout(1000)
        S="JSON.stringify([own[98],lv[98],aw[98]||0,godOf(98),cpow(98),canAw(98),canGod(98)])"
        print('start',await J(S))
        await J("Math.random=()=>0;showDetail(98)"); await pg.wait_for_timeout(800)
        for k in range(5): await J("merge(98,0)")
        await J("redetail(98)"); await pg.wait_for_timeout(500)
        await J("Math.random=()=>.999"); await pg.click('#detail .daw'); await pg.wait_for_timeout(3900); await pg.screenshot(path='p_fail.png'); await pg.wait_for_timeout(1500); print('aw fail',await J(S))
        await J("Math.random=()=>0"); await pg.click('#detail .daw'); await pg.wait_for_timeout(5000); print('aw ok',await J(S))
        await J("(()=>{while(awakenOnce(98));upDone();redetail(98)})()"); await pg.wait_for_timeout(500)
        await J("Math.random=()=>.999"); await pg.click('#detail .dgod'); await pg.wait_for_timeout(5000); print('god fail',await J(S))
        await J("document.querySelector('#detail .godbox').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(800); await pg.screenshot(path='p_god.png')
        await J("Math.random=()=>0"); await pg.click('#detail .dgod'); await pg.wait_for_timeout(5000); print('god ok',await J(S))
        await J("document.getElementById('detail').remove()")
        await J("(()=>{lv[0]=10;let k=0;Math.random=()=>(k++%2)?0:.999;shopOpen()})()"); await pg.wait_for_timeout(800)
        await J("document.querySelector('[data-k=allaw]').click()"); await pg.wait_for_timeout(300); await J("document.querySelector('[data-k=allaw]').click()"); await pg.wait_for_timeout(1500); print('shop',await J("[(document.body.innerText.match(/覚醒 成功\\d+回・失敗\\d+回/)||[''])[0],aw[0],own[0]]"))
        await J("(()=>{document.getElementById('detail')?.remove();document.querySelector('#tabs [data-tab=rates]')?.click()})()"); await pg.wait_for_timeout(1000); await J("[...document.querySelectorAll('#table table')].find(t=>t.textContent.includes('神化'))?.scrollIntoView({block:'center'})"); await pg.wait_for_timeout(600); await pg.screenshot(path='p_rate.png')
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(2000); print('reload',await J(S),await J("NETV"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
