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
    print(J("[INC.GEN.length,INC.UPL.length,INC.AUL.length,INC.SHL.length,INC.UPL.map(u=>u.c).every((c,i,a)=>!i||a[i-1]<=c)]"),errs)
    J("(()=>{const S=INC.state;S.pk=1e60;S.run=1e60;S.all=1e60;S.st=1e6;S.stAll=1e6;INC.calc()})()")
    for i in range(20):J(f"INC.buyGen({i},'max')")
    for u in ['g9','g19','a12','tap5','co2','cs3']:J(f"(()=>{{INC.state.pk=1e60;return INC.UPL.find(x=>x.id=='{u}')&&1}})()");print(J(f"(()=>{{const S=INC.state;S.pk=1e60;const u=INC.UPL.find(x=>x.id=='{u}');S.pk-=0;S.up['{u}']=1;INC.calc();return INC.M.cps}})()"))
    for id in ['tp','cd','cl','ms']:J(f"(()=>{{const S=INC.state;S.st=1e6;return 1}})()");print(id,J(f"(()=>{{INC.state.st=1e6;return 1}})()"))
    for t in ['gen','up','au','sh','ach']:
        J(f"document.querySelector('#inc [data-t={t}]').click()");pg.wait_for_timeout(500)
    pg.screenshot(path='inc_sh.png')
    J("document.querySelector('#inc [data-t=gen]').click()");pg.wait_for_timeout(500);J("document.querySelector('#inc .ilist').scrollTop=99999");pg.wait_for_timeout(400);pg.screenshot(path='inc_gen.png')
    print(J("[INC.M.cps>0,INC.M.tap>0]"),errs);b.close()
