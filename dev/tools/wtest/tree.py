import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("(()=>{const S=INC.state;S.pk=1e80;S.run=1e80;S.all=1e80;INC.calc()})()")
    J("for(let i=0;i<10;i++)INC.buyGen(i,\"max\")");c0=J("INC.M.cps")
    J("document.querySelector('#inc [data-t=tree]').click()");pg.wait_for_timeout(700)
    J("document.querySelector('[data-all]').click()");pg.wait_for_timeout(500)
    print(J("INC.state.tr"),J("INC.M.cps/%s"%c0),errs)
    J("document.querySelector('#inc [data-b=\"9\"]').click()");pg.wait_for_timeout(500)
    pg.screenshot(path='tree.png')
    J("(()=>{const S=INC.state;S.pk=1e290;S.all=1e290;S.run=1e290;INC.calc()})()")
    for b_ in range(10):
        J(f"document.querySelector('#inc [data-b=\"{b_}\"]').click()");pg.wait_for_timeout(250);J("document.querySelector('[data-all]').click()");pg.wait_for_timeout(250)
    print(J("INC.state.tr"),errs)
    b.close()
