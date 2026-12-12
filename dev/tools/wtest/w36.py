import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/user/monster-card/star3d'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True);pg=ctx.new_page()
    pg.goto(base);pg.wait_for_timeout(1200);pg.click('#go');pg.wait_for_timeout(800)
    pg.evaluate("G.S.own=7;G.S.cr=1e9");pg.click('#shopb');pg.wait_for_timeout(500)
    # real touch drag via CDP
    cdp=ctx.new_cdp_session(pg)
    def drag(y0,y1):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':200,'y':y0}]})
        for i in range(1,11):
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':200,'y':y0+(y1-y0)*i/10}]});pg.wait_for_timeout(16)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(300)
    print('before',pg.evaluate("document.querySelector('#shop .bx').scrollTop"))
    drag(600,200)
    print('after',pg.evaluate("[document.querySelector('#shop .bx').scrollTop,document.querySelector('#shop .bx').scrollHeight]"))
