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
        import json,time,urllib.parse
        users={};saves={};rank={};n=[0];log=[]
        def mk(uid): return {'idToken':'T.'+uid,'refreshToken':'R.'+uid,'localId':uid,'expiresIn':'3600'}
        async def route(r):
            u=r.request.url
            if u.startswith(base) or u.startswith('data:'): return await r.continue_()
            P=urllib.parse.urlparse(u);body=r.request.post_data or ''
            H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Methods':'GET,PUT,POST,DELETE,PATCH','Access-Control-Allow-Headers':'*'}
            if r.request.method=='OPTIONS': return await r.fulfill(status=204,headers=H)
            async def out(x,st=200): await r.fulfill(status=st,headers=H,content_type='application/json',body=json.dumps(x))
            if 'securetoken' in P.netloc:
                uid=urllib.parse.parse_qs(body)['refresh_token'][0][2:]
                return await out({'id_token':'T.'+uid,'refresh_token':'R.'+uid,'user_id':uid,'expires_in':'3600'})
            if 'identitytoolkit' in P.netloc:
                name=P.path.split(':')[-1];j=json.loads(body);log.append((name,'idToken' in j))
                if name=='signUp':
                    if 'email' in j and j['email'] in users: return await out({'error':{'message':'EMAIL_EXISTS'}},400)
                    if 'idToken' in j: uid=j['idToken'][2:]
                    else: n[0]+=1;uid='u%d'%n[0]
                    if 'email' in j: users[j['email']]=(j['password'],uid)
                    return await out(mk(uid))
                if name=='signInWithPassword':
                    x=users.get(j['email'])
                    if not x or x[0]!=j['password']: return await out({'error':{'message':'INVALID_LOGIN_CREDENTIALS'}},400)
                    return await out(mk(x[1]))
                if name=='signInWithIdp':
                    if 'idToken' in j and 'g' in users: return await out({'errorMessage':'FEDERATED_USER_ID_ALREADY_LINKED'})
                    if 'g' not in users: users['g']=('',j['idToken'][2:] if 'idToken' in j else 'g1')
                    return await out({**mk(users['g'][1]),'email':'me@gmail.com'})
                if name=='delete':
                    for k,v in list(users.items()):
                        if v[1]==j['idToken'][2:]: del users[k]
                    return await out({})
            if 'firebasedatabase' in P.netloc:
                path=P.path[1:-5].split('/');m=r.request.method
                store=saves if path[0]=='saves' else rank if path[0]=='rank' else None
                if store is None: return await out(None)
                uid=path[1] if len(path)>1 else None
                if m=='PUT':
                    v=json.loads(body)
                    if isinstance(v.get('t'),dict): v['t']=int(time.time()*1000)
                    store[uid]=v;return await out(v)
                if m=='DELETE': store.pop(uid,None);return await out(None)
                v=store.get(uid)
                if len(path)>2: v=(v or {}).get(path[2])
                return await out(v)
            await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate; navs=[]; pg.on('framenavigated',lambda f:f==pg.main_frame and navs.append(1))
        async def load(ms=7000):
            await pg.wait_for_timeout(ms); await pg.wait_for_function("typeof cloud!=='undefined'&&typeof stats!=='undefined'",timeout=60000); await pg.wait_for_timeout(3000)
        await J("(()=>{own={1:5,2:1};stats.pt=777;stats.packs=3;saveOwn();saveStats();net.me.name='たろう';netSave()})()")
        await J("netToken()"); anon=await J("net.me.uid")
        await pg.click('#tabs button[data-tab=set]'); await pg.wait_for_timeout(800); await pg.screenshot(path='l1.png')
        await pg.fill('#account input[name=id]','Taro_1'); await pg.fill('#account input[name=pw]','short'); await pg.click('#account [data-a=new]'); await pg.wait_for_timeout(500)
        print('short',await J("document.querySelector('#account .amsg').textContent"))
        await pg.fill('#account input[name=pw]','password1'); await pg.click('#account [data-a=new]'); await pg.wait_for_timeout(1500); await pg.screenshot(path='l2.png')
        print('register',await J("[net.me.uid,JSON.stringify(net.me.acc)]"),anon,list(saves),log[-1])
        t0=saves[anon]['t']
        await J("(()=>{own[3]=9;saveOwn()})()"); await J("cloudSync()"); print('autosave',saves[anon]['t']>t0,'\\"3\\":9' in saves[anon]['d'])
        await pg.click('#account [data-a=out]'); await pg.wait_for_timeout(1500); print('logout',await J("[!!net.me.acc,net.me.name||null,Object.keys(own).length]"))
        # 新しい端末
        await J("(()=>{window.CLOUD_FREEZE=true;localStorage.clear()})()"); await pg.reload(timeout=90000,wait_until='domcontentloaded'); await load()
        await pg.click('#tabs button[data-tab=set]'); await pg.wait_for_timeout(500)
        await pg.fill('#account input[name=id]','taro_1'); await pg.fill('#account input[name=pw]','wrongpass'); await pg.click('#account [data-a=in]'); await pg.wait_for_timeout(800)
        print('wrong',await J("document.querySelector('#account .amsg').textContent"))
        await pg.fill('#account input[name=pw]','password1'); await pg.click('#account [data-a=in]'); await load(9000)
        ask=await J("!!document.getElementById('cloudask')")
        if ask: await pg.screenshot(path='lx.png'); await pg.click('#cloudask [data-a=cloud]'); await load()
        print('newdevice ask=',ask,await J("[JSON.stringify(own),stats.pt,net.me.name,net.me.uid,JSON.stringify(net.me.acc)]"))
        # 起動直後は競合しない
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await load(); print('reboot ask',await J("!!document.getElementById('cloudask')"))
        # 別端末が保存 → こちらは変化なし → 起動時に受け取る
        def remote(pt):
            v=saves[anon];d=json.loads(v['d']);s=json.loads(d['s']);s['pt']=pt;d['s']=json.dumps(s);saves[anon]={'v':1,'t':v['t']+5000,'d':json.dumps(d)}
        await J("cloudSync()"); remote(4321); await pg.reload(timeout=90000,wait_until='domcontentloaded'); await load(12000); print('pull',await J("[stats.pt,!!document.getElementById('cloudask')]"))
        # 両方で変化 → 選ぶ
        await J("cloudSync()"); remote(999); await J("(()=>{stats.pt=111;saveStats()})()"); await J("cloudSync()"); await pg.wait_for_timeout(500)
        await pg.screenshot(path='l3.png'); print('conflict',await J("!!document.getElementById('cloudask')"),'cloud pt kept', '999' in saves[anon]['d'])
        await pg.click('#cloudask [data-a=local]'); await pg.wait_for_timeout(1200); print('choose local',await J("stats.pt"),'111' in saves[anon]['d'])
        remote(555); await J("(()=>{stats.pt=222;saveStats()})()"); await J("cloudSync()"); await pg.wait_for_timeout(500); await pg.click('#cloudask [data-a=cloud]'); await load(); print('choose cloud',await J("[stats.pt,!!localStorage.getItem('hoshi_backup')]"))
        # Google
        await J("(()=>{setTab('set');showSettings()})()"); await pg.click('#account [data-a=out]'); await pg.wait_for_timeout(1500)
        await J("googleLogin('x.y.z')"); await pg.wait_for_timeout(1000); print('google',await J("[net.me.uid,JSON.stringify(net.me.acc),!!document.getElementById('cloudask')]"),list(saves))
        await J("(()=>{forget();net.me.uid=undefined;netSave()})()"); await J("netToken()"); await J("googleLogin('x.y.z')"); await pg.wait_for_timeout(1500)
        print('google again',await J("[net.me.uid,!!document.getElementById('cloudask')]"),log[-2:])
        await J("(()=>{document.getElementById('cloudask')?.remove();cloud.hold=false;setTab('set');showSettings()})()"); await pg.wait_for_timeout(500)
        await pg.click('#account [data-a=del]'); await pg.click('#account [data-a=del]'); await pg.wait_for_timeout(1500); print('delete',await J("!!net.me.acc"),list(saves),list(users))
        await pg.screenshot(path='l4.png')
        print('navigations',len(navs)); print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
