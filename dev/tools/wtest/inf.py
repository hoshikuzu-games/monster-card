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
    print(J("[INC.GEN.length,INC.UPL.length,INC.UPL.map(u=>u.c).every((c,i,a)=>!i||a[i-1]<=c)]"))
    for e,st in [(1e25,0),(1e40,1e3),(1e60,1e5),(1e80,1e6)]:
        J(f"(()=>{{const S=INC.state;S.pk=1e290;S.run={e};S.all={e};S.st={st};S.g=S.g.map(()=>0);for(let i=0;i<INC.GEN.length;i++){{S.g[i]=Math.floor(Math.max(0,10*Math.log10({e}/INC.GEN[i].c)/3));if(S.g[i]<0)S.g[i]=0}};INC.calc()}})()")
        print(e,st,J("INC.fmt(INC.M.cps)"))
    J("document.querySelector('#inc [data-t=gen]').click()");pg.wait_for_timeout(400);J("document.querySelector('#inc .ilist').scrollTop=99999");pg.wait_for_timeout(500)
    print(errs);b.close()
