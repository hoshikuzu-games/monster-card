import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/user/monster-card/star3d'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport={'width':852,'height':393},has_touch=True).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(base);pg.wait_for_timeout(1500);pg.screenshot(path=S+'l0.png')
    pg.click('#go');pg.wait_for_timeout(1500)
    pg.evaluate("G.S.own=4;G.S.sel=3;G.S.stars=2e7;G.S.q.n=4;G.hold=true");pg.wait_for_timeout(2000);pg.screenshot(path=S+'l1.png')
    pg.evaluate("G.hold=false");pg.click('#skb');pg.wait_for_timeout(500);pg.screenshot(path=S+'l2.png')
    print(errs)
