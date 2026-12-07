import asyncio,functools,threading,http.server,json
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=1.5,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500);J=pg.evaluate
        await J("for(let i=0;i<C.length;i++)own[i]=1")
        res=[]
        for k in range(1):
            r_=await J("""async(k)=>{BQ=0;const mine=[];for(let i=0;i<C.length&&mine.length<TEAM;i+=Math.floor(C.length/TEAM))mine.push(i);
              bStart(NPCS[k%NPCS.length],mine.slice(0,TEAM));await new Promise(r=>setTimeout(r,300));
              let guard=0;const seen=new Set();while(bt&&!bt.over&&guard++<150){
                 const f=cur('me');if(f.hp<=0){await new Promise(r=>setTimeout(r,50));continue}
                 if(!bt.busy&&typeof bTurn==='function'){bTurn({type:'move',k:1+(guard%2)==1&&f.moves[1].pp>0?1:0})}
                 await new Promise(r=>setTimeout(r,60));for(const s of['me','foe'])seen.add(ABIL[cur(s).ab].n)}
              return [bt?[bt.over,bt.turn,bt.team.me.map(x=>x.hp).join(','),bt.team.foe.map(x=>x.hp).join(',')]:'gone',bt?.field?.n||'-',[...seen].join('/')]}""",k);res.append(r_)
        print(res,errs);await b.close()
asyncio.run(main())
