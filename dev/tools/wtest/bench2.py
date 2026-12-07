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
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=120000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1500)
    J("ADV.tod=.4;const P=ADV.state.P;P.x=-105;P.z=160;P.face=3.3;for(let i=0;i<3;i++){const e=ADV.debug.spawnEnemy(['wolf','golem','crab'][i],P.x+(i-1)*3,P.z-6,5);e.stag=99}")
    pg.wait_for_timeout(3000)
    FPS="new Promise(r=>{let n=0;const t=performance.now();const f=()=>{n++;if(performance.now()-t<4000)requestAnimationFrame(f);else r((n/4).toFixed(2))};f()})"
    J("ADV.debug.R.setPixelRatio(1);dispatchEvent(new Event('resize'))")
    print('info',J("JSON.stringify([ADV.debug.R.info.render.triangles,ADV.debug.R.info.render.calls,ADV.debug.rs])"))
    print('base',J(FPS))
    J("ADV.debug.R.shadowMap.enabled=false;ADV.debug.scene.traverse(o=>{if(o.material)[].concat(o.material).forEach(m=>m.needsUpdate=true)})");pg.wait_for_timeout(1500);print('noshadow',J(FPS))
    J("ADV.state.ens.forEach(e=>e.g.visible=false)");pg.wait_for_timeout(500);print('noenemy',J(FPS))
    J("ADV.state.P.g.visible=false;ADV.state.world.chunks.forEach(m=>{m.hi.visible=false;if(m.lo)m.lo.visible=false})");pg.wait_for_timeout(500);print('notrees',J(FPS))
    J("ADV.debug.scene.traverse(o=>{if(o.isInstancedMesh)o.visible=false})");pg.wait_for_timeout(500);print('nograss',J(FPS))
    J("ADV.debug.scene.traverse(o=>{if(o.isMesh&&!o.isInstancedMesh)o.visible=false})");pg.wait_for_timeout(500);print('nothing',J(FPS))
    print(errs[:3]);b.close()
