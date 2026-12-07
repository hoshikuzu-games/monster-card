import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]+' '+str(getattr(e,'stack',''))[:400]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("stats.pt=50000;stats.clerk='m';stats.fav=40");J("document.querySelector('#tabs [data-tab=shop]').click()");pg.wait_for_timeout(1800)
    J("document.getElementById('tut')?.remove()")
    print(errs,J("[!!document.querySelector('#store .scene .e-half'),document.querySelectorAll('#store .scene image.fx').length,document.querySelector('#bubble').textContent.slice(0,40),stats.clerk]"))
    sc=pg.query_selector('#store .scene')
    for i,f in enumerate(['g','s,1,k','o,0,e','y,2,h']):
        J("(f)=>mio.face(f,60000)",f);pg.wait_for_timeout(500);sc.screenshot(path=f'male{i}.png')
    pg.evaluate("window.mio.face('n',10)");
    # 切替 女性へ
    J("document.querySelector('[data-clerk=f]').click()");pg.wait_for_timeout(1200);print(J("[stats.clerk,!!document.querySelector('#store .scene image.fx')]"));print(errs)
    J("document.querySelector('[data-clerk=m]').click()");pg.wait_for_timeout(1200);print(J("stats.clerk"),errs);b.close()
