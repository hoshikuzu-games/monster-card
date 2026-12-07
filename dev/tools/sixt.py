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
        print('pools',await J("(()=>{const bad=[];const L=[...NPCS,...NPCS2,...BOSSES,...STAGES.map((s,i)=>storyNpc(i))];for(let f=1;f<=60;f++)L.push(towerNpc(f));for(const n of L)for(let k=0;k<40;k++){const t=n.mode==='story'?storyNpc(n.stage).foes:bPickFoes({...n,foes:undefined});if(t.length!==6||t.some(i=>!C[i])||new Set(t).size!==6){bad.push([n.id,t]);break}}return [L.length,bad.slice(0,6),Math.max(...C.map(c=>c[3]))]})()"))
        await J("(()=>{C.forEach((c,i)=>own[i]=2);setTab('battle');bMenu()})()"); await pg.wait_for_timeout(500)
        await J("bDeck(storyNpc(3))"); await pg.wait_for_timeout(500)
        await J("[...document.querySelectorAll('.bbar .mode')].find(b=>b.textContent==='おまかせ').click()"); await pg.wait_for_timeout(800)
        await pg.screenshot(path='f_deck.png')
        await J("document.querySelector('.bbar .bgo').click()"); await pg.wait_for_timeout(1300); await pg.screenshot(path='f_vs.png')
        await pg.wait_for_timeout(14000); await pg.screenshot(path='f_cmd.png')
        print(await J("[bt.team.me.length,bt.team.foe.length,bt.busy]"))
        await J("bSwitch(false)"); await pg.wait_for_timeout(600); await pg.screenshot(path='f_sw.png')
        print('start',await J("(()=>{const out=[];for(let i=0;i<STAGES.length;i++){bStart(storyNpc(i),[1,2,3,4,5,6]);if(bt.team.foe.length!==6||bt.team.foe.some(f=>!f))out.push(i)}for(const n of [...NPCS,...NPCS2,...BOSSES]){bStart(n,[1,2,3,4,5,6]);if(bt.team.foe.length!==6)out.push(n.id)}return out})()"))
        await J("bMenu()")
        # 3人のタワー引き継ぎ
        print('tower',await J("(()=>{tw().run={floor:4,team:[1,2,3],hp:[.5,0,1],items:{potion:1,revive:1,power:1},buff:{atk:1,hp:1,spd:1},gauge:0,foes:[4,5,6],pick:null,earned:10};bTower();const r=tw().run;return [r.team.length,r.hp,r.foes]})()"))
        await pg.wait_for_timeout(500); await pg.screenshot(path='f_tw.png')
        await J("(()=>{BQ=0;bStart(NPCS[0],[1,2,3,4,5,6]);bt.team.foe.forEach(f=>f.hp=1);bt.team.me.forEach(f=>{f.atk*=30;f.spd=999})})()")
        for _ in range(260):
            await pg.wait_for_timeout(1000)
            st=await J("[!!bt,bt&&bt.team.foe.filter(f=>f.hp>0).length,bt&&bt.busy]")
            if not st[0] or st[1]==0: break
            await J("(()=>{if(bt&&!bt.busy)bTurn({type:'move',k:0})})()")
        print('fight',st)
        await pg.wait_for_timeout(4000); await pg.screenshot(path='f_end.png')
        # 全滅まで自動で進む計算
        print('online',await J("(()=>{const me=[1,2,3,4,5,6].map(i=>fighterOf(i,999));const b={canon:['me','foe'],at:{me:0,foe:0},team:{me,foe:me},gauge:{me:100,foe:100}};return [netHash(b).length,NETV]})()"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
