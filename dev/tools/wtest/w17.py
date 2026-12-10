import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':393,'height':852});ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch(e){}");pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    J("document.querySelector('[data-tab=shop]').click()");pg.wait_for_timeout(1500)
    for t in ['いらっしゃいませ。','こんばんは。いらっしゃいませ。','はい、なんでしょう？','そんなに見られると照れます。','えっ、いいんですか？ うれしいです！','来てくれるのを待ってました。','来てくれるのを待ってました。','ポイントが少し足りないみたいです。','またのご利用をお待ちしています！','A賞！ ペンです。おめでとうございます！','ありがとうございます！']:
        J(f"window.__voice({t!r})");pg.wait_for_timeout(700);print(t,J("window.__vstat"))
    print(J("window.__voiceDataF&&Object.keys(window.__voiceDataF).length"),errs[:3]);b.close()
