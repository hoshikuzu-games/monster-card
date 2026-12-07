import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=120000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(2000)
    J("ADV.tod=.4;const P=ADV.state.P;P.x=-130;P.z=127;P.face=0");pg.wait_for_timeout(2500)
    J("ADV.debug.press('act')");pg.wait_for_timeout(700);pg.screenshot(path=S+'mio_typing.png')
    print(J("document.querySelector('#adv .atalk').className+' '+document.querySelector('#adv .atalk p').textContent.length"))
    pg.wait_for_timeout(6000);pg.screenshot(path=S+'mio_done.png')
    print(J("document.querySelector('#adv .atalk').className+' '+document.querySelector('#adv .atalk p').textContent.length+' btn='+document.querySelectorAll('#adv .advch button').length"))
    print(errs[:3]);b.close()
