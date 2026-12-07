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
    J("ADV.open()");pg.wait_for_timeout(6000);J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1500)
    def tp(x,z,name,yaw=None):
        J(f"(()=>{{const P=ADV.state.P;P.x={x};P.z={z};P.y=ADV.debug.gh(P.x,P.z);for(const e of [...ADV.state.ens])e.hp=0}})()");pg.wait_for_timeout(2500);pg.screenshot(path=S+name)
    # talk to elder
    J("(()=>{const P=ADV.state.P;P.x=-139;P.z=141})()");pg.wait_for_timeout(800)
    print('act',J("document.querySelector('#adv .b-act').hidden+' '+document.querySelector('#adv .b-act').textContent"))
    J("ADV.debug.press('act')");pg.wait_for_timeout(500);pg.screenshot(path=S+'adv_talk.png')
    for k in range(8):J("ADV.debug.press('atk')");pg.wait_for_timeout(100)
    print('q',J("ADV.state.A.q"),J("!!ADV.state.talkQ"))
    tp(120,120,'adv_forest.png');tp(120,-120,'adv_desert.png');tp(-120,-120,'adv_snow.png');tp(25,25,'adv_mount.png')
    # combat
    J("(()=>{const P=ADV.state.P;P.x=-100;P.z=100;P.y=ADV.debug.gh(-100,100)})()");pg.wait_for_timeout(500)
    J("for(const e of [...ADV.state.ens])e.hp=0");pg.wait_for_timeout(600)
    J("window._e=ADV.debug.spawnEnemy('slime',ADV.state.P.x+2,ADV.state.P.z+2,1)");pg.wait_for_timeout(300)
    for k in range(30):
        J("ADV.debug.press('atk')");pg.wait_for_timeout(120)
    print('slime',J("JSON.stringify([_e.hp,_e.st,ADV.state.A.xp,ADV.state.A.kills,ADV.state.P.hp|0])"))
    pg.screenshot(path=S+'adv_fight.png')
    J("ADV.debug.spawnEnemy('wolf',ADV.state.P.x+4,ADV.state.P.z,5);ADV.debug.spawnEnemy('golem',ADV.state.P.x-4,ADV.state.P.z+3,5);ADV.debug.spawnEnemy('crab',ADV.state.P.x,ADV.state.P.z-4,5);ADV.debug.spawnEnemy('wisp',ADV.state.P.x+3,ADV.state.P.z-5,5)");pg.wait_for_timeout(2500)
    pg.screenshot(path=S+'adv_mobs.png');print('hp after mobs',J("ADV.state.P.hp|0"))
    # boss
    J("(()=>{const s=ADV.debug.SHR[0],P=ADV.state.P;P.x=s.x+3;P.z=s.z+12;for(const e of [...ADV.state.ens])e.hp=0})()");pg.wait_for_timeout(1500)
    J("(()=>{const s=ADV.debug.SHR[0],P=ADV.state.P;P.x=s.x;P.z=s.z+9})()");pg.wait_for_timeout(3000)
    pg.screenshot(path=S+'adv_boss.png')
    print('boss',J("JSON.stringify(ADV.state.ens.filter(e=>e.boss).map(e=>[e.name,e.hp,e.lv]))"))
    J("ADV.state.ens.filter(e=>e.boss).forEach(e=>{e.hp=1});ADV.debug.press('mag')");pg.wait_for_timeout(300)
    for k in range(10):J("ADV.debug.press('atk')");pg.wait_for_timeout(120)
    pg.wait_for_timeout(1500);print('sh',J("JSON.stringify(ADV.state.A.sh)"),J("stats.pt"))
    pg.screenshot(path=S+'adv_bossdone.png')
    J("document.querySelector('#adv .amenu').click()");pg.wait_for_timeout(600);pg.screenshot(path=S+'adv_menu.png')
    J("ADV.state.tod;ADV.tod=0.0");J("document.querySelector('#adv [data-a=back]').click()");pg.wait_for_timeout(1500);pg.screenshot(path=S+'adv_night.png')
    print(errs[:5]);b.close()
