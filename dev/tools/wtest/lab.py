import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()")
    J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("(()=>{const S=INC.state;S.pk=1e30;S.run=1e30;S.all=1e31;INC.calc()})()")
    for i in range(10):J(f"INC.buyGen({i},'max')")
    J("document.querySelector('#inc [data-t=lab]').click()");pg.wait_for_timeout(900)
    print(errs,J("document.querySelectorAll('#inc .ilab .irow').length"))
    c0=J("INC.M.cps")
    J("document.querySelector('[data-rs=rp]').click()");pg.wait_for_timeout(700)
    J("document.querySelector('[data-sk=tw]').click()");pg.wait_for_timeout(700)
    print(J("[INC.state.rs.rp,INC.state.sk.tw>Date.now(),INC.state.ms.c]"))
    # fast-forward research
    J("INC.state.rs.rp.end=Date.now()-1");pg.wait_for_timeout(1500)
    print(J("[INC.state.rs.rp.lv,INC.M.cps/%s]"%c0),errs)
    pg.screenshot(path='lab.png')
    J("for(let i=0;i<300;i++)INC.state.ms.c.tap=(INC.state.ms.c.tap||0)+1");pg.wait_for_timeout(900)
    J("document.querySelector('[data-ms=\"0\"]').click()");pg.wait_for_timeout(500);print(J("[INC.state.st,Object.keys(INC.state.ms.k)]"),errs)
    # reload persistence
    J("INC.close()");J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(600);print(J("[INC.state.rs.rp.lv,!!INC.state.sk.tw]"),errs)
    b.close()
