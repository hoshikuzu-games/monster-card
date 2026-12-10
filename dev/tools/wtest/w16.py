import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/';O='/tmp/claude-0/s/329869043495/scratchpad/mz'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    ctx=b.new_context(viewport={'width':393,'height':852},device_scale_factor=3,has_touch=True,is_mobile=True);ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch(e){}");pg=ctx.new_page();pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort());errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);J("document.getElementById('tut')?.remove()")
    J("for(let i=0;i<40;i++)own[i]=3;saveOwn()");J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(3000)
    for i in range(40):
        if J("document.querySelector('#adv .atalk').hidden"):break
        J("ADV.debug.press('act')");pg.wait_for_timeout(150)
    for e in ['n','sad','smile']:
        J(f"ADV.debug.talk([['よろず屋ミオ','ああああああああああああああああああああ','{e}']])");pg.wait_for_timeout(700)
        for k in range(3):
            pg.screenshot(path=O+f'_{e}{k}.png',clip={'x':0,'y':400,'width':180,'height':150});pg.wait_for_timeout(130)
    print(errs[:3]);b.close()
