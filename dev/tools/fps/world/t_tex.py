import asyncio,base64,sys
from playwright.async_api import async_playwright
src=open('world_tex.js').read()
html="<html><body><script>window.isLite=()=>false;"+"(()=>{"+src+";window.WT={worldTex,skyTex2,STY,HGT}})()</script></body></html>"
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1600,'height':900})
        er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
        await pg.set_content(html)
        r=await pg.evaluate("""()=>{const t0=performance.now();const out={};for(const st of Object.keys(WT.STY)){const m={st};const row=[];for(const k of Object.keys(WT.STY[st].t)){row.push([k,WT.worldTex(m,k).toDataURL('image/jpeg',.85)])}out[st]={tex:row,sky:WT.skyTex2(m).toDataURL('image/jpeg',.85)}}return[performance.now()-t0,out]}""")
        print('ms',r[0],er)
        import os;os.makedirs('tx',exist_ok=True)
        for st,v in r[1].items():
            open(f'tx/{st}_sky.jpg','wb').write(base64.b64decode(v['sky'].split(',')[1]))
            for k,d in v['tex']:open(f'tx/{st}_{k}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        await b.close()
asyncio.run(m())
