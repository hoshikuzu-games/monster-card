import functools,threading,http.server,time,json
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
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn();stats.adv=null")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1500)
    def skip(n=60):
        for i in range(n):
            if J("document.querySelector('#adv .atalk').hidden"):break
            if J("document.querySelectorAll('#adv .advch button').length"):break
            J("ADV.debug.press('act')");pg.wait_for_timeout(120)
    pg.wait_for_timeout(1500);skip()
    T=json.loads(J("JSON.stringify(ADV.debug.TOWNS)"));t=T[0]
    # elder flow
    J(f"ADV.debug.tp({t['x']-6},{t['z']+5.5});ADV.state.P.face=Math.PI");pg.wait_for_timeout(2500)
    J("ADV.debug.press('act')");pg.wait_for_timeout(800);skip()
    print('elder choice:',J("[...document.querySelectorAll('#adv .advch button')].map(b=>b.textContent)"))
    J("document.querySelector('#adv .advch button')?.click()");pg.wait_for_timeout(4000)
    print(J("JSON.stringify(ADV.state.A.eq)+' ms='+ADV.state.A.ms"))
    J("ADV.state.A.tk=3");J("ADV.debug.press('act')");pg.wait_for_timeout(800);skip();J("document.querySelector('#adv .advch button')?.click()");pg.wait_for_timeout(1000)
    print('ms',J("ADV.state.A.ms"))
    # menu
    J("document.querySelector('#adv .amenu').click()");pg.wait_for_timeout(1500);pg.screenshot(path=S+'w4_menu.png')
    J("document.querySelector('#adv [data-a=trk]').click()");pg.wait_for_timeout(500);pg.screenshot(path=S+'w4_trk.png')
    J("document.querySelector('#adv [data-x]').click()");pg.wait_for_timeout(500)
    J("document.querySelector('#adv [data-a=eq]').click()");pg.wait_for_timeout(500);pg.screenshot(path=S+'w4_eq.png')
    J("document.querySelector('#adv [data-x]').click()");pg.wait_for_timeout(300);J("document.querySelector('#adv [data-a=back]').click()")
    # shrine boss trigger + kill to test memory
    J("ADV.state.A.ms=4;ADV.debug.tp(-560+3,60+12)");pg.wait_for_timeout(3000)
    print(J("ADV.state.ens.map(e=>e.name+e.lv).join(',')"))
    print(errs[:6]);b.close()
