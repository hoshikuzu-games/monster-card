import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=3);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("stats.clerk='m';stats.fav=0");J("document.querySelector('#tabs [data-tab=shop]').click()");pg.wait_for_timeout(1800);J("document.getElementById('tut')?.remove()")
    sc=pg.query_selector('#store .scene')
    print(J("getComputedStyle(document.querySelector('#store .scene .m1')).transitionDuration"))
    J("(()=>{const s=document.querySelector('#store .scene');s.dataset.face='';s.removeAttribute('data-face')})()")
    for i,(mo,mt) in enumerate([('mSmile',''),('', '1'),('', '2'),('mO','')]):
        J("([mo,mt])=>{const s=document.querySelector('#store .scene');mo?s.dataset.mo=mo:s.removeAttribute('data-mo');mt?s.dataset.mouth=mt:s.removeAttribute('data-mouth')}",[mo,mt]);pg.wait_for_timeout(300)
        sc.screenshot(path=f'mouth{i}.png')
    print(errs);b.close()
