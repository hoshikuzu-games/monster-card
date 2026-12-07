import sys
t=open('check.py').read()
t=t.replace("pg.on('pageerror',lambda e:errs.append(str(e)[:300]))","pg.on('pageerror',lambda e:(errs.append(str(e)[:200]),print('PAGEERR',str(e.stack)[:500],flush=True)))")
a=t.index("        await pg.goto(base+'index.html')"); z=t.index("        print('errors'")
new='''        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        pre=sys.argv[2]
        await J("(()=>{for(let i=0;i<99;i+=3)own[i]=2;saveOwn();stats.pt=12345;saveStats()})()")
        for tab in ['gacha','battle','book','ach','rate','look','set']:
            await J("(()=>{document.querySelectorAll('.toast,.achpop').forEach(e=>e.remove());try{setTab('%s')}catch(e){};scrollTo(0,0)})()"%tab)
            await pg.wait_for_timeout(2500 if tab=='gacha' else 1200); await pg.screenshot(path=pre+tab+'.png')
        await J("(()=>{setTab('battle');bDeck(withDiff(NPCS2[0]))})()"); await pg.wait_for_timeout(1000); await pg.screenshot(path=pre+'deck.png')
        await J("(()=>{setTab('book');showDetail(3)})()"); await pg.wait_for_timeout(1000); await pg.screenshot(path=pre+'detail.png')
        print(await J("[document.getElementById('tabs').outerHTML.slice(0,900),[...document.body.children].map(e=>e.tagName+'#'+e.id+'.'+e.className).join(' ')]"))
'''
open('uirun.py','w').write(t[:a]+new+t[z:])
