import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':393,'height':852});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append(m.type+':'+m.text[:200]))
    pg.goto(base+'index.html');pg.wait_for_timeout(3500)
    pg.evaluate("document.getElementById('tut')?.remove()");print(pg.evaluate("typeof ADV"))
    pg.evaluate("ADV.open()");pg.wait_for_timeout(60000);print(pg.evaluate("document.querySelector(\"#adv\")?.innerHTML.slice(0,300)"));print(pg.evaluate("!!document.querySelector('#adv .atitle')"));b.close()
