import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("(()=>{const S=INC.state;S.pk=1e40;S.run=1e40;S.all=1e40;INC.calc()})()")
    J("document.querySelector('#inc [data-t=tree]').click()");pg.wait_for_timeout(1200)
    print(J("!!document.querySelector('#inc .trfull')"))
    J("document.querySelector('#inc [data-all]').click()");pg.wait_for_timeout(800)
    pg.screenshot(path='tf1.png')
    J("(()=>{const c=document.querySelector('#inc .trn.ok')||document.querySelector('#inc .trn.av');c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerId:1,clientX:5,clientY:5}));c.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerId:1}))})()");pg.wait_for_timeout(500)
    pg.screenshot(path='tf2.png')
    J("document.querySelector('#inc .trx').click()");pg.wait_for_timeout(1500)
    print(J("!!document.querySelector('#inc .trfull')"),errs)
    pg.screenshot(path='tf3.png');b.close()
