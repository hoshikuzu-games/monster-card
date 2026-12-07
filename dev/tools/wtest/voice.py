import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("stats.clerk='m';stats.fav=0");J("document.querySelector('#tabs [data-tab=shop]').click()");pg.wait_for_timeout(1800)
    print(errs,J("Object.keys(window.__voiceData).length"))
    J("""()=>{window.__log=[];const o=audio();const d=ac.decodeAudioData.bind(ac);ac.decodeAudioData=(a,s,e)=>d(a,b=>{window.__log.push('dec '+b.duration.toFixed(2));s(b)},er=>{window.__log.push('decfail');e&&e(er)});const cs=ac.createBufferSource.bind(ac);ac.createBufferSource=()=>{window.__log.push('src');return cs()}}""")
    J("document.querySelector('[data-vtest]').click()");pg.wait_for_timeout(1500);print(J('document.getElementById(\"vtres\").textContent'))
    print(J("window.__log"),errs)
    J("stats.clerk='f'");J("window.__log=[]");J("window.__voice('いらっしゃいませ。')");pg.wait_for_timeout(500);print('female',J("window.__log"))
    b.close()
