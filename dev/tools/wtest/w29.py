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
    pg=b.new_context(viewport={'width':393,'height':852},has_touch=True).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and 'favicon' not in m.text and '404' not in m.text and errs.append(m.text))
    J=pg.evaluate
    pg.goto(base);pg.wait_for_timeout(1500);pg.click('#go');pg.wait_for_timeout(1500)
    J("G.ev()");pg.wait_for_timeout(600);print('nova',J("!!G.nova"),'com',J("!!G.com"))
    pg.screenshot(path=S+'u1.png')
    J("G.cam.position.copy(G.nova.p)");pg.wait_for_timeout(600);print('after nova',J("[G.fmtJ(G.S.stars),G.Q.k,G.S.q.p]"))
    J("G.cam.position.set(240,0,0)");pg.wait_for_timeout(800);print('disc',J("G.S.disc"));pg.screenshot(path=S+'u2.png')
    print(errs[:4])
