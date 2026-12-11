import functools,threading,http.server,sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport={'width':393,'height':852},has_touch=True).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    J("document.getElementById('tut')?.remove()")
    J("COSMOS.open()");pg.wait_for_timeout(1500)
    pg.screenshot(path=S+'c1.png')
    for i in range(5):
        pg.mouse.click(196,300);pg.wait_for_timeout(100)
    print(J("[COSMOS.S.col[0],COSMOS.S.dust,COSMOS.S.tap]"))
    J("COSMOS.S.dust=1e6");pg.click('#cos .pn .by');pg.wait_for_timeout(300)
    pg.click('#cos [data-t=up]');pg.wait_for_timeout(300);pg.click('#cos [data-t=dex]');pg.wait_for_timeout(300);pg.click('#cos [data-t=uni]');pg.wait_for_timeout(300)
    pg.screenshot(path=S+'c2.png')
    for t in range(1,6):
        J(f"(()=>{{const S=COSMOS.S;S.col[{t-1}]=COSMOS._tot()[{t-1}].N*.5}})()")
        pg.click(f'#cos .tiers .tr:nth-child({t+1})');pg.wait_for_timeout(700)
        pg.screenshot(path=S+f'ct{t}.png')
    print(errs[:5])
