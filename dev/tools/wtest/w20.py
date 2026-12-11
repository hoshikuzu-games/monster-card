import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg=b.new_context(viewport={'width':393,'height':852}).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    J("document.getElementById('tut')?.remove()")
    print(J("[ptF(5),ptF(123456789),ptF(1e12),ptF(1e68),ptF(1e290),ptF(1e308)]"))
    J('stats.pt=2000');pg.click('#tabs [data-tab=shop]');pg.wait_for_timeout(1500)
    print(J("!!document.querySelector('[data-k=miocard]')"))
    J("document.querySelector('[data-k=miocard]').scrollIntoView()")
    pg.screenshot(path=S+'mb1.png')
    J("stats.pt=1e290;shopDraw()")
    b_=pg.locator('[data-k=miocard]');b_.click();pg.wait_for_timeout(300);b_.click();pg.wait_for_timeout(600)
    print(J("[own[C.findIndex(c=>c[0]==='ミオ'&&c[2]==='GR')],stats.pt,!!document.querySelector('[data-k=miocard]')]"),errs[:3])
