import functools,threading,http.server,sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(3000)
    for i in range(40):
        if J("document.querySelector('#adv .atalk').hidden"):break
        J("ADV.debug.press('act')");pg.wait_for_timeout(150)
    n='よろず屋ミオ'
    for e in ['n','e','sad','half','smile','side','wink','wow','cry','shy']:
        J(f"ADV.debug.talk([['{n}','表情テスト：{e}　こんにちは！','{e}']])");pg.wait_for_timeout(2300)
        pg.screenshot(path=S+f'mio_{e}.png',clip={'x':0,'y':380,'width':393,'height':472})
        J("ADV.debug.press('act')");pg.wait_for_timeout(100)
        J("ADV.debug.press('act')")
    print(errs[:5]);b.close()
