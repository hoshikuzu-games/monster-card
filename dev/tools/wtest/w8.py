import functools,threading,http.server,json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn();stats.adv={v:2,lv:9,xp:5,sh:[1,1,0,0],q:1,ms:4,pot:7,kills:50,qual:1.5,eq:{w:3,s:2,h:2,a:3}}")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000)
    print(J("JSON.stringify([ADV.state.A.lv,ADV.state.A.ms,ADV.state.A.eq,ADV.state.A.gold])"))
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(3000)
    for i in range(40):
        if J("document.querySelector('#adv .atalk').hidden"):break
        J("ADV.debug.press('act')");pg.wait_for_timeout(150)
    J("ADV.state.A.gold=1234");pg.wait_for_timeout(1500);pg.screenshot(path=S+'w8_hud.png')
    J("document.querySelector('#adv .amini').click()");pg.wait_for_timeout(1500);pg.screenshot(path=S+'w8_map1.png')
    # zoom via wheel & drag
    J("(()=>{const c=document.querySelector('#adv .awmap canvas');const r=c.getBoundingClientRect();c.dispatchEvent(new WheelEvent('wheel',{deltaY:-300,clientX:r.left+120,clientY:r.top+600,bubbles:true,cancelable:true}));c.dispatchEvent(new WheelEvent('wheel',{deltaY:-300,clientX:r.left+120,clientY:r.top+600,bubbles:true,cancelable:true}))})()")
    pg.wait_for_timeout(800);pg.screenshot(path=S+'w8_map2.png')
    J("document.querySelector('#adv .awmap [data-x]').click()");pg.wait_for_timeout(500)
    print('closed',J("!document.querySelector('#adv .awmap')"),errs[:5]);b.close()
