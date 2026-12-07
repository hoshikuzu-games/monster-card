import sys,asyncio,functools,threading,http.server,time,subprocess
from playwright.async_api import async_playwright
root=sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        for name,idx in (('LR',82),('SECRET',81)):
            ctx=await b.new_context(viewport={'width':375,'height':720},record_video_dir='rv',record_video_size={'width':375,'height':720})
            t0=time.time(); pg=await ctx.new_page(); J=pg.evaluate
            await pg.route('**/*',lambda r:asyncio.ensure_future(r.continue_() if r.request.url.startswith((base,'data:')) else r.abort()))
            await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
            await J("stats.queue=[%d];stats.pack='normal';stats.skip=false;showSkip();build()"%idx); await pg.wait_for_timeout(1500)
            start=time.time()-t0
            await J("$('auto').click()")
            for k in range(80):
                await pg.wait_for_timeout(500)
                if await J("$('msg').textContent.includes('タップで次へ')&&!document.querySelector('#glass')&&document.querySelector('#big')?.dataset.r===C[%d][2]"%idx): break
            await pg.wait_for_timeout(4000)
            end=time.time()-t0
            v=pg.video; await ctx.close(); path=await v.path()
            r=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,start-1)),'-to',str(end),'-i',path,'-c:v','libx264','-pix_fmt','yuv420p','-vf','scale=374:720',f'{name}.mp4'],capture_output=True,text=True)
            print(name,r.returncode,r.stderr[:300],end-start)
        await b.close()
asyncio.run(main())
