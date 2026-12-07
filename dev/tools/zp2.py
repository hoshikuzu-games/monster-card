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
        i=5
        await J("window.I=C.findIndex((c,i)=>c[2]==='R'&&IMG[c[1]]);own[I]=400;lv[I]=9;stats.kira={};saveOwn();saveStats();Math.random=()=>0.001;showDetail(I)")
        P="document.querySelector('#detail .zpanel')"
        state="JSON.stringify([lv[I],aw[I]||0,stats.god?.[I]||0,"+P+".className,!!document.getElementById('zturn'),document.getElementById('detail').scrollTop])"
        see="document.querySelector('#detail').scrollTop+="+P+".getBoundingClientRect().top-12"
        await J("document.querySelector('#detail .dmerge').click()")
        await pg.wait_for_selector('#zfx',timeout=60000); await pg.wait_for_timeout(900)
        await J("window.st=setTimeout;document.getElementById('zfx').click();new Promise(r=>{const o=new MutationObserver(()=>{const z=document.getElementById('zturn');if(z){o.disconnect();z.remove=()=>{};z.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=800});r()}});o.observe(document.body,{childList:true})})")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='t_aw.png')
        await J("delete document.getElementById('zturn').remove;document.getElementById('zturn').remove();aw[I]=9;redetail(I);document.querySelector('#detail .daw').click()")
        await pg.wait_for_selector('#zfx',timeout=60000); await pg.wait_for_timeout(900)
        await J("document.getElementById('zfx').click();new Promise(r=>{const o=new MutationObserver(()=>{const z=document.getElementById('zturn');if(z){o.disconnect();z.remove=()=>{};z.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=800});r()}});o.observe(document.body,{childList:true})})")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='t_god.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
