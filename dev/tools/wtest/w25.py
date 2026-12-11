import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/user/monster-card/hate'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg=b.new_context(viewport={'width':393,'height':852},has_touch=True).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/*firebase*/**',lambda r:r.abort());pg.route('**/googleapis.com/**',lambda r:r.abort())
    J=pg.evaluate
    pg.goto(base);pg.wait_for_timeout(600);pg.screenshot(path=S+'h1.png')
    J("(()=>{const S=HATE.S;S.picked=40;S.flags.i3=1;S.dust=50;S.bags=1;S.picked=800;HATE.adv(1)})()");pg.wait_for_timeout(1800)
    pg.screenshot(path=S+'h2.png')
    pg.click('#mnx');pg.wait_for_timeout(300);pg.click('#mnx');pg.wait_for_timeout(2500)
    J("HATE.skip()");pg.wait_for_timeout(200)
    J("(()=>{const S=HATE.S;S.tele=1;S.light=10;S.lightAll=10;S.flags.lens=1;S.flags.world=1;HATE.adv(1)})()");J("HATE.skip()");pg.wait_for_timeout(300)
    pg.click('#tabs button:nth-child(2)');pg.wait_for_timeout(300);pg.screenshot(path=S+'h3.png')
    pg.click('#tabs button:nth-child(3)');pg.wait_for_timeout(300);pg.screenshot(path=S+'h4.png')
    print(errs)
