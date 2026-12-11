import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(3000)
    for i in range(40):
        if J("document.querySelector('#adv .atalk').hidden"):break
        J("ADV.debug.press('act')");pg.wait_for_timeout(150)
    J("(()=>{const s=ADV.state.world.mioSps[0];ADV.debug.tp(s.position.x+.5,s.position.z+3.2)})()");pg.wait_for_timeout(1500)
    print(J("(()=>{const w=ADV.state.world,sp=w.mioSps[0];return [w.mioSps.length,sp.position.x,sp.position.z,w.humans.filter(h=>Math.hypot(h.position.x-sp.position.x,h.position.z-sp.position.z)<3).map(h=>[h.visible,h.position.x,h.position.z])]})()"));
    for i,f in enumerate([0,1.5708,3.1416,-1.5708]):
        J(f"ADV.state.P.face={f}");pg.wait_for_timeout(1200);pg.screenshot(path=S+f'ad_f{i}.png')
    for n,(dx,dz) in enumerate([(-4,3),(4,3),(0,-5),(0,7)]):
        J(f"(()=>{{const s=ADV.state.world.mioSps[0];ADV.debug.tp(s.position.x+({dx}),s.position.z+({dz}))}})()");pg.wait_for_timeout(1300);pg.screenshot(path=S+f'ad_g{n}.png')
    print(J("(()=>{const w=ADV.state.world,sp=w.mioSps[0];return w.humans.filter(h=>Math.hypot(h.position.x-sp.position.x,h.position.z-sp.position.z)<8).map(h=>[h.visible,+(h.position.x-sp.position.x).toFixed(1),+(h.position.z-sp.position.z).toFixed(1),h.children.length])})()"))
    print(J('Object.keys(ADV.state.P)'),errs[:4])
