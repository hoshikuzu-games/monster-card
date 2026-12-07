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
    J("document.getElementById('tut')?.remove()")
    J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    t0=__import__('time').time();J("ADV.open()");pg.wait_for_timeout(9000);print('open s',round(__import__('time').time()-t0,1))
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(3000)
    J("ADV.tod=.36");pg.wait_for_timeout(2500)
    pg.screenshot(path=S+'r_day.png')
    print("tri",J("ADV.state.world&&0"),"fps",J("new Promise(r=>{let n=0;const t=performance.now();const f=()=>{n++;if(performance.now()-t<3000)requestAnimationFrame(f);else r(n/3)};f()})"))
    pg.keyboard.down('KeyW');pg.wait_for_timeout(1200);pg.screenshot(path=S+'r_run.png');pg.keyboard.up('KeyW')
    pg.keyboard.press('KeyJ');pg.wait_for_timeout(250);pg.screenshot(path=S+'r_atk.png')
    J("ADV.state.P.x=120;ADV.state.P.z=120");pg.wait_for_timeout(3000);pg.screenshot(path=S+'r_forest.png')
    J("ADV.debug.spawnEnemy('wolf',ADV.state.P.x+3,ADV.state.P.z-4,5);ADV.debug.spawnEnemy('golem',ADV.state.P.x-4,ADV.state.P.z-5,5)");pg.wait_for_timeout(2500);pg.screenshot(path=S+'r_en.png')
    J("ADV.state.P.x=-130;ADV.state.P.z=-130");pg.wait_for_timeout(3000);pg.screenshot(path=S+'r_snow.png')
    J("ADV.tod=.76");pg.wait_for_timeout(2500);pg.screenshot(path=S+'r_dusk.png')
    J("ADV.state.P.x=-135;ADV.state.P.z=140;ADV.tod=.95");pg.wait_for_timeout(3000);pg.screenshot(path=S+'r_night.png')
    print(errs[:6]);b.close()
