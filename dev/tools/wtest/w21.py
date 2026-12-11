import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_context(viewport={'width':393,'height':852}).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    J("document.getElementById('tut')?.remove()")
    J("INC.open()");pg.wait_for_timeout(500)
    J("(()=>{const S=INC.state;S.inf=5;S.ie=50000;S.pk=3e30;S.run=5;INC.calc()})()")
    pg.click('#inc .itabs [data-t=et]');pg.wait_for_timeout(1200)
    pg.screenshot(path=S+'mx1.png')
    pg.click('#inc .imx .igo');pg.wait_for_timeout(600)
    print(J("[stats.pt,stats.mioX.n,INC.state.pk,document.querySelector('#inc .imx .igo').disabled]"),errs[:3])
    pg.screenshot(path=S+'mx2.png')
