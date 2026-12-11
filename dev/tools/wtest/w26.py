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
    pg.goto(base);pg.wait_for_timeout(1500);pg.screenshot(path=S+'s0.png')
    pg.click('#go');pg.wait_for_timeout(1200);pg.screenshot(path=S+'s1.png')
    # walk to a pebble cluster and hand-pick
    print(J("(()=>{const G=window.G;const p=G.P.find(q=>q.st===0);G.tp(p.x*0.9,p.z*0.9+0.5);G.cam;return [p.x,p.z]})()"))
    J("window.G.pl.yaw=Math.atan2(-(window.G.P.find(q=>q.st===0).x-window.G.pl.x),-(window.G.P.find(q=>q.st===0).z-window.G.pl.z))")
    pg.wait_for_timeout(300)
    J("G.tool(2);G.act(true)");pg.wait_for_timeout(2500);J("G.act(false)");pg.wait_for_timeout(300)
    pg.screenshot(path=S+'s2.png')
    print(J("[G.pl.bag,G.remain]"))
    J("G.tp(0,-6.5)");pg.wait_for_timeout(2500)
    print(J("[G.pl.bag,G.S.cr]"));pg.screenshot(path=S+'s3.png')
    pg.click('#shopb');pg.wait_for_timeout(400);pg.screenshot(path=S+'s4.png')
    print(errs[:4])
