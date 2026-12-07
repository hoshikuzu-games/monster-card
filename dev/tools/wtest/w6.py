import functools,threading,http.server,json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page()
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn();stats.adv={qual:2,v:2,ms:4,eq:{w:2,s:1,h:1,a:2},rg:[0,0,0,0],sq:[0,1,2,3].map(()=>({s:0,n:0})),intro:1,lm:0,vt:1,ob:0,sh:[0,0,0,0],ch:[],pot:3,lv:5,xp:0,kills:1,q:1}")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(2000)
    T=json.loads(J("JSON.stringify(ADV.debug.TOWNS)"))
    J("ADV.debug.tp(300,300);ADV.tod=.4");pg.wait_for_timeout(4000)
    R="(()=>{const R=ADV.debug.R;return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(R.info.render.triangles))))})()"
    print('all',J(R))
    J("ADV.state.world.ground.visible=false");print('noground',J(R));J("ADV.state.world.ground.visible=true")
    J("for(const c of ADV.state.world.chunks){c.hi.visible=false;if(c.lo)c.lo.visible=false};window._off=1")
    print('nochunks(may flicker back)',J(R))
    b.close()
