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
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    J=pg.evaluate
    pg.goto(base);pg.wait_for_timeout(2500);pg.screenshot(path=S+'t0.png')
    pg.click('#go');pg.wait_for_timeout(2500);pg.screenshot(path=S+'t1.png')
    for i in range(6):
        J("G.tapQ=1");pg.wait_for_timeout(900)
    print('tap',J("[G.S.stars,G.S.bag]"));pg.screenshot(path=S+'t2.png')
    for k in range(1,7):
        J(f"G.S.own={k+1};G.S.sel={k};G.S.lv[{k}]=3;G.hold=true");pg.wait_for_timeout(2500)
        print(k,J("[G.fmtJ(G.S.stars),G.fmtJ(G.S.bag)]"));pg.screenshot(path=S+f't{k+2}.png')
    J("G.hold=false;G.S.cr=1e30");pg.click('#shopb');pg.wait_for_timeout(500);pg.screenshot(path=S+'t9.png')
    print(errs[:5])
