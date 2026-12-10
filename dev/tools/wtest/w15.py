import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/';O='/tmp/claude-0/s/329869043495/scratchpad/pf'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch(e){}");pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);J("document.getElementById('tut')?.remove()")
    J("document.querySelector('[data-tab=shop]').click()");pg.wait_for_timeout(1500)
    print(J("!!document.getElementById('miopf-b')"))
    pg.click('#miopf-b');pg.wait_for_timeout(600);pg.screenshot(path=O+'1.png')
    pg.click('#miopf .pp');pg.wait_for_timeout(300);pg.click('#miopf .pp');pg.click('#miopf .pp');pg.wait_for_timeout(300);pg.screenshot(path=O+'2.png')
    J("document.querySelector('#miopf .pb').scrollTop=9999");pg.wait_for_timeout(300);pg.screenshot(path=O+'3.png')
    print(errs[:3]);b.close()
