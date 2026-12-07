import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500)
    pg.evaluate("stats.pt=99999;stats.skip=false;stats.set=stats.set||{};stats.set.spd=1")
    for k in range(4):
        # 直前にnext()を呼んでからすぐ開封
        pg.evaluate("window.next&&window.next()");
        pg.evaluate("document.getElementById('auto').click()")
        pg.wait_for_timeout(3500)
        print(k,pg.evaluate("[state,$('shop').hidden,$('show').hidden,$('show').childElementCount,$('result').hidden]"))
        for i in range(12):
            pg.evaluate("document.getElementById('show').click()");pg.wait_for_timeout(120)
        pg.wait_for_timeout(600)
        print(' end',pg.evaluate("[state,$('shop').hidden,$('show').hidden,$('result').hidden,$('again').hidden]"))
        pg.evaluate("if(!$('again').hidden)$('again').click()");pg.wait_for_timeout(1200)
    print(errs);b.close()
