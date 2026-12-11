c=open('core.js',encoding='utf-8').read()
mp=r'''
// ───── マルチプレイ(最大4人・ルームコード) ─────
const FB={key:'AIzaSyAfw3zQoY2hgQHkKo--LQhmLEbYCEVZf7k',db:'https://hoshikuzu-bf29e-default-rtdb.asia-southeast1.firebasedatabase.app',auth:'https://identitytoolkit.googleapis.com/v1/accounts:signUp',refresh:'https://securetoken.googleapis.com/v1/token'};
const NETK='hoshi_net',SNET='hoshi_star_net';
const nets=k=>{try{return JSON.parse(localStorage.getItem(k))||{}}catch{return{}}};
let me=nets(SNET),tok=null,exp=0;
function ident(){const mn=nets(NETK);return mn.acc&&mn.refresh?{refresh:mn.refresh,uid:mn.uid,acc:true}:{refresh:me.refresh,uid:me.uid,acc:false}}
async function token(){if(tok&&Date.now()<exp)return tok;const id=ident();
 const keep=(t,rf,uid,sec)=>{tok=t;exp=Date.now()+(Math.max(60,Math.min(3600,+sec||3600))-90)*1000;if(id.acc){const m=nets(NETK);m.refresh=rf;localStorage.setItem(NETK,JSON.stringify(m))}else{me={refresh:rf,uid};localStorage.setItem(SNET,JSON.stringify(me))}return t};
 if(id.refresh){const r=await fetch(`${FB.refresh}?key=${FB.key}`,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(id.refresh)});if(r.ok){const j=await r.json();return keep(j.id_token,j.refresh_token,j.user_id,j.expires_in)}if(r.status>=500||r.status===429)throw new Error('auth '+r.status);if(id.acc)throw new Error('relogin')}
 const r=await fetch(`${FB.auth}?key=${FB.key}`,{method:'POST',headers:{'Content-Type':'application/json'},body:'{"returnSecureToken":true}'});if(!r.ok)throw new Error('auth '+r.status);const j=await r.json();return keep(j.idToken,j.refreshToken,j.localId,j.expiresIn)}
async function req(method,path,body){const t=await token(),r=await fetch(`${FB.db}/${path}.json?auth=${t}`,{method,body:body===undefined?undefined:JSON.stringify(body)});if(!r.ok)throw new Error('db '+r.status);return r.json()}
const myUid=()=>ident().uid||me.uid;
const MC=[120,300,50,190],MX=4;
let room=null,mates={},mpBusy=false,mpMsg='',ctr=0,emo='',emoT=0,mpAt=0;
const myName=()=>S.nm||('回収員'+String(myUid()||'').slice(0,3));
function labTex(t,h){const c=document.createElement('canvas');c.width=256;c.height=64;const g=c.getContext('2d');g.font='bold 30px sans-serif';g.textAlign='center';g.fillStyle=`hsl(${h},90%,75%)`;g.shadowColor='#000';g.shadowBlur=6;g.fillText(t,128,42);return new T.CanvasTexture(c)}
const mk=[0,1,2].map(i=>{const g=new T.Group(),s=new T.Sprite(new T.SpriteMaterial({map:lmTex(MC[i+1]),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.scale.setScalar(5);const l=new T.Sprite(new T.SpriteMaterial({transparent:true,depthWrite:false}));l.scale.set(8,2,1);l.position.y=2.4;g.add(s,l);g.visible=false;sc.add(g);return{g,l,key:''}});
async function mpTick(){if(!room||mpBusy)return;mpBusy=true;try{const uid=myUid();
 await req('PUT',`star/rooms/${room}/${uid}`,{n:myName(),x:+cam.position.x.toFixed(1),y:+cam.position.y.toFixed(1),z:+cam.position.z.toFixed(1),s:S.stars,t:++ctr,e:emoT>Date.now()?emo:'',h:MC[0]});
 const all=(await req('GET',`star/rooms/${room}`))||{};const now=Date.now();
 for(const u in all){if(u===uid)continue;const d=all[u],m=mates[u];if(!m||m.t!==d.t){mates[u]=Object.assign(m||{p:new T.Vector3(d.x,d.y,d.z)},d,{seen:now,tp:new T.Vector3(d.x,d.y,d.z)})}}
 for(const u in mates)if(now-mates[u].seen>15000||!(u in all))delete mates[u];
 mpMsg='';}catch(e){mpMsg='通信エラー（再接続中）'}mpBusy=false}
function mpUpdate(dt){TM=1;if(!room)return;if(Date.now()-mpAt>900){mpAt=Date.now();mpTick()}
 const ids=Object.keys(mates).slice(0,3);let n=0;
 mk.forEach((m,i)=>{const u=ids[i];if(!u){m.g.visible=false;return}const d=mates[u];m.g.visible=true;d.p.lerp(d.tp,Math.min(1,dt*1.6));m.g.position.copy(d.p);const key=d.n+d.e;if(m.key!==key){m.key=key;m.l.material.map=labTex((d.n||'?')+(d.e?' '+d.e:''),MC[i+1]);m.l.material.needsUpdate=true}
  const dist=d.p.distanceTo(cam.position);TM+=dist<150?.2:.05;n++});
 if(n&&!done.mpb){done.mpb=1;chime([523,784,1047]);radio(['仲間が来ました！ 近くで集めると、お互いの収量が上がります。','smile'])}}
function teamHud(){if(!room){$('team').innerHTML='';return}const rows=Object.values(mates).slice(0,3).map(d=>{const dist=Math.round(d.p?d.p.distanceTo(cam.position):0);return`<span style="color:hsl(${MC[1]},90%,75%)">●</span> ${d.n} ${fmtJ(d.s)} <small>${dist}m${d.e?' '+d.e:''}</small>`});$('team').innerHTML=`👥 ${room}　収量×${TM.toFixed(2)}<br>`+rows.join('<br>')+(mpMsg?'<br>'+mpMsg:'')}
async function mpJoin(code,create){code=(code||'').toUpperCase().trim();if(!/^[A-Z0-9]{5}$/.test(code)){mpMsg='コードは英数字5文字です';shop();return}
 try{mpMsg='確認中…';shop();const uid=await (async()=>{await token();return myUid()})();
  if(!create){const a=(await req('GET',`star/rooms/${code}`))||{};await new Promise(r=>setTimeout(r,1600));const b=(await req('GET',`star/rooms/${code}`))||{};const act=Object.keys(b).filter(u=>u!==uid&&a[u]&&a[u].t!==b[u].t);if(!Object.keys(b).length){mpMsg='そのルームは見つかりません';shop();return}if(act.length>=MX-1){mpMsg='満員です（最大4人）';shop();return}}
  room=code;mates={};mpAt=0;mpMsg='';shop();top()}catch(e){mpMsg='つながりませんでした: '+e.message;shop()}}
async function mpLeave(){const r=room;room=null;mates={};TM=1;mk.forEach(m=>m.g.visible=false);try{await req('DELETE',`star/rooms/${r}/${myUid()}`)}catch{}shop();top()}
function rMp(el){$('shcr').textContent='フレンドと最大4人でいっしょに集める';el.innerHTML='';
 const add=h=>{const d=document.createElement('div');d.className='it';d.style.display='block';d.innerHTML=h;el.append(d);return d};
 const nd=add(`<span>なまえ<small>仲間に表示されます</small></span><input id="mpn" maxlength="8" value="${S.nm||''}" placeholder="${myName()}" style="width:100%;margin-top:6px;padding:9px;border-radius:9px;border:1px solid #fff5;background:#0008;color:#fff;font-size:.9rem">`);
 nd.querySelector('input').onchange=e=>{S.nm=e.target.value.slice(0,8);save()};
 if(!room){const d=add(`<span>ルームに入る<small>だれかがルームを作り、5文字のコードをフレンドに教えます。同じコードで入ると合流できます。</small></span><button type="button" id="mpc" style="margin-top:8px;width:100%">🚀 ルームを作る</button><div style="display:flex;gap:6px;margin-top:8px"><input id="mpi" maxlength="5" placeholder="コード" style="flex:1;padding:9px;border-radius:9px;border:1px solid #fff5;background:#0008;color:#fff;font-size:1rem;text-transform:uppercase"><button type="button" id="mpj" style="min-width:90px">入る</button></div>`);
  d.querySelector('#mpc').onclick=()=>{const A='ABCDEFGHJKMNPQRSTUVWXYZ23456789';let cd='';for(let i=0;i<5;i++)cd+=A[Math.random()*A.length|0];mpJoin(cd,true)};
  d.querySelector('#mpj').onclick=()=>mpJoin(d.querySelector('#mpi').value,false);
  if(mpMsg)add(`<span style="color:#ffb0b0">${mpMsg}</span>`)}
 else{const d=add(`<span>ルーム <b style="font-size:1.4rem;letter-spacing:.2em;color:#ffe27a">${room}</b><small>このコードをフレンドに送ろう（最大4人）。仲間が近いほど収量アップ：150m以内 +20%／遠くても +5%。いまの収量 ×${TM.toFixed(2)}</small></span>`);
  const L=['👋','✨','🚀','❤'];const eb=document.createElement('div');eb.style.cssText='display:flex;gap:8px;margin-top:8px';L.forEach(x=>{const b=document.createElement('button');b.type='button';b.textContent=x;b.style.cssText='flex:1;font-size:1.3rem';b.onclick=()=>{emo=x;emoT=Date.now()+4000;tone(900,.1,.08)};eb.append(b)});d.append(eb);
  const lv=document.createElement('button');lv.type='button';lv.textContent='ルームを出る';lv.style.cssText='margin-top:8px;width:100%';lv.onclick=mpLeave;d.append(lv);
  Object.values(mates).slice(0,3).forEach(m=>add(`<span>● ${m.n}<small>集めた星 ${fmtJ(m.s)} 個</small></span>`));if(mpMsg)add(`<span style="color:#ffb0b0">${mpMsg}</span>`)}}
'''
k="// ───── ループ ─────"
assert c.count(k)==1
c=c.replace(k,mp+k)
# call in frame
a="events(dt,now);if(tt>.4)collect(dt,now);"
assert c.count(a)==1
c=c.replace(a,"mpUpdate(dt);events(dt,now);if(tt>.4)collect(dt,now);")
a="cmpUpd();$('tool')"
assert c.count(a)==1
c=c.replace(a,"cmpUpd();teamHud();$('tool')")
# 発見ボーナス表示
c=c.replace("window.addEventListener('pagehide',save)","window.addEventListener('pagehide',save)")
# nova in room: deterministic
a="novaT-=dt;if(!nova&&novaT<=0&&started){"
assert c.count(a)==1
c=c.replace(a,"novaT-=dt;if(room&&!nova&&started){const w=Math.floor(Date.now()/90000);if(w!==novaW){novaW=w;let h=0;for(const ch of room+w)h=(h*31+ch.charCodeAt(0))>>>0;const r1=((h%1000)/1000),r2=(((h>>>10)%1000)/1000),r3=(((h>>>20)%1000)/1000);nova={p:new T.Vector3((r1-.5)*500,(r2-.5)*200,(r3-.5)*500-60),t:80-(Date.now()%90000)/1000};if(nova.t<20)nova=null;else{novaS.visible=true;msg('✨超新星が爆発！（仲間と共通の場所）')}}}if(!room&&!nova&&novaT<=0&&started){")
c=c.replace("let nova=null,novaT=35,","let novaW=-1,nova=null,novaT=35,")
open('core.js','w',encoding='utf-8').write(c)
h=open('part_head.tmp',encoding='utf-8').read()
h=h.replace('<h3>回収ポッド ─ ショップ</h3>','<div class="tb" id="shtabs"></div>')
h=h.replace('<div class="hud" id="cross">','<div class="hud" id="team"></div><div class="hud" id="cross">')
h=h.replace('<button class="btn" id="shopb" type="button" style="display:flex">🛒<br>納品<br>ショップ</button>','<button class="btn" id="shopb" type="button" style="display:flex">🛒<br>納品<br>ショップ</button><button class="btn" id="skb" type="button">🌳<br>スキル</button><button class="btn" id="mpb" type="button">👥<br>マルチ</button>')
h=h.replace("#rate{","#skb,#mpb{right:22px;width:52px;height:52px;font-size:.6rem;display:flex;background:#7fd8ff33;border-color:#7fd8ff}#skb{bottom:calc(env(safe-area-inset-bottom) + 218px)}#mpb{bottom:calc(env(safe-area-inset-bottom) + 278px)}#team{right:12px;top:calc(env(safe-area-inset-top) + 178px);font-size:.62rem;text-align:right;line-height:1.5;color:#dff}.tb{display:flex;gap:6px;margin-bottom:8px}.tb button{flex:1;padding:8px 4px;border-radius:10px;border:1px solid #fff4;background:#ffffff14;color:#fff;font-size:.74rem}.tb button.on{background:#ffd23d;color:#241200;font-weight:900}#rate{",1)
open('part_head.tmp','w',encoding='utf-8').write(h)
open('src.html','w',encoding='utf-8').write(h+c+'\n</script></body></html>\n')
