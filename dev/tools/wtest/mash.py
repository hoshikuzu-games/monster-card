import functools,threading,http.server,random,sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1;random.seed(seed)
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500)
    pg.evaluate("stats.pt=99999;stats.set=stats.set||{};")
    st=lambda:pg.evaluate("[state,ripping,!!$('pack'),$('pack')&&$('pack').getBoundingClientRect().height|0,document.querySelector('[data-view=gacha]')&&document.querySelector('[data-view=gacha]').className]")
    print('init',st())
    for i in range(400):
        x=random.randint(10,383);y=random.randint(300,820)
        if random.random()<.3:y=random.randint(40,600)
        try:pg.mouse.click(x,y)
        except Exception as e:print(e);break
        if i%3==0:pg.wait_for_timeout(random.randint(0,40))
    pg.wait_for_timeout(2500);print('after',st(),errs)
    pg.screenshot(path='mash.png');b.close()
