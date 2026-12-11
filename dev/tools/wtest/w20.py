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
    J('stats.pt=2000');pg.click('#tabs [data-tab=shop]');pg.wait_for_timeout(1500)
    print('before',J("document.querySelector('#mioco').classList.contains('on')"))
    J("stats.pt=1e290;shopDraw()")
    bt=pg.locator('[data-k=miocard]');bt.click();pg.wait_for_timeout(300);bt.click();pg.wait_for_timeout(900)
    print(J("[stats.mioCo,document.querySelector('#mioco').classList.contains('on'),!!document.querySelector('[data-k=miotog]')]"))
    pg.click('#tabs [data-tab=gacha]');pg.wait_for_timeout(800)
    pg.click('#mioco');pg.wait_for_timeout(500)
    pg.screenshot(path=S+'mc1.png')
    pg.click('#tabs [data-tab=shop]');pg.wait_for_timeout(800)
    t=pg.locator('[data-k=miotog]');t.click();pg.wait_for_timeout(300);t.click();pg.wait_for_timeout(500)
    print('off',J("[stats.mioOff,document.querySelector('#mioco').classList.contains('on')]"),errs[:3])
