import functools,threading,http.server,json,re,time
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/user/monster-card/star3d'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
DB={}
def mock(ctx,tag):
    n=[0]
    def h(route):
        r=route.request;u=r.url
        if 'identitytoolkit' in u:
            return route.fulfill(status=200,content_type='application/json',body=json.dumps({'idToken':'t','refreshToken':'r'+tag,'localId':'U'+tag,'expiresIn':'3600'}))
        if 'securetoken' in u:
            return route.fulfill(status=200,content_type='application/json',body=json.dumps({'id_token':'t','refresh_token':'r'+tag,'user_id':'U'+tag,'expires_in':'3600'}))
        m=re.search(r'\.com/(.*)\.json',u) or re.search(r'app/(.*)\.json',u)
        path=m.group(1).split('/');
        if r.method=='PUT':
            d=DB
            for k in path[:-1]:d=d.setdefault(k,{})
            d[path[-1]]=json.loads(r.post_data);return route.fulfill(status=200,content_type='application/json',body='null')
        if r.method=='DELETE':
            d=DB
            for k in path[:-1]:d=d.get(k,{})
            d.pop(path[-1],None);return route.fulfill(status=200,content_type='application/json',body='null')
        d=DB
        for k in path:d=d.get(k) if isinstance(d,dict) else None
        return route.fulfill(status=200,content_type='application/json',body=json.dumps(d))
    ctx.route(re.compile(r'.*(firebasedatabase|identitytoolkit|securetoken).*'),h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    errs=[];pgs=[]
    for tag in 'AB':
        ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True);mock(ctx,tag)
        pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and 'favicon' not in m.text and '404' not in m.text and errs.append(m.text))
        pg.goto(base);pg.wait_for_timeout(1500);pg.click('#go');pg.wait_for_timeout(1200);pgs.append(pg)
    a,c=pgs
    # skills
    a.evaluate("G.S.stars=1e7;G.S.q.n=6;G.S.disc=[0,1]");a.click('#skb');a.wait_for_timeout(400);a.screenshot(path=S+'k1.png')
    a.click('#shl .it button:not([disabled])');a.wait_for_timeout(300);print('sk',a.evaluate("G.S.sk"))
    # shop tabs
    a.evaluate("G.S.cr=1e12;G.S.own=4");a.click('#shtabs button:nth-child(1)');a.wait_for_timeout(300);a.screenshot(path=S+'k2.png')
    # multiplayer
    a.click('#shtabs button:nth-child(3)');a.wait_for_timeout(300);a.click('#mpc');a.wait_for_timeout(1800)
    code=a.evaluate("document.querySelector('#shl b').textContent");print('code',code)
    c.click('#mpb');c.wait_for_timeout(300);c.fill('#mpi',code);c.click('#mpj');c.wait_for_timeout(5000)
    print('B in room',c.evaluate("document.querySelector('#team').textContent"))
    a.wait_for_timeout(2500);a.click('#cl');a.screenshot(path=S+'k3.png');print('A team',a.evaluate("document.querySelector('#team').textContent"))
    print(json.dumps(DB)[:300]);print(errs[:5])
