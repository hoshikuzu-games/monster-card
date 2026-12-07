import asyncio,functools,threading,http.server,json
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
import time
import sys
MODE=sys.argv[1]  # 'old' = rules without inf, 'new' = rules updated
db={'incRank':{'a1':{'name':'ほしかな','lg':290,'asc':70,'inf':5,'icon':3,'t':1},'a2':{'name':'テスト太郎','lg':290,'asc':90,'inf':12,'icon':20,'t':1}}}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium');ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=2,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));puts=[]
        async def r(x):
            u=x.request.url
            if u.startswith(base):return await x.continue_()
            if 'signUp' in u:return await x.fulfill(json={'idToken':'t','refreshToken':'r','localId':'me1','expiresIn':'3600'})
            if 'firebasedatabase' in u:
                path=u.split('.app/')[1].split('.json')[0]
                if x.request.method=='PUT':
                    d=json.loads(x.request.post_data);puts.append(sorted(d.keys()))
                    if MODE=='old' and 'inf' in d:return await x.fulfill(status=401,json={'error':'Permission denied'})
                    d['t']=1;k=path.split('/');db.setdefault(k[0],{})[k[1]]=d;return await x.fulfill(json=d)
                if path=='incRank':
                    if MODE=='old' and 'inf' in u:return await x.fulfill(status=400,json={'error':'Index not defined'})
                    return await x.fulfill(json=db['incRank'])
                return await x.fulfill(json=None)
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500)
        await pg.evaluate("own[0]=1;INC.open();INC.state.all=1e290;INC.state.asc=3;INC.state.inf=8")
        await pg.click('.itabs button[data-t=rk]');await pg.wait_for_timeout(500)
        await pg.fill('.nform input','じぶん');await pg.click('.nform button');await pg.wait_for_timeout(2500)
        await pg.click('#inc .ichips button:nth-child(3)');await pg.wait_for_timeout(2500)
        print(MODE,'puts',puts[:3])
        print(await pg.evaluate("[...document.querySelectorAll('#inc .rrow')].map(e=>e.innerText.replace(/\\n/g,' '))"),await pg.evaluate("document.querySelector('#inc .irank').innerText.slice(0,80)"),errs)
        await pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/shots/rk_'+MODE+'.png');await b.close()
asyncio.run(main())
