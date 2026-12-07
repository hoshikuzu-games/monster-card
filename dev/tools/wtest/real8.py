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
    J("ADV.tod=.4;const P=ADV.state.P;P.x=-105;P.z=160;P.face=0")
    pg.wait_for_timeout(1500)
    # slash direction: synchronous check
    print('slash',J("""(()=>{const sc=ADV.debug.scene,P=ADV.state.P;const before=new Set();sc.traverse(o=>before.add(o));ADV.debug.press('atk');let r=null;
      sc.traverse(o=>{if(!before.has(o)&&o.geometry&&o.geometry.type==='RingGeometry'){o.updateMatrixWorld(true);const bb=new THREE.Box3().setFromObject(o),c=bb.getCenter(new THREE.Vector3());r=[+(c.x-P.x).toFixed(2),+(c.z-P.z).toFixed(2),+P.face.toFixed(2)]}});return JSON.stringify(r)})()"""))
    # stagger / stamina
    pg.wait_for_timeout(1500)
    print(J("""(()=>{const P=ADV.state.P;P.atk=null;P.st=100;const e=ADV.debug.spawnEnemy('wolf',P.x,P.z+3,3);e.st='chase';let n=0;const log=[];
      for(let k=0;k<3;k++){e.stag=0;}
      return 'ok'})()"""))
    print('st after 1 swing',J("(()=>{const P=ADV.state.P;P.st=100;P.atk=null;ADV.debug.press('atk');return P.st})()"))
    print(errs[:3]);b.close()
