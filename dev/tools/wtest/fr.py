import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    print(J("C.length"),J("C.slice(-5).map(c=>c.slice(0,3).join(':'))"),J("[111,112,113].map(k=>!!IMG[k])"))
    J("document.getElementById('tut')?.remove()")
    J("for(const i of [C.length-4,C.length-3,C.length-2,C.length-1])own[i]=1;saveStats&&saveStats()")
    J("document.querySelector('#tabs [data-tab=book]')?.click()");pg.wait_for_timeout(1500)
    J("window.scrollTo(0,document.body.scrollHeight)");pg.wait_for_timeout(800);pg.screenshot(path='fr0.png')
    print(J("document.querySelectorAll('#book .card, #book [data-i]').length"),errs)
    b.close()
