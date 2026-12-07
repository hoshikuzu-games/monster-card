import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);J=pg.evaluate
    J("document.getElementById('tut')?.remove()")
    J("(()=>{const i=C.findIndex(c=>c[1]==='106');own[i]=1;showDetail(i)})()");pg.wait_for_timeout(1500)
    print(J("(()=>{const d=document.querySelector('#detail .dbox dl'),b=document.querySelector('#detail .dbox').getBoundingClientRect();return [d.scrollWidth,d.clientWidth,b.width,[...d.children].map(c=>{const r=c.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),Math.round(r.top)]})]})()"),errs)
    pg.screenshot(path='dt.png');b.close()
