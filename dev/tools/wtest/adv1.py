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
    S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()")
    J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    t0=__import__('time').time();J("ADV.open()");pg.wait_for_timeout(6000);print('open s',round(__import__('time').time()-t0,1))
    pg.screenshot(path=S+'adv_title.png')
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(3000)
    pg.screenshot(path=S+'adv_start.png')
    print(J("JSON.stringify({p:[ADV.state.P.x,ADV.state.P.y,ADV.state.P.z],ens:ADV.state.ens.length,tod:ADV.state.tod})"))
    # fps measure
    print('fps',J("new Promise(r=>{let n=0;const t=performance.now();const f=()=>{n++;if(performance.now()-t<3000)requestAnimationFrame(f);else r(n/3)};f()})"))
    pg.keyboard.down('KeyW');pg.wait_for_timeout(2500);pg.keyboard.up('KeyW')
    for k in range(6):pg.keyboard.press('KeyJ');pg.wait_for_timeout(150)
    pg.keyboard.press('KeyL');pg.wait_for_timeout(800)
    pg.screenshot(path=S+'adv_move.png')
    print(J("JSON.stringify({p:[ADV.state.P.x|0,ADV.state.P.z|0],ens:ADV.state.ens.length})"))
    print(errs[:5]);b.close()
