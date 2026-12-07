import re,sys,subprocess,asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
root=sys.argv[1]
s=open(root+'/index.html',encoding='utf-8').read()
for i,m in enumerate(re.finditer(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)):
    open(f's{i}.js','w').write(m.group(1))
    r=subprocess.run(['node','--check',f's{i}.js'],capture_output=True,text=True); print('script',i,r.returncode,r.stderr[:500])
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(viewport={'width':375,'height':720})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(8000)
        print('boot left:',await pg.evaluate("!!document.querySelector('#boot')"))
        await pg.screenshot(path='top.png')
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        # 旧データ(永久の持ち込み)からの返却
        await J("(()=>{stats.pt=100;stats.bag={potion:2,power:1,revive:1};delete stats.bagV2;delete stats.bagBack;saveStats()})()")
        await pg.reload(); await pg.wait_for_timeout(6000)
        print('refund',await J("[stats.pt,JSON.stringify(stats.bag),stats.bagBack]"))
        await J("shopOpen()"); await pg.wait_for_timeout(500); await J("document.querySelector('#detail .shop .sbuy[data-k=bpotion]').scrollIntoView({block:'center'})"); await pg.screenshot(path='shop.png')
        async def buy(k):
            await J("document.querySelector('#detail .sbuy[data-k=b%s]').click()"%k); await pg.wait_for_timeout(250)
            await J("document.querySelector('#detail .sbuy[data-k=b%s]').click()"%k); await pg.wait_for_timeout(300)
        for k in ('potion','potion','potion','potion','potion','revive'): await buy(k)
        print('bought',await J("[stats.pt,JSON.stringify(stats.bag)]"))
        await J("document.querySelector('#detail').remove()")
        r=await J("(()=>{own[1]=own[2]=own[3]=1;bStart(NPCS[0],[1,2,3]);const out=[JSON.stringify(bt.items.me),JSON.stringify(bt.paid)];const use=k=>{bt.items.me[k]--;bagUse(bt,k);out.push(k+':'+bt.items.me[k]+' stock='+(stats.bag[k]||0))};use('potion');use('potion');use('potion');use('revive');use('revive');use('power');return out})()")
        print(r)
        r=await J("(()=>{stats.bag={potion:5,power:0,revive:0};netLeave();bt=null;const n=towerNpc(1);towerBegin();return true})()")
        await pg.wait_for_timeout(500)
        print('tower deck',r)
        print(await J("(()=>{const carry=bagCarry();tw().run={floor:1,team:[1,2,3],hp:[1,1,1],paid:carry,items:bagStart(carry),buff:{atk:1,hp:1,spd:1},gauge:0,foes:npcTeam(towerNpc(1)),pick:null,earned:0};towerFight();bt.items.me.potion=2;bagUse(bt,'potion');return [JSON.stringify(bt.items.me),JSON.stringify(bt.paid),stats.bag.potion]})()"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
