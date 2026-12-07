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
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("ADV.open()");pg.wait_for_timeout(6000);J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1000)
    # shrine camera
    J("(()=>{const s=ADV.debug.SHR[1],P=ADV.state.P;P.x=s.x;P.z=s.z+9;ADV.state.A.lv=12})()");pg.wait_for_timeout(3500);pg.screenshot(path=S+'adv_boss2.png')
    print('boss',J("JSON.stringify(ADV.state.ens.filter(e=>e.boss).map(e=>[e.name,e.hp]))"))
    pg.wait_for_timeout(4000);print('hp',J("ADV.state.P.hp|0"));pg.screenshot(path=S+'adv_boss2b.png')
    # chest
    J("(()=>{const c=ADV.state.world.chests[0],P=ADV.state.P;for(const e of [...ADV.state.ens])e.hp=0;P.x=c.x+1.2;P.z=c.z})()");pg.wait_for_timeout(800)
    print('act',J("document.querySelector('#adv .b-act').textContent"));J("ADV.debug.press('act')");pg.wait_for_timeout(600);print('ch',J("ADV.state.A.ch.length"),J("stats.pt"))
    # final boss
    J("(()=>{const A=ADV.state.A;A.sh=[1,1,1,1];A.lv=26;const P=ADV.state.P;P.x=0;P.z=9;for(const e of [...ADV.state.ens])e.hp=0})()");pg.wait_for_timeout(4000);pg.screenshot(path=S+'adv_final.png')
    print('fin',J("JSON.stringify(ADV.state.ens.filter(e=>e.boss).map(e=>[e.name,e.hp]))"))
    pg.wait_for_timeout(5000);pg.screenshot(path=S+'adv_final2.png');print('hp',J("ADV.state.P.hp|0"))
    J("ADV.state.ens.filter(e=>e.boss).forEach(e=>e.hp=1)");J("ADV.debug.press('mag')");
    for k in range(10):J("ADV.debug.press('atk')");pg.wait_for_timeout(150)
    pg.wait_for_timeout(2500);print('clear',J("ADV.state.A.clear"),J("!!ADV.state.talkQ"));pg.screenshot(path=S+'adv_end.png')
    # death
    J("while(ADV.state.talkQ)ADV.debug.press('atk')");J("ADV.state.P.inv=0;ADV.debug.hurt(99999)");pg.wait_for_timeout(3500);print('respawn',J("JSON.stringify([ADV.state.P.x|0,ADV.state.P.z|0,ADV.state.P.hp|0])"))
    J("document.querySelector('#adv .amenu').click()");pg.wait_for_timeout(300);J("document.querySelector('#adv [data-a=quit]').click()");pg.wait_for_timeout(800)
    print('closed',J("!document.getElementById('adv')"),J("JSON.stringify(stats.adv).slice(0,200)"))
    print(errs[:5]);b.close()
