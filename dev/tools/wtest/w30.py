import functools,threading,http.server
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
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and 'favicon' not in m.text and '404' not in m.text and errs.append(m.text))
    J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    J("document.getElementById('tut')?.remove()")
    print('banner',J("[...document.querySelectorAll('.cosbanner')].length"))
    J("STAR3D.open()");pg.wait_for_timeout(2500)
    fr=pg.frames[-1]
    fr.click('#go');pg.wait_for_timeout(1800)
    for i in range(4):
        fr.evaluate("G.tapQ=1");pg.wait_for_timeout(700)
    print(fr.evaluate("G.S.stars"));pg.screenshot(path=S+'e1.png')
    pg.click('text=もどる');pg.wait_for_timeout(300)
    print('closed',J("!document.querySelector('iframe')"),errs[:4])
