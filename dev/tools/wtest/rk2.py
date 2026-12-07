import asyncio,functools,threading,http.server,json
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
gets=[0]
fail=[False]
db={'incRank':{'a1':{'name':'ほしかな','lg':42.5,'asc':7,'icon':3},'a2':{'name':'テスト太郎','lg':15.2,'asc':2,'icon':20}}}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=2,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));puts=[]
        async def r(x):
            u=x.request.url
            if u.startswith(base):return await x.continue_()
            if 'signUp' in u:return await x.fulfill(json={'idToken':'t','refreshToken':'r','localId':'me1','expiresIn':'3600'})
            if 'firebasedatabase' in u:
                path=u.split('.app/')[1].split('.json')[0]
                if x.request.method=='PUT':
                    puts.append((path,x.request.post_data));d=json.loads(x.request.post_data);d['t']=1;
                    k=path.split('/');db.setdefault(k[0],{})[k[1]]=d;return await x.fulfill(json=d)
                if path=='incRank':
                    gets[0]+=1
                    if fail[0]:return await x.abort()
                    return await x.fulfill(json=db['incRank'])
                return await x.fulfill(json=None)
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500)
        await pg.evaluate("own[0]=1;INC.open();INC.state.all=1e12;INC.state.asc=3")
        await pg.click('.itabs button[data-t=rk]');await pg.wait_for_timeout(500)
        await pg.fill('.nform input','じぶん');await pg.click('.nform button');await pg.wait_for_timeout(1500)
        g0=gets[0];await pg.wait_for_timeout(2000);print('gets/2s',gets[0]-g0,'puts',len(puts));fail[0]=True;await pg.wait_for_timeout(800);print('rows kept',await pg.evaluate("document.querySelectorAll('#inc .rrow').length"));await pg.click('.itabs button[data-t=gen]');g1=gets[0];await pg.wait_for_timeout(800);print('stopped',gets[0]-g1<=1,errs);await b.close()
asyncio.run(main())
