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
        await J("""(()=>{window.grab=[];const o=Element.prototype.animate;Element.prototype.animate=function(k,op){const a=o.call(this,k,op);if(this.id==='pack'&&Array.isArray(k)&&/translateX\\(-?[0-9.]+px\\) scale\\(1\\.[67]/.test(k[0].transform+k.at(-1).transform)){a.pause();window.grab.push(a)}return a}})()""")
        await J("stats.mode=1;stats.skip=false;stats.queue=[1];showSkip();build()"); await pg.wait_for_timeout(700)
        await J("void burst()")
        for idx,name in ((0,'in'),(1,'out')):
            for i in range(60):
                await pg.wait_for_timeout(300)
                if await J("grab.length>%d"%idx): break
            for j,f in enumerate((.3,.5,.72,.9)):
                await J("grab[%d].currentTime=grab[%d].effect.getTiming().duration*%f"%(idx,idx,f)); await pg.wait_for_timeout(500); await pg.screenshot(path='%s%d.png'%(name,j))
            await J("grab[%d].currentTime=grab[%d].effect.getTiming().duration*.3"%(idx,idx))
            print(name,await J("[getComputedStyle($('pack')).transform,grab[%d].playState,grab[%d].currentTime,JSON.stringify(grab[%d].effect.getKeyframes()[0]),$('pack').getAnimations().map(a=>[a.constructor.name,a.playState,a.animationName||JSON.stringify(a.effect.getKeyframes()[0]).slice(0,90)]),Math.round($('pack').getBoundingClientRect().left),$('pack').className,innerWidth]"%(idx,idx,idx)))
            await J("grab[%d].play()"%idx)
        await pg.wait_for_timeout(2500)
        print(await J("[grab.length,state,!!$('show').querySelector('#big').onclick,document.documentElement.scrollWidth]"))
        await pg.mouse.move(180,500); await pg.mouse.down()
        for x in (220,270,320,360,372):
            await pg.mouse.move(x,500); await pg.wait_for_timeout(30)
        await pg.mouse.up(); await pg.wait_for_timeout(1500)
        print('swipe',await J("[state,!!document.querySelector('.kickblock'),$('pack').style.opacity]"))
        await pg.screenshot(path='after.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
