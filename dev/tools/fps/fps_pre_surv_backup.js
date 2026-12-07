// ══ スターシューター(FPS)。CPU対戦のみ。銃は stats.guns、お絵描きの絵はこの端末の hoshi_gunart に保存 ══
(()=>{
if(!CanvasRenderingContext2D.prototype.roundRect)CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h){this.rect(x,y,w,h)};
const ART_KEY='hoshi_gunart',INV=60,DRAWMAX=12,PULL=150,PULL10=1350,DRAWCOST=200,REROLL=120;
const GR=['N','R','SR','SSR','UR'],GCOL=['#b9c2d0','#4fc8ff','#c27bff','#ffd23d','#ff5f7e'],GRATE=[45,32,16,5.5,1.5],GMUL=[1,1.08,1.18,1.3,1.46],GSELL=[20,40,100,300,1000],GAB=[1,1,2,3,3];
const TYPE={pistol:{n:'ハンドガン',dmg:24,rps:3.6,mag:12,rl:1.1,spr:.012,range:44,pel:1},
 smg:{n:'サブマシンガン',dmg:11,rps:10,mag:32,rl:1.5,spr:.038,range:34,pel:1},
 ar:{n:'アサルトライフル',dmg:17,rps:6.4,mag:26,rl:1.8,spr:.022,range:60,pel:1},
 shot:{n:'ショットガン',dmg:12,rps:1.25,mag:6,rl:2,spr:.085,range:18,pel:7},
 snipe:{n:'スナイパー',dmg:82,rps:.95,mag:4,rl:2.3,spr:.002,range:80,pel:1}};
const NAMES={pistol:['ミルキーポップ','コメットピストル','ルナリボルバー'],smg:['流星マシンガン','スターダストSMG','ネオンスプレー'],ar:['ギャラクシーAR','オリオンライフル','ノヴァブラスター'],shot:['ビッグバン散弾銃','クレーターショット','星屑ショットガン'],snipe:['北極星スナイパー','彗星の長銃','アンドロメダ']};
const AB={power:['威力アップ',8,30,v=>`威力+${v}%`],rapid:['速射',8,30,v=>`連射+${v}%`],mag:['大容量',20,80,v=>`装弾数+${v}%`],reload:['早業',15,45,v=>`リロード-${v}%`],
 vamp:['吸収',5,16,v=>`与ダメージの${v}%回復`],boom:['爆発弾',10,28,v=>`${v}%で着弾が爆発`],pierce:['貫通',1,1,()=>'敵をつらぬく'],speed:['俊足',6,18,v=>`移動速度+${v}%`],
 crit:['会心',8,28,v=>`${v}%でダメージ2倍`],freeze:['氷結',15,40,v=>`${v}%で敵の足を止める`],aim:['吸い付き照準',25,60,v=>`照準補正+${v}%`],twin:['二連',8,25,v=>`${v}%でもう1発`]};
const MAPS=[{n:'星の市街地',sky:['#070a24','#2b1b5e','#a0508f'],floor:'#2a2f45',wall:'#4a5580',glow:'#62e8ff',g:[
'######################','#a...#.......#......b#','#a.a.#..BB...#..B.b.b#','#....B.......B.......#','##.###...##.....###.##','#.......P##P.........#','#..BB....##....BB....#','#......B.........#...#','#.#........BB....#...#','#.#...P..........P...#','#.###....B..B....###.#','#...P..........P...#.#','#...#....BB........#.#','#...#.........B......#','#....BB....##....BB..#','#.........P##P.......#','##.###.....##...###.##','#.......B.......B....#','#a.a.B..#...BB..#.b.b#','#a......#.......#...b#','######################']},
 {n:'月面クレーター基地',sky:['#020308','#0d1830','#27486a'],floor:'#6a6c78',wall:'#8d93a6',glow:'#ffd23d',g:[
'######################','#a.a......##.......bb#','#a....BB..##..BB....b#','#.....B........B.....#','#..P......BB......P..#','#.....##......##.....#','#.BB..#........#..BB.#','#.....#..P..P..#.....#','###.....B....B.....###','#.......B.BB.B.......#','#..BB.....BB.....BB..#','#.......B.BB.B.......#','###.....B....B.....###','#.....#..P..P..#.....#','#.BB..#........#..BB.#','#.....##......##.....#','#..P......BB......P..#','#.....B........B.....#','#a....BB..##..BB....b#','#aa.......##......b.b#','######################']}];
const HGT={'#':3.2,P:5.2,B:1.15},CS=2;
const DIFF=[{n:'かんたん',react:.75,acc:.3,dmg:.4,mul:1},{n:'ふつう',react:.5,acc:.45,dmg:.55,mul:1.3},{n:'つよい',react:.3,acc:.62,dmg:.75,mul:1.6}];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const clamp=(v,a,b)=>v<a?a:v>b?b:v,rand=(a,b)=>a+Math.random()*(b-a),pickA=a=>a[rnd(a.length)];
// ── 保存 ──
function G(){const g=stats.guns||(stats.guns={});g.list||(g.list=[]);g.eq||(g.eq=['base','']);g.seq||(g.seq=1);g.map|=0;g.diff??=0;g.auto??=1;g.sens??=1;return g}
let art=null;const arts=()=>{if(!art)try{art=JSON.parse(localStorage.getItem(ART_KEY))||{}}catch{art={}}return art};
const saveArt=()=>{try{localStorage.setItem(ART_KEY,JSON.stringify(arts()));return true}catch{return false}};
const BASE={id:'base',t:'pistol',r:0,a:[],n:'訓練用ハンドガン'};
const gunById=id=>id==='base'?BASE:G().list.find(g=>g.id===id);
function rollRar(min=0){let x=Math.random()*100,r=0;for(let k=0;k<5;k++){if(x<GRATE[k]){r=k;break}x-=GRATE[k]}return Math.max(r,min)}
function rollAb(r){const keys=Object.keys(AB),out=[];while(out.length<GAB[r]){const k=pickA(keys);if(out.some(a=>a[0]===k))continue;const [,lo,hi]=AB[k];out.push([k,Math.round(lo+(hi-lo)*(r/4*.6+Math.random()*.4))])}return out}
function newGun(t,r,name,drawn){const g=G();return{id:'g'+Date.now().toString(36)+(g.seq++),t,r,a:rollAb(r),n:name||pickA(NAMES[t]),...(drawn?{d:1}:{})}}
function gunStat(g){const t=TYPE[g.t],a=Object.fromEntries(g.a),p=k=>(a[k]||0)/100;
 return{...t,a,dmg:t.dmg*GMUL[g.r]*(1+p('power')),rps:t.rps*(1+p('rapid')),mag:Math.round(t.mag*(1+p('mag'))),rl:t.rl*(1-p('reload'))}}
// ── 銃の絵(銃口は左) ──
const gunCache={};
function gunCanvas(g){const key=g.id+g.t+g.r;if(gunCache[key])return gunCache[key];const c=document.createElement('canvas');c.width=360;c.height=220;const x=c.getContext('2d'),src=g.d&&arts()[g.id];
 if(src){const im=new Image();im.onload=()=>{x.save();x.shadowColor='#fff';x.shadowBlur=3;for(let k=0;k<5;k++)x.drawImage(im,0,0,360,220);x.shadowColor=GCOL[g.r];x.shadowBlur=18;x.drawImage(im,0,0,360,220);x.restore();gunCache[key].dispatchEvent(new Event('art'))};im.src=src;return gunCache[key]=c}
 const col=GCOL[g.r];x.lineJoin='round';x.lineCap='round';
 const grad=(y0,y1,a,b,cc)=>{const q=x.createLinearGradient(0,y0,0,y1);q.addColorStop(0,a);q.addColorStop(.45,b);q.addColorStop(1,cc);return q};
 const part=(d,f,s='#0b0d18')=>{const p=new Path2D(d);x.fillStyle=f;x.fill(p);x.strokeStyle=s;x.lineWidth=4;x.stroke(p)};
 const body=grad(60,140,'#e9eefc','#7a84a6','#262b42'),dark=grad(60,200,'#656c88','#30354c','#151827'),acc=grad(60,140,'#fff',col,'#35204a');
 const grip=(gx,gy)=>part(`M${gx} ${gy}Q${gx+34} ${gy-4} ${gx+44} ${gy+6}L${gx+62} ${gy+74}Q${gx+48} ${gy+88} ${gx+24} ${gy+82}L${gx+4} ${gy+24}Z`,dark);
 if(g.t==='pistol'){grip(206,104);part('M92 72H262Q276 76 272 94L262 112H104L92 100Z',body);part('M104 82H244L238 94H110Z',acc);part('M180 112Q184 140 212 136',"rgba(0,0,0,0)");}
 else if(g.t==='smg'){grip(232,112);part('M150 112L184 112L170 184Q158 190 146 182Z',dark);part('M56 82H104V104H56Z',dark);part('M100 66H280Q300 70 298 90L290 116H112L100 104Z',body);part('M120 78H262L256 94H126Z',acc);part('M290 74L338 82L334 120L294 108Z',dark);part('M150 66L158 48H236L244 66',dark)}
 else if(g.t==='ar'){grip(224,112);part('M148 112H190Q192 150 170 188Q152 192 138 178Q154 150 148 112Z',dark);part('M10 84H92V96H10Z',dark);part('M78 74H170V112H86Z',body);part('M150 66H266Q286 70 282 92L274 116H150Z',body);part('M92 84H246L240 98H98Z',acc);part('M274 72L346 86Q354 104 342 136L300 128L276 112Z',dark);part('M158 66L168 44H236L250 66Z',dark)}
 else if(g.t==='shot'){grip(236,110);part('M16 70H210V88H16Z',body);part('M16 90H190V104H16Z',dark);part('M70 96H152Q160 112 148 120H76Q64 110 70 96Z',acc);part('M196 66H274Q292 72 288 96L276 116H196Z',body);part('M212 78H262L258 92H214Z',acc);part('M276 78L346 108Q352 128 336 148L270 112Z',grad(80,150,'#c98a55','#8a5230','#3f2214'))}
 else{grip(232,114);part('M4 90H168V100H4Z',dark);part('M4 82H34V108H4Z',dark);part('M150 76H268Q286 82 280 102L268 118H158Z',body);part('M168 86H254L248 100H172Z',acc);part('M270 82L348 90V132L318 136L296 112L272 114Z',dark);part('M146 46H252Q262 56 252 66H146Q136 56 146 46Z',body);part('M166 66V78M232 66V78',dark);x.fillStyle=col;x.beginPath();x.ellipse(145,56,5,9,0,0,7);x.fill()}
 x.fillStyle='#ffffffaa';x.fillRect(120,70,110,3);x.fillStyle=col;x.shadowColor=col;x.shadowBlur=14;for(let k=0;k<=g.r;k++){x.beginPath();x.arc(252-k*13,106,3.600,0,7);x.fill()}x.shadowBlur=0;return gunCache[key]=c}
const gunImg=g=>{const c=document.createElement('canvas');c.width=360;c.height=220;const x=c.getContext('2d'),s=gunCanvas(g);x.drawImage(s,0,0);s.addEventListener('art',()=>{x.clearRect(0,0,360,220);x.drawImage(s,0,0)});return c};
const abHtml=g=>g.a.length?g.a.map(([k,v])=>`<i><b>${AB[k][0]}</b>${AB[k][3](v)}</i>`).join(''):'<i>能力なし</i>';
// ── カード ──
const owned=()=>C.map((c,i)=>i).filter(i=>own[i]).sort((a,b)=>cpow(b)-cpow(a));
const hpOf=i=>i===MIOC?Math.round(50+Math.max(0,cpow(i)-C[i][3])*.55):Math.round(110+(i===undefined?0:cpow(i)||10)*.55);
function myCard(){const l=owned(),g=G();return own[g.pick]?g.pick:l[0]}
const faceSrc=i=>IMG[C[i][1]];
const faceHtml=i=>faceSrc(i)?`<img src="${faceSrc(i)}" alt=""${posAttr(C[i][1])}>`:MOB;
const mobSrc=()=>'data:image/svg+xml,'+encodeURIComponent(MOB.includes('xmlns')?MOB:MOB.replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"')).replace(/currentColor/g,'%23c9cfee');
// ════ 順位帯と反映 ════
const TIERS=[[0,'ブロンズ','#d08a55',0],[1100,'シルバー','#cfd8ea',200],[1200,'ゴールド','#ffd23d',400],[1350,'プラチナ','#6ff0e0',800],[1500,'ダイヤ','#7fb4ff',1500],[1700,'マスター','#ff6fd0',3000]];
const O=()=>{const g=G();return g.on||(g.on={rate:1000,win:0,lose:0,kill:0,got:0})};
const tierIdx=r=>TIERS.reduce((n,t,k)=>r>=t[0]?k:n,0),played=()=>{const o=stats.guns?.on;return !!o&&o.win+o.lose>0},myTier=()=>played()?tierIdx(O().rate):-1;
const tierTag=r=>{const t=TIERS[tierIdx(r)];return`<i class="ftier" style="--t:${t[2]}">${t[1]}</i>`};
function favCard(){let best=-1,n=0;for(const [i,k] of Object.entries(stats.guns?.ck||{}))if(k>n&&C[i]){n=k;best=+i}return best}
window.fpsDeco=(d,i)=>{const k=stats.guns?.ck?.[i]||0;if(!k)return;const fav=favCard()===i;if(!fav&&k<10)return;const t=TIERS[Math.max(0,myTier())],has=myTier()>=0;
 if(fav){d.classList.add('fpsfav');d.style.setProperty('--fps',has?t[2]:'#d8ff2e')}d.insertAdjacentHTML('beforeend',`<i class="fpsb">🔫${fav?'愛用'+(has?'・'+t[1]:''):''} ${k}K</i>`)};
window.fpsLine=()=>{if(Math.random()>.55)return'';const k=myTier(),f=favCard(),a=[];if(k>=0)a.push(`FPS、${TIERS[k][1]}ランクなんですね。かっこいいです！`);if(k>=4)a.push('お店でも噂ですよ、すごい撃ち手がいるって。');if(f>=0)a.push(`${C[f][0]}、すっかり相棒ですね。`);return a.length?a[rnd(a.length)]:''};
window.fpsDetail=i=>{const k=stats.guns?.ck?.[i]||0;if(!k)return'';const fav=favCard()===i,r=myTier(),t=TIERS[Math.max(0,r)],c=fav&&r>=0?t[2]:'#d8ff2e';return`<p class="fpsline" style="--fps:${c}"><span>🔫 FPS 通算 <b>${k}</b>キル</span>${fav?`<em>愛用カード${r>=0?'・'+t[1]:''}</em>`:''}</p>`};
function title(){const h=document.querySelector('h1');if(!h)return;let t=document.getElementById('fpstitle');const k=myTier();if(k<0){t?.remove();return}if(!t){t=el('div');t.id='fpstitle';h.after(t)}t.style.setProperty('--t',TIERS[k][2]);t.textContent=`🔫 FPS ${TIERS[k][1]}・${O().rate}`}
const rankEntry=()=>{const o=O(),f=favCard();return{name:net.me.name,rate:num(o.rate,0,99999,1000),win:num(o.win,0,999999,0),lose:num(o.lose,0,999999,0),kill:num(o.kill,0,999999,0),card:num(f>=0?f:myCard()??0,0,999,0),t:{'.sv':'timestamp'}}};
async function pushRank(){if(!net.me.name||!played())return;await netToken();await netReq('PUT','fpsRank/'+net.me.uid,rankEntry())}
let topCache=null;
async function fpsTop(){if(topCache&&Date.now()-topCache.at<30000)return topCache.list;const j=await netReq('GET','fpsRank',undefined,`&orderBy=${encodeURIComponent('"rate"')}&limitToLast=50`);
 const list=Object.entries(j||{}).map(([uid,v])=>({uid,name:cleanName(v?.name)||'？',rate:num(v?.rate,0,99999),win:num(v?.win,0,999999),lose:num(v?.lose,0,999999),kill:num(v?.kill,0,999999),card:num(v?.card,0,C.length-1)})).sort((a,b)=>b.rate-a.rate);topCache={at:Date.now(),list};return list}
// 今までのランキングの名前の横にも、FPSの順位帯を出す
window.fpsMark=async(box,top)=>{try{const m=new Map((await fpsTop()).map(v=>[v.uid,v.rate]));top.forEach((v,k)=>{const n=box.children[k]?.querySelector('.ri b');if(n&&m.has(v.uid))n.insertAdjacentHTML('beforeend',' '+tierTag(m.get(v.uid)))})}catch{}};
// 試合の結果を反映する（res: 1勝ち 0引き分け -1負け）
function applyOnline(res){const o=O(),before=o.rate;if(res>0){o.rate+=25;o.win++}else if(res<0){o.rate=Math.max(0,o.rate-15);o.lose++}else if(res===0)o.draw=(o.draw||0)+1;
 let bonus=0,up='';const k=tierIdx(o.rate);while(o.got<k){o.got++;bonus+=TIERS[o.got][3];up=TIERS[o.got][1]}stats.pt+=bonus;delete o.pend;return{diff:o.rate-before,bonus,up}}
function pageRank(m){const o=O();m.append(el('div','fme',played()?`${tierTag(o.rate)}<b>${o.rate}</b><small>オンライン ${o.win}勝${o.lose}敗・${o.kill}キル</small>`:'<small>オンライン対戦をすると順位がつきます</small>'));
 const k=myTier();m.append(el('div','ftiers',TIERS.map((t,i)=>`<span style="--t:${t[2]}"${i===k?' class="on"':''}><b>${t[1]}</b>${t[0]||'〜'}${t[3]?`<small>昇格 +${t[3]}pt</small>`:''}</span>`).join('')));
 const f=favCard();if(f>=0)m.append(el('p','fnote',`愛用カード：<b>${esc(C[f][0])}</b>（通算${G().ck[f]}キル）。図鑑のカードに順位の枠が付きます。`));
 const list=el('div','frank','<p class="fnote">読み込み中…</p>');m.append(list);
 (async()=>{try{await netToken();await pushRank();topCache=null;const top=await fpsTop();if(!list.isConnected)return;list.replaceChildren(...(top.length?top.map((v,i)=>el('div','frow'+(v.uid===net.me.uid?' mine':''),`<b class="no">${i+1}</b><span class="fth" style="--c:${R[C[v.card][2]][0]}">${faceHtml(v.card)}</span><span class="fri"><b>${esc(v.name)} ${tierTag(v.rate)}</b><small>${v.win}勝${v.lose}敗・${v.kill}キル</small></span><em>${v.rate}</em>`)):[el('p','fnote','まだ誰もいません。オンライン対戦で一番乗り！')]))}catch(e){if(list.isConnected)list.innerHTML=`<p class="fnote">${netError(e)}</p>`}})()}
// ════ オンライン対戦（1対1） fpsRooms / fpsQueue ════
const FPSV='fps3-'+C.length,WINK=5;
let N=null;// 部屋・マッチングの状態
function netStop(drop=true){const n=N;if(!n)return;N=null;n.dead=true;n.stop?.();clearInterval(n.tick);clearInterval(n.beat);clearTimeout(n.join);
 if(n.queued&&drop)netReq('DELETE','fpsQueue/'+net.me.uid).catch(()=>{});
 if(n.code&&!n.started&&drop)netReq(n.role==='h'?'DELETE':'PUT',n.role==='h'?'fpsRooms/'+n.code:`fpsRooms/${n.code}/quit/g`,n.role==='h'?undefined:true).catch(()=>{})}
addEventListener('pagehide',()=>{if(!net.tok)return;const u=p=>`${FB.db}/${p}.json?auth=${net.tok}`;if(N?.queued)fetch(u('fpsQueue/'+net.me.uid),{method:'DELETE',keepalive:true}).catch(()=>{});if(N?.code)fetch(u(`fpsRooms/${N.code}/quit/${N.role}`),{method:'PUT',body:'true',keepalive:true}).catch(()=>{})});
function myData(){const me=myCard(),g=G();let guns=g.eq.map(gunById).filter(Boolean);if(!guns.length)guns=[BASE];return{uid:net.me.uid,name:net.me.name,rate:num(O().rate,0,99999,1000),card:me,pw:num(cpow(me),0,99999,0),guns:guns.map(x=>({t:x.t,r:x.r,a:x.a}))}}
function readFoe(d){const card=num(d?.card,0,C.length-1,0),pw=num(d?.pw,0,C[card][3]+LVMAX*LVUP+AWMAX+GODMAX*GODUP+20000,0);
 const guns=Object.values(d?.guns||{}).slice(0,2).map((x,k)=>{const t=TYPE[x?.t]?x.t:'pistol',r=num(x?.r,0,4,0),seen=new Set,a=Object.values(x?.a||{}).slice(0,GAB[r]).filter(q=>AB[q?.[0]]&&!seen.has(q[0])&&seen.add(q[0])).map(q=>[q[0],num(q[1],AB[q[0]][1],AB[q[0]][2])]);return{id:'foe'+t+r+k,t,r,a,n:'相手の銃'}});
 return{card,pw,guns:guns.length?guns:[BASE],name:cleanName(d?.name)||'？',rate:num(d?.rate,0,99999,1000),hp:card===MIOC?Math.round(50+Math.max(0,pw-C[card][3])*.55):Math.round(110+(pw||10)*.55)}}
function waitBox(html){const m=root.querySelector('main');if(!m)return;m.innerHTML=`<div class="fwait"><div class="fspin"></div>${html}</div>`;const b=el('button','fgo','やめる');b.type='button';b.onclick=()=>{netStop();lobby()};m.append(b)}
async function makeRoom(){let code,old;for(let k=0;k<5;k++){code=String(100000+rnd(900000));old=await netReq('GET',`fpsRooms/${code}/created`);if(!old||Date.now()-old>3700000)break;code=null}if(!code)throw new Error('room');
 await netReq('PUT','fpsRooms/'+code,{v:FPSV,created:{'.sv':'timestamp'},map:G().map,host:myData()});return code}
function watchRoom(n){n.stop?.();n.stop=netWatch('fpsRooms/'+n.code,d=>{if(N!==n||n.started||!d?.host||!d.guest)return;n.started=true;clearTimeout(n.join);n.stop();let foe;try{foe=readFoe(n.role==='h'?d.guest:d.host)}catch{netStop();return lobby('相手のデータが読めませんでした')}
 const code=n.code,role=n.role;N=null;startGame({code,role,foe,map:num(d.map,0,MAPS.length-1,0)})})}
const fail=(n,e)=>{if(N!==n)return;netStop();lobby(netError(e))};
async function hostRoom(){netStop();const n=N={role:'h'};waitBox('<p>部屋を作っています…</p>');
 try{await netToken();const code=await makeRoom();if(N!==n)return netReq('DELETE','fpsRooms/'+code).catch(()=>{});n.code=code;waitBox(`<p>この合言葉を友達に伝えてください</p><b class="fcode">${code}</b><p>友達が入ると始まります</p>`);watchRoom(n)}catch(e){fail(n,e)}}
async function joinRoom(code){netStop();const n=N={role:'g'};waitBox('<p>部屋を探しています…</p>');
 try{await netToken();const d=await netReq('GET','fpsRooms/'+code);if(N!==n)return;const no=t=>{netStop();lobby(t)};if(!d?.host)return no('その合言葉の部屋はありません');if(d.guest||d.quit)return no('その部屋はもう使われています');if(d.v!==FPSV)return no('ゲームの版が違います。2人ともページを開き直してください');if(d.host.uid===net.me.uid)return no('自分の部屋には入れません');
  await netReq('PUT',`fpsRooms/${code}/guest`,myData());if(N!==n)return;n.code=code;waitBox('<p>対戦を準備しています…</p>');watchRoom(n)}catch(e){fail(n,e)}}
// ランダム: 列に並び、uidが大きい側が小さい側の match に部屋番号を書く（カードバトルと同じ方式）
async function randomMatch(){netStop();const n=N={queued:true,until:Date.now()+120000,skip:new Set,q:null,offset:0,busy:false};waitBox('<p>相手を探しています…</p><p>2分たっても見つからなければ終了します</p>');
 const put=()=>netReq('PUT','fpsQueue/'+net.me.uid,{name:net.me.name,rate:num(O().rate,0,99999,1000),t:{'.sv':'timestamp'}});
 const enter=(code,role,other)=>{n.stop?.();clearInterval(n.tick);clearInterval(n.beat);n.queued=false;netReq('DELETE','fpsQueue/'+net.me.uid).catch(()=>{});n.code=code;n.role=role;waitBox('<p>相手が見つかりました！</p>');n.join=setTimeout(()=>{if(N===n&&!n.started){netStop();randomMatch()}},15000);watchRoom(n)};
 async function step(){if(N!==n||n.busy||!n.q||document.hidden)return;if(Date.now()>n.until){netStop();return lobby('相手が見つかりませんでした。時間をおくか、合言葉で友達と対戦してね')}
  const uid=net.me.uid,mine=n.q[uid];if(!mine||typeof mine.t!=='number')return;if(mine.t!==n.lastT){n.lastT=mine.t;n.offset=mine.t-Date.now()}
  if(mine.match){const by=String(mine.match.by),code=String(mine.match.code||'');n.busy=true;if(by===uid){await netReq('DELETE',`fpsQueue/${uid}/match`).catch(()=>{});n.busy=false;return}
   try{if(!/^\d{6}$/.test(code))throw 0;const d=await netReq('GET','fpsRooms/'+code);if(N!==n)return;if(!d?.host||d.host.uid!==by||d.guest||d.quit||d.v!==FPSV)throw 0;await netReq('PUT',`fpsRooms/${code}/guest`,myData());if(N!==n)return;enter(code,'g',by)}catch{n.skip.add(by);await put().catch(()=>{});n.busy=false}return}
  const now=Date.now()+n.offset,list=[];for(const [k,v] of Object.entries(n.q)){if(k===uid||!v)continue;const age=now-(+v.t||0);if(age>75000){netReq('DELETE','fpsQueue/'+k).catch(()=>{});continue}if(age<55000&&!v.match&&k<uid&&!n.skip.has(k))list.push([k,v])}
  if(!list.length)return;const r=O().rate;list.sort((a,b)=>Math.abs((+a[1].rate||0)-r)-Math.abs((+b[1].rate||0)-r));const target=list[0][0];n.busy=true;let code=null;
  try{await netReq('PUT',`fpsQueue/${uid}/match`,{by:uid});code=await makeRoom();if(N!==n)throw 0;await netReq('PUT',`fpsQueue/${target}/match`,{by:uid,code});if(N!==n)throw 0;enter(code,'h',target)}
  catch(e){if(code)netReq('DELETE','fpsRooms/'+code).catch(()=>{});if(N===n){await netReq('DELETE',`fpsQueue/${uid}/match`).catch(()=>{});setTimeout(()=>n.busy=false,400+rnd(500))}}}
 try{await netToken();if(N!==n)return;await put();if(N!==n)return;n.stop=netWatch('fpsQueue',d=>{n.q=d||{};step()});n.tick=setInterval(step,1000);n.beat=setInterval(()=>{if(!document.hidden&&!n.busy)put().catch(()=>{})},20000)}catch(e){fail(n,e)}}
function pageNet(m){const o=O(),ready=!!net.me.name&&myCard()!==undefined;
 m.append(el('div','fbanner',`<b>オンライン 1対1</b><small>先に${WINK}回倒した方の勝ち（3分）</small><div>${played()?tierTag(o.rate):''} レート <em>${o.rate}</em></div>`));
 const nf=nameForm(()=>lobby());m.append(nf);
 const btn=(t,cls,fn)=>{const b=el('button','fgo '+cls,t);b.type='button';b.disabled=!ready;b.onclick=()=>{se('bsel',1.4);fn()};m.append(b);return b};
 btn('🎲 ランダム対戦<small>待っている人と自動でマッチング</small>','',randomMatch);btn(`部屋を作る<small>合言葉を友達に伝える・マップは「出撃」で選んだ${MAPS[G().map].n}</small>`,'gold',hostRoom);
 const j=el('div','fjoin');const code=el('input','fname');code.inputMode='numeric';code.maxLength=6;code.placeholder='6桁の合言葉';const go=el('button','','入る');go.type='button';go.disabled=!ready;go.onclick=()=>{const v=code.value.replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248)).replace(/\D/g,'');if(v.length!==6)return lobby('6桁の数字を入れてください');joinRoom(v)};j.append(code,go);m.append(j);
 const me=myCard();m.append(el('p','fnote',`${ready?'':'ニックネームの登録とカードが必要です。<br>'}出撃キャラ：${me===undefined?'なし':esc(C[me][0])}（「出撃」で変更）。装備中の銃を使います。描いた絵は相手には見えません。<br>勝ち +25、負け -15、勝つと80pt。途中で抜けると負けです。`))}
// ════ ロビー ════
let root=null,page='go';
function open(p){close();if(O().pend){applyOnline(-1);saveStats();setTimeout(()=>lobby('前のオンライン対戦は途中で終わったため、負けになりました'),50)}vpLock(true);root=el('div');root.id='fps';document.body.append(root);document.documentElement.classList.add('fpson');page=p||'go';lobby()}
function vpLock(on){try{const m=document.querySelector('meta[name=viewport]');if(!m)return;if(on){if(m.dataset.o===undefined)m.dataset.o=m.content;m.content='width=device-width,initial-scale=1,minimum-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'}else if(m.dataset.o!==undefined){m.content=m.dataset.o;delete m.dataset.o}}catch{}}
function close(){vpLock(false);netStop();stopGame();title();root?.remove();root=null;document.documentElement.classList.remove('fpson')}
function lobby(note=''){const y=root.scrollTop;root.className='lobby';const g=G();
 root.innerHTML=`<header><button type="button" class="fx">✕ とじる</button><h2>STAR SHOOTER</h2><span class="fpt">${stats.pt}pt</span></header>
 <nav>${[['go','出撃'],['net','対戦'],['rank','順位'],['gacha','銃ガチャ'],['draw','お絵描き'],['arm','武器庫']].map(([k,n])=>`<button type="button" data-p="${k}"${k===page?' class="on"':''}>${n}</button>`).join('')}</nav>${note?`<p class="fnote">${note}</p>`:''}<main></main>`;
 root.querySelector('.fx').onclick=()=>{se('bsel',1.4);close()};
 root.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{se('pa',1.1);netStop();page=b.dataset.p;lobby();root.scrollTop=0});
 const m=root.querySelector('main');({go:pGo,net:pageNet,rank:pageRank,gacha:pGacha,draw:pDraw,arm:pArm})[page](m,g);root.scrollTop=y}
function slotCard(id,label,k){const g=gunById(id),b=el('button','fslot');b.type='button';if(g){b.style.setProperty('--c',GCOL[g.r]);b.append(el('small','',label),gunImg(g),el('b','',`<em>${GR[g.r]}</em>${esc(g.n)}`))}else b.append(el('small','',label),el('b','','なし（武器庫で装備）'));b.onclick=()=>{se('pa',1.1);page='arm';lobby();root.scrollTop=0};return b}
function pGo(m,g){const list=owned(),me=myCard();
 if(me===undefined){m.append(el('p','fnote','カードがまだありません。先にカードガチャで1枚手に入れよう！'));return}
 const hero=el('div','fhero',`<div class="fcard" style="--c:${R[C[me][2]][0]}">${faceHtml(me)}</div><div><small>出撃キャラ</small><b>${esc(C[me][0])}</b><span>【${C[me][2]}】力${cpow(me)}</span><span>HP <em>${hpOf(me)}</em></span></div>`);
 const pk=el('div','fpick');list.slice(0,60).forEach(i=>{const b=el('button',i===me?'on':'',faceHtml(i)+`<small>${hpOf(i)}</small>`);b.type='button';b.title=C[i][0];b.style.setProperty('--c',R[C[i][2]][0]);if(!faceSrc(i))b.style.background=R[C[i][2]][0];b.onclick=()=>{se('pa',1.1);const x=pk.scrollLeft;g.pick=i;saveStats();lobby();const n=root.querySelector('.fpick');if(n)n.scrollLeft=x};pk.append(b)});
 const slots=el('div','fslots');slots.append(slotCard(g.eq[0],'メイン武器',0),slotCard(g.eq[1],'サブ武器',1));
 const seg=(title,arr,key)=>{const d=el('div','fseg',`<small>${title}</small>`);arr.forEach((a,k)=>{const b=el('button',g[key]===k?'on':'',a.n);b.type='button';b.onclick=()=>{se('pa',1.1);g[key]=k;saveStats();lobby()};d.append(b)});return d};
 const go=el('button','fgo','出撃する');go.type='button';go.onclick=()=>{se('vs',1.2);startGame()};
 m.append(hero,pk,slots,seg('マップ',MAPS,'map'),seg('つよさ',DIFF,'diff'),go,el('p','fnote',`3対3のチーム戦・先に12回倒すか3分で決着（相手はCPU）。勝利 +${Math.round(80*DIFF[g.diff].mul)}pt、倒した数でも加算。<br>戦績 ${g.w||0}勝 ${g.l||0}敗・通算${g.k||0}キル`))}
// ── 銃ガチャの演出: 補給ケースが落ちる → 色が上がる → フタが開く → 立体の銃が回りながら出る ──
const lite=()=>document.documentElement.classList.contains('lite');
// 同じ絵を何枚も重ねて厚みを出す
function gun3d(g){const w=el('div','g3d'),b=el('div','g3b'),n=lite()?5:11;for(let k=0;k<n;k++){const c=gunImg(g);c.style.transform=`translateZ(${(k-(n-1)/2)*(lite()?3:1.5)}px)`;c.className=k===0||k===n-1?'face':'side';b.append(c)}w.append(b);return w}
// 指で回せるようにする
function spinGun(w){const b=w.firstChild;let x0=null,y0=0,ry=0,rx=0,moved=false;w.onpointerdown=e=>{x0=e.clientX-ry/.8;y0=e.clientY+rx/.5;moved=false;w.setPointerCapture?.(e.pointerId)};
 w.onpointermove=e=>{if(x0===null)return;const ny=(e.clientX-x0)*.8,nx=clamp((y0-e.clientY)*.5,-45,45);if(!moved&&Math.abs(ny-ry)+Math.abs(nx-rx)<6)return;moved=true;ry=ny;rx=nx;b.style.animation='none';b.style.transform=`rotateX(${rx}deg) rotateY(${ry}deg)`};
 w.onpointerup=w.onpointercancel=()=>x0=null;w.onclick=e=>{if(moved)e.stopPropagation()}}
const motes=n=>lite()?'':`<div class="gmotes">${Array.from({length:n},()=>`<i style="left:${rnd(100)}%;width:${3+rnd(6)}px;animation-duration:${(1.6+Math.random()*2).toFixed(2)}s;animation-delay:-${(Math.random()*3).toFixed(2)}s"></i>`).join('')}</div>`;
function gachaShow(guns,title){const many=guns.length>1,best=Math.max(...guns.map(g=>g.r));
 const o=el('div','gfx',`<div class="gbg"></div><div class="gtape top"><span>${'WEAPON SUPPLY // HOSHIKUZU ARMS // '.repeat(6)}</span></div><div class="gtape low"><span>${'STAR SHOOTER // SUPPLY DROP // '.repeat(6)}</span></div><div class="gstage"></div><button type="button" class="gskip">SKIP ▶▶</button><div class="gtap">タップで進む</div>`);
 const stage=o.querySelector('.gstage');let timers=[],step=0,born=0,gone=false;
 const later=(f,t)=>timers.push(setTimeout(()=>o.isConnected&&f(),t)),stop=()=>{timers.forEach(clearTimeout);timers=[]};
 const col=c=>o.style.setProperty('--c',c);
 const shake=()=>{o.classList.remove('shake');void o.offsetWidth;o.classList.add('shake')};
 const burst=c=>{const f=el('div','gflash');f.style.setProperty('--f',c);o.append(f);setTimeout(()=>f.remove(),700)};
 const finish=()=>{if(gone)return;gone=true;stop();o.remove();if(many)result(guns,title,true);else lobby()};
 function crate(){step=-1;col(GCOL[0]);stage.className='gstage';
  stage.innerHTML=`<div class="ghead"><small>SUPPLY DROP</small><b>補給ケース到着</b></div><div class="gcase"><div class="gbox"><div class="gtray"><i></i></div><div class="gfront"><span>HOSHIKUZU ARMS</span><u></u></div><div class="gside l"></div><div class="gside r"></div><div class="glid"><div class="gout"><em>✦</em><b>${many?'×10':'×1'}</b><span>WEAPON CASE</span><s></s></div><div class="gin"></div><div class="glip"><i></i><i></i></div></div></div></div><div class="gbeam"></div><div class="gmeter">${GR.map((r,k)=>`<i style="--m:${GCOL[k]}">${r}</i>`).join('')}</div>`;
  const meter=stage.querySelectorAll('.gmeter i');
  se('swish',1.2);later(()=>{se('guard',1.3);shake();stage.classList.add('landed');meter[0].classList.add('on')},480);
  for(let k=1;k<=best;k++)later(()=>{col(GCOL[k]);meter[k].classList.add('on');se(k>=3?'crit':'pa',1.1+k*.12);stage.classList.remove('up');void stage.offsetWidth;stage.classList.add('up');if(k>=3)shake()},600+k*470);
  later(openCase,1250+best*470)}
 function openCase(){if(step>=0)return;step=0;stop();born=realNow();col(GCOL[best]);stage.querySelectorAll('.gmeter i').forEach((m,k)=>m.classList.toggle('on',k<=best));stage.classList.add('landed','open');se('capopen',1.4);
  later(()=>{se(best>=3?'blast':'swish',1.2);burst(best>=3?GCOL[best]:'#fff');shake()},520);later(()=>show(0),900)}
 function show(k){stop();step=k+1;born=realNow();const g=guns[k],high=g.r>=3,t=TYPE[g.t],st=gunStat(g);col(GCOL[g.r]);
  stage.className=`gstage reveal r${g.r}${high?' high':''}`;
  stage.innerHTML=`${motes(8+g.r*5)}<div class="gbig">${GR[g.r]}</div><div class="gslash"><i></i><i></i></div>${high?`<div class="gcut"><small>${g.r===4?'ULTRA RARE WEAPON':'SUPER SPECIAL WEAPON'}</small><b>${GR[g.r]}</b></div>`:''}<div class="gcount">${many?`${k+1} / ${guns.length}`:title}</div><div class="ghold"></div><div class="ginfo"><em>${GR[g.r]}</em><b>${esc(g.n)}</b><small>${t.n}・威力${Math.round(st.dmg)}${st.pel>1?'×'+st.pel:''}・連射${st.rps.toFixed(1)}・装弾${st.mag}</small><div class="fab">${abHtml(g)}</div></div>`;
  const w=gun3d(g);spinGun(w);stage.querySelector('.ghold').append(w);
  const hit=()=>{se(high?'super':g.r===2?'lvup':'shot',high?1.3:1);if(g.r>=2)burst(GCOL[g.r]);if(high)shake()};
  if(high){se('vs',1.2);later(hit,1000)}else later(hit,120);
  if(!many){const b=el('button','fgo gok','OK');b.type='button';b.onclick=e=>{e.stopPropagation();se('bsel',1.4);finish()};later(()=>stage.append(b),high?1500:600);o.classList.add('last')}
  else if(g.r<2&&k<guns.length-1)later(()=>show(k+1),1200)}
 o.onclick=e=>{e.stopPropagation();if(e.target.closest('.gskip,.gok'))return;if(step<0)return openCase();if(step===0||!many)return;if(realNow()-born<(guns[step-1].r>=3?1300:300))return;if(step<guns.length)show(step);else finish()};
 o.querySelector('.gskip').onclick=e=>{e.stopPropagation();se('bsel',1.2);if(many)return finish();stop();show(0);o.querySelector('.gskip').remove()};
 root.append(o);crate()}
function result(guns,title,quiet){const o=el('div','fres',`<h3>${title}</h3><div></div><button type="button" class="fgo">OK</button>`),box=o.children[1];if(guns.length>1)box.className='many';
 guns.forEach((g,k)=>{const d=el('div','fgun',`<em>${GR[g.r]}</em>`);d.style.setProperty('--c',GCOL[g.r]);d.style.animationDelay=k*.09+'s';d.append(gunImg(g),el('b','',esc(g.n)),el('small','',TYPE[g.t].n),el('div','fab',abHtml(g)));box.append(d)});
 const best=Math.max(...guns.map(g=>g.r));if(quiet)se('pa',1.1);else{se(best>=3?'super':best>=2?'lvup':'capopen',1.2);if(best>=3)flash(GCOL[best],.6,600)}
 o.querySelector('.fgo').onclick=()=>{o.remove();lobby()};root.append(o)}
function pull(n){const g=G(),cost=n===10?PULL10:PULL;if(stats.pt<cost)return lobby('ポイントが足りません');if(g.list.length+n>INV)return lobby(`武器庫がいっぱいです（最大${INV}丁）。いらない銃を売ってね`);
 stats.pt-=cost;const out=[];for(let k=0;k<n;k++){const min=n===10&&k===9&&!out.some(x=>x.r>=2)?2:0;out.push(newGun(pickA(Object.keys(TYPE)),rollRar(min)))}
 g.list.push(...out);upDone();lobby();gachaShow(out,n===10?'10連の結果':'銃ガチャ')}
function pGacha(m){const a=el('div','fbanner','<b>銃ガチャ</b><small>5種類の銃に、ランダムで能力がつく</small>');
 const b1=el('button','fgo',`1回引く ${PULL}pt`),b10=el('button','fgo gold',`10連 ${PULL10}pt<small>SR以上が1丁確定</small>`);[b1,b10].forEach((b,k)=>{b.type='button';b.disabled=stats.pt<(k?PULL10:PULL);b.onclick=()=>twice(b,'もう一度タップ',()=>pull(k?10:1))});
 const demo=gun3d({id:'demo',t:'snipe',r:4,a:[],n:''});spinGun(demo);a.prepend(demo);
 m.append(a,b1,b10,el('div','ftable',`<h4>提供割合</h4>${GR.map((r,k)=>`<p><b style="color:${GCOL[k]}">${r}</b><span>能力${GAB[k]}個・威力×${GMUL[k]}</span><em>${GRATE[k]}%</em></p>`).reverse().join('')}<h4>能力（どれも同じ確率）</h4>${Object.values(AB).map(([n,lo,hi,f])=>`<p><b>${n}</b><span>${lo===hi?f(lo):f(lo+'〜'+hi)}</span></p>`).join('')}`))}
// ── お絵描き銃 ──
let draft=null;
function pDraw(m,g){const free=!g.free,cost=free?0:DRAWCOST,n=g.list.filter(x=>x.d).length;
 if(!draft){draft={c:document.createElement('canvas'),undo:[],col:'#2b2f45',w:9,t:'ar',name:'',er:false};draft.c.width=360;draft.c.height=220}
 const d=draft,cv=d.c,x=cv.getContext('2d'),wrap=el('div','fpad','<span>◀ 銃口</span>');wrap.append(cv);
 const snap=()=>{d.undo.push(x.getImageData(0,0,360,220));if(d.undo.length>20)d.undo.shift()};
 let last=null;const pos=e=>{const r=cv.getBoundingClientRect();return[(e.clientX-r.left)*360/r.width,(e.clientY-r.top)*220/r.height]};
 const line=(a,b)=>{x.globalCompositeOperation=d.er?'destination-out':'source-over';x.strokeStyle=d.col;x.lineWidth=d.er?d.w*2:d.w;x.lineCap=x.lineJoin='round';x.beginPath();x.moveTo(...a);x.lineTo(b[0]+.01,b[1]);x.stroke();x.globalCompositeOperation='source-over'};
 cv.onpointerdown=e=>{e.preventDefault();cv.setPointerCapture(e.pointerId);snap();last=pos(e);line(last,last)};
 cv.onpointermove=e=>{if(!last)return;const q=pos(e);line(last,q);last=q};cv.onpointerup=cv.onpointercancel=()=>last=null;
 const row=el('div','ftools');['#2b2f45','#8c93a8','#ffffff','#e8443c','#ff9a2e','#ffd93d','#46c46a','#35a7ff','#8b5cff','#ff6fb0','#8a5a34'].forEach(c=>{const b=el('button',!d.er&&d.col===c?'on':'');b.type='button';b.style.background=c;b.onclick=()=>{d.col=c;d.er=false;lobby()};row.append(b)});
 const row2=el('div','fseg');const tool=(t,fn,on)=>{const b=el('button',on?'on':'',t);b.type='button';b.onclick=fn;row2.append(b)};
 [['細',4],['中',9],['太',20]].forEach(([t,w])=>tool(t,()=>{d.w=w;lobby()},d.w===w));tool('消しゴム',()=>{d.er=!d.er;lobby()},d.er);tool('戻す',()=>{const u=d.undo.pop();if(u)x.putImageData(u,0,0)});
 tool('左右反転',()=>{snap();const t=document.createElement('canvas');t.width=360;t.height=220;t.getContext('2d').drawImage(cv,0,0);x.clearRect(0,0,360,220);x.save();x.translate(360,0);x.scale(-1,1);x.drawImage(t,0,0);x.restore()});
 tool('全部消す',()=>{snap();x.clearRect(0,0,360,220)});
 const file=el('label','ffile','📷 紙に描いた銃の写真を使う（白い紙は透明になる）<input type="file" accept="image/*">');
 file.querySelector('input').onchange=e=>{const f=e.target.files[0];if(!f)return;const im=new Image(),u=URL.createObjectURL(f);im.onload=()=>{snap();x.clearRect(0,0,360,220);const s=Math.min(360/im.width,220/im.height),w=im.width*s,h=im.height*s;x.drawImage(im,(360-w)/2,(220-h)/2,w,h);URL.revokeObjectURL(u);cutPaper(x)};im.src=u};
 const types=el('div','fseg','<small>銃のタイプ（性能の元になる）</small>');Object.entries(TYPE).forEach(([k,t])=>{const b=el('button',d.t===k?'on':'',t.n);b.type='button';b.onclick=()=>{d.t=k;lobby()};types.append(b)});
 const nm=el('input','fname');nm.maxLength=12;nm.placeholder='銃の名前（12文字まで）';nm.value=d.name;nm.oninput=()=>d.name=nm.value;
 const go=el('button','fgo gold',`完成！ 能力を抽選する<small>${free?'初回は無料':cost+'pt'}・レアリティと能力はランダム</small>`);go.type='button';go.disabled=stats.pt<cost;
 go.onclick=()=>{let dots=0;const px=x.getImageData(0,0,360,220).data;for(let i=3;i<px.length;i+=16)if(px[i]>40)dots++;if(dots<60)return lobby('先に銃を描いてね');
  if(n>=DRAWMAX)return lobby(`お絵描き銃は${DRAWMAX}丁まで。武器庫で整理してね`);if(g.list.length>=INV)return lobby('武器庫がいっぱいです');
  twice(go,'もう一度タップ',()=>{if(stats.pt<cost)return;const gun=newGun(d.t,rollRar(),d.name.trim()||'手描きの'+TYPE[d.t].n,true);arts()[gun.id]=crop(cv);if(!saveArt()){delete arts()[gun.id];return lobby('端末の保存容量が足りず、絵を保存できませんでした')}
   stats.pt-=cost;g.free=1;g.list.push(gun);if(g.eq[0]==='base')g.eq[0]=gun.id;draft=null;upDone();lobby();setTimeout(()=>result([gun],'あなたの銃が完成！'),60)})};
 m.append(el('p','fnote','指で銃を描くと、そのまま武器になる。<b>銃口は左向き</b>で描いてね。'),wrap,row,row2,file,types,nm,go,el('p','fnote',`お絵描き銃 ${n}/${DRAWMAX}丁・描いた絵はこの端末だけに保存されます`))}
function cutPaper(x){const im=x.getImageData(0,0,360,220),p=im.data;let s=[],k=0;for(let i=0;i<p.length;i+=40)if(p[i+3]>200)s.push(p[i]+p[i+1]+p[i+2]);s.sort((a,b)=>a-b);const paper=s[s.length*.75|0]||700,th=paper-90;
 for(let i=0;i<p.length;i+=4){const v=p[i]+p[i+1]+p[i+2],sat=Math.max(p[i],p[i+1],p[i+2])-Math.min(p[i],p[i+1],p[i+2]);if(v>th&&sat<45)p[i+3]=Math.max(0,Math.min(p[i+3],(th+30-v)*8))}x.putImageData(im,0,0)}
function crop(cv){const p=cv.getContext('2d').getImageData(0,0,360,220).data;let a=360,b=220,c=0,d=0;for(let y=0;y<220;y++)for(let x=0;x<360;x++)if(p[(y*360+x)*4+3]>30){a=Math.min(a,x);c=Math.max(c,x);b=Math.min(b,y);d=Math.max(d,y)}
 const o=document.createElement('canvas');o.width=360;o.height=220;const w=c-a+1,h=d-b+1,s=Math.min(344/w,204/h);o.getContext('2d').drawImage(cv,a,b,w,h,(360-w*s)/2,(220-h*s)/2,w*s,h*s);const u=o.toDataURL('image/webp',.85);return u.startsWith('data:image/webp')?u:o.toDataURL('image/png')}
// ════ 武器庫: 銃が飾られた立体の壁。左右になぞると部屋が回る ════
const APER=6,ADEG=54;let aWall=0,aSel='';
function mounted(g){const w=el('div','amgun');w.append(Object.assign(gunImg(g),{className:'shadow'}));const n=lite()?2:5;for(let k=0;k<n;k++){const c=gunImg(g);c.className=k===n-1?'face':'side';c.style.transform=`translateZ(${10+k*2}px)`;w.append(c)}return w}
function pArm(m,g){const list=[BASE,...[...g.list].sort((a,b)=>b.r-a.r)],walls=Math.max(3,Math.ceil(list.length/APER));
 if(!list.some(x=>x.id===aSel)){aSel=list.some(x=>x.id===g.eq[0])?g.eq[0]:BASE.id;aWall=Math.floor(list.findIndex(x=>x.id===aSel)/APER)}aWall=clamp(aWall,0,walls-1);
 const view=el('div','aview','<div class="aceil"></div><div class="afloor"></div><div class="aroom"></div>'),room=view.querySelector('.aroom'),bar=el('div','abar','<button type="button" aria-label="左の壁">◀</button><span></span><button type="button" aria-label="右の壁">▶</button>'),det=el('div','adet');
 const PW=Math.min(330,Math.max(270,innerWidth-54)),R_=PW/2/Math.tan(ADEG*Math.PI/360),panels=new Map();
 const panel=k=>{const p=el('div','awall',`<i class="alamp"></i><u class="asign">HOSHIKUZU ARMS ／ ${String(k+1).padStart(2,'0')}</u><div class="agrid"></div>`),gr=p.querySelector('.agrid');p.style.width=PW+'px';p.style.marginLeft=-PW/2+'px';
  for(let i=0;i<APER;i++){const gun=list[k*APER+i];if(!gun){gr.append(el('div','ahook empty','<i></i><i></i><small>空きフック</small>'));continue}
   const b=el('button','ahook'+(gun.id===aSel?' on':''),'<i></i><i></i>');b.type='button';b.dataset.id=gun.id;b.style.setProperty('--c',GCOL[gun.r]);
   b.append(mounted(gun),el('span','aplate',`<em>${GR[gun.r]}</em>${esc(gun.n)}${gun.d?' ✎':''}`));const eq=g.eq.indexOf(gun.id);if(eq>=0)b.append(el('b','atag',eq?'サブ':'メイン'));gr.append(b)}
  return p};
 const place=pos=>{for(let k=0;k<walls;k++){const d=k-pos;let p=panels.get(k);if(Math.abs(d)>1.6){if(p){p.remove();panels.delete(k)}continue}if(!p){p=panel(k);panels.set(k,p);room.append(p)}
   p.style.transform=`translateZ(${R_}px) rotateY(${-d*ADEG}deg) translateZ(${-R_}px)`;p.style.filter=`brightness(${(1-Math.min(1,Math.abs(d))*.45).toFixed(2)})`}};
 const turn=k=>{aWall=clamp(k,0,walls-1);view.classList.remove('drag');place(aWall);bar.children[1].textContent=`壁 ${aWall+1} / ${walls}　（左右になぞって回る）`;bar.children[0].disabled=!aWall;bar.children[2].disabled=aWall===walls-1};
 const detail=()=>{const gun=list.find(x=>x.id===aSel)||BASE,s=gunStat(gun);det.innerHTML='';det.style.setProperty('--c',GCOL[gun.r]);const w=gun3d(gun);spinGun(w);
  det.append(w,el('b','aname',`<em>${GR[gun.r]}</em>${esc(gun.n)}${gun.d?' ✎':''}`),el('small','',`${TYPE[gun.t].n}・威力${Math.round(s.dmg)}${s.pel>1?'×'+s.pel:''}・連射${s.rps.toFixed(1)}・装弾${s.mag}`),el('div','fab',abHtml(gun)));
  const a=el('div','fact');const btn=(t,fn,on,dis)=>{const b=el('button',on?'on':'',t);b.type='button';b.disabled=!!dis;b.onclick=()=>fn(b);a.append(b)};
  [0,1].forEach(k=>btn(g.eq[k]===gun.id?(k?'サブ中':'メイン中'):(k?'サブに':'メインに'),()=>{se('pa',1.1);const o=1-k;if(g.eq[o]===gun.id)g.eq[o]=g.eq[k];g.eq[k]=g.eq[k]===gun.id&&k?'':gun.id;if(!g.eq[0])g.eq[0]='base';saveStats();lobby()},g.eq[k]===gun.id));
  if(gun!==BASE){btn('引き直し',b=>twice(b,`${REROLL}pt?`,()=>{if(stats.pt<REROLL)return;stats.pt-=REROLL;gun.a=rollAb(gun.r);upDone();se('lvup',1.2);lobby()}),false,stats.pt<REROLL);
   btn('売る',b=>twice(b,`+${GSELL[gun.r]}pt?`,()=>{g.list=g.list.filter(x=>x!==gun);g.eq=g.eq.map((e,k)=>e===gun.id?(k?'':'base'):e);if(gun.d){delete arts()[gun.id];saveArt()}stats.pt+=GSELL[gun.r];aSel='';ding();upDone();lobby()}))}
  det.append(a)};
 bar.children[0].onclick=()=>{se('swish',1);turn(aWall-1)};bar.children[2].onclick=()=>{se('swish',1);turn(aWall+1)};
 let x0=null,pos=0,moved=false;
 view.onpointerdown=e=>{x0=e.clientX;moved=false};
 view.onpointermove=e=>{if(x0===null)return;const dx=e.clientX-x0;if(!moved&&Math.abs(dx)<10)return;if(!moved){moved=true;view.setPointerCapture?.(e.pointerId);view.classList.add('drag')}pos=clamp(aWall-dx/(PW*.8),-.3,walls-.7);place(pos)};
 view.onpointerup=view.onpointercancel=()=>{if(x0===null)return;x0=null;if(!moved)return;const to=Math.abs(pos-aWall)>.18?(pos>aWall?Math.ceil(pos):Math.floor(pos)):aWall;if(clamp(to,0,walls-1)!==aWall)se('swish',1);turn(to)};
 view.onclick=e=>{if(moved){moved=false;return}const b=e.target.closest('.ahook[data-id]');if(!b)return;se('pa',1.1);aSel=b.dataset.id;view.querySelectorAll('.ahook').forEach(h=>h.classList.toggle('on',h.dataset.id===aSel));detail()};
 m.append(el('p','fnote',`${g.list.length}/${INV}丁・能力の引き直し ${REROLL}pt・銃をタップで手に取る`),view,bar,det);turn(aWall);detail()}
// ════ 試合 ════
let S=null;
function stopGame(){if(!S)return;const s=S;S=null;s.dead=true;s.netOff?.();s.abort.abort();const x=s.gl?.getExtension('WEBGL_lose_context');x?.loseContext();s.ui?.remove()}
const VS=`attribute vec3 p;attribute vec2 t;attribute float l;uniform mat4 M;uniform vec3 cam;varying vec2 uv;varying float li,fd;void main(){gl_Position=M*vec4(p,1.);uv=t;li=l;fd=length(p-cam);}`;
const FS=`precision mediump float;uniform sampler2D s;uniform vec4 tint;uniform vec3 fog;uniform float fk,flashy;varying vec2 uv;varying float li,fd;void main(){vec4 c=texture2D(s,uv)*tint;if(c.a<.02)discard;vec3 col=c.rgb*li;col=mix(col,vec3(1.),flashy);col=mix(col,fog,clamp((fd-10.)/46.,0.,.85)*fk);gl_FragColor=vec4(col,c.a);}`;
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
function canv(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);return c}
function wallTex(m){return canv(256,256,(x,w,h)=>{const q=x.createLinearGradient(0,0,0,h);q.addColorStop(0,m.wall);q.addColorStop(1,'#1c2036');x.fillStyle=q;x.fillRect(0,0,w,h);
 for(let i=0;i<900;i++){x.fillStyle=Math.random()<.5?'#ffffff0c':'#0000001a';x.beginPath();x.arc(rand(0,w),rand(0,h),rand(.5,2.5),0,7);x.fill()}
 x.strokeStyle='#0007';x.lineWidth=5;x.strokeRect(2,2,252,252);x.beginPath();x.moveTo(128,0);x.lineTo(128,150);x.moveTo(0,150);x.lineTo(256,150);x.stroke();x.strokeStyle='#fff2';x.lineWidth=2;x.beginPath();x.moveTo(132,4);x.lineTo(132,146);x.moveTo(4,154);x.lineTo(252,154);x.stroke();
 x.shadowColor=m.glow;x.shadowBlur=16;x.fillStyle=m.glow;x.fillRect(0,186,256,6);x.fillRect(22,34,40,5);x.fillRect(22,48,24,5);x.shadowBlur=0;x.fillStyle='#0006';for(let i=0;i<7;i++)x.fillRect(168,40+i*12,64,5);x.fillStyle='#cfd6ee';for(const [a,b] of [[14,14],[114,14],[142,14],[242,14],[14,138],[242,138],[14,240],[242,240]]){x.beginPath();x.arc(a,b,4,0,7);x.fill()}})}
function crateTex(m){return canv(128,128,(x)=>{const q=x.createLinearGradient(0,0,128,128);q.addColorStop(0,'#d7a45c');q.addColorStop(1,'#7a5126');x.fillStyle=q;x.fillRect(0,0,128,128);x.strokeStyle='#4a2d12';x.lineWidth=9;x.strokeRect(5,5,118,118);x.beginPath();x.moveTo(12,12);x.lineTo(116,116);x.moveTo(116,12);x.lineTo(12,116);x.stroke();x.fillStyle=m.glow;x.shadowColor=m.glow;x.shadowBlur=12;star(x,64,64,22)})}
function star(x,cx,cy,r){x.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,q=k%2?r*.45:r;x.lineTo(cx+Math.cos(a)*q,cy+Math.sin(a)*q)}x.closePath();x.fill()}
function floorTex(m){return canv(256,256,(x)=>{x.fillStyle=m.floor;x.fillRect(0,0,256,256);for(let i=0;i<1600;i++){x.fillStyle=Math.random()<.5?'#ffffff0b':'#00000018';x.beginPath();x.arc(rand(0,256),rand(0,256),rand(.5,3),0,7);x.fill()}x.strokeStyle='#0008';x.lineWidth=3;for(const v of [0,128,256]){x.beginPath();x.moveTo(v,0);x.lineTo(v,256);x.moveTo(0,v);x.lineTo(256,v);x.stroke()}x.fillStyle=m.glow+'55';for(const a of [14,142])for(const b of [14,142])x.fillRect(a,b,18,3)})}
function skyTex(m){return canv(1024,512,(x,w,h)=>{const q=x.createLinearGradient(0,0,0,h);q.addColorStop(0,m.sky[0]);q.addColorStop(.55,m.sky[1]);q.addColorStop(.72,m.sky[2]);q.addColorStop(1,'#151326');x.fillStyle=q;x.fillRect(0,0,w,h);
 for(let i=0;i<420;i++){x.fillStyle=`rgba(255,255,255,${rand(.2,1)})`;x.beginPath();x.arc(rand(0,w),rand(0,330),Math.random()<.04?2.200:rand(.4,1.2),0,7);x.fill()}
 const p=x.createRadialGradient(700,120,10,730,150,95);p.addColorStop(0,'#fff3d6');p.addColorStop(.5,'#e7a86a');p.addColorStop(1,'#5a2f58');x.fillStyle=p;x.beginPath();x.arc(730,150,76,0,7);x.fill();x.strokeStyle='#ffd9a066';x.lineWidth=7;x.beginPath();x.ellipse(730,154,132,22,-.25,0,7);x.stroke();
 for(let i=0;i<46;i++){const bw=rand(18,54),bh=rand(24,104),bx=i*23;x.fillStyle='#0e1028';x.fillRect(bx,372-bh,bw,bh+40);x.fillStyle=m.glow+'99';for(let k=0;k<7;k++)if(Math.random()<.6)x.fillRect(bx+rand(3,bw-6),372-bh+rand(6,bh),3,4)}})}
function charTex(i,team,cb){const col=team?'#ff5468':'#3fb4ff';const c=canv(256,384,x=>{const draw=im=>{x.clearRect(0,0,256,384);x.shadowColor=col;x.shadowBlur=18;x.fillStyle=col;x.beginPath();x.roundRect(28,24,200,300,20);x.fill();x.shadowBlur=0;x.save();x.beginPath();x.roundRect(38,34,180,280,12);x.clip();x.fillStyle=faceSrc(i)?'#1a1838':R[C[i][2]][0];x.fillRect(38,34,180,280);
   if(im){const s=Math.max(180/im.width,280/im.height),w=im.width*s,h=im.height*s,fy=FOCUS[C[i][1]];x.drawImage(im,128-w/2,fy!=null?34-(h-280)*fy/100:174-h/2,w,h)}else{x.fillStyle=R[C[i][2]][0];star(x,128,160,70)}
   const q=x.createLinearGradient(0,230,0,314);q.addColorStop(0,'#0000');q.addColorStop(1,'#000d');x.fillStyle=q;x.fillRect(38,230,180,84);x.restore();x.fillStyle='#fff';x.font='900 24px sans-serif';x.textAlign='center';x.fillText(C[i][0].slice(0,8),128,300,168);x.strokeStyle='#ffffffcc';x.lineWidth=3;x.beginPath();x.roundRect(38,34,180,280,12);x.stroke()};
  draw();const src=faceSrc(i)||mobSrc();if(src){const im=new Image();im.onload=()=>{draw(im);cb()};im.src=src}});return c}
function startGame(on){const g=G(),map=MAPS[on?on.map:g.map],diff=on?{n:'',react:1,acc:0,dmg:1,mul:1}:DIFF[g.diff],me=myCard(),side=on&&on.role==='g'?1:0;if(me===undefined)return;
 const ui=el('div','fgame');ui.innerHTML=`<canvas class="gl"></canvas><div class="vig"></div><div class="vm"></div><div class="muz"></div><div class="xh"><i></i><i></i><i></i><i></i><b></b></div><div class="scope"></div>
 <div class="top"><span class="sa">0</span><span class="tm">3:00</span><span class="sb">0</span></div><canvas class="mini" width="168" height="168"></canvas><button type="button" class="pz">Ⅱ</button><div class="feed"></div><div class="ctr"></div>
 <div class="stick hide"><i></i></div><button type="button" class="fire">撃つ</button><button type="button" class="rl">リロード</button><button type="button" class="sw">持ち替え</button><button type="button" class="zm">スコープ</button><button type="button" class="au"></button>
 <div class="bot"><div class="hp"><i></i><span></span></div><div class="ammo"><b></b><small></small></div></div><div class="menu hide"></div>`;
 root.className='playing';root.innerHTML='';root.append(ui);
 const q=s=>ui.querySelector(s),cv=q('.gl'),gl=cv.getContext('webgl',{antialias:!isLite(),alpha:false});
 if(!gl){lobby('この端末ではFPSを表示できませんでした（WebGLが使えません）');return}
 const abort=new AbortController(),sig={signal:abort.signal},s=S={ui,gl,abort,map,diff,t:180,score:[0,0],ents:[],fx:[],keys:{},paused:false,over:false,zoom:false,shake:0,last:realNow(),mini:0,on,count:on?3.5:0,goal:on?WINK:12};
 const sh=(type,src)=>{const o=gl.createShader(type);gl.shaderSource(o,src);gl.compileShader(o);return o},pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
 const A={p:gl.getAttribLocation(pr,'p'),t:gl.getAttribLocation(pr,'t'),l:gl.getAttribLocation(pr,'l')},U=Object.fromEntries(['M','cam','tint','fog','fk','flashy'].map(n=>[n,gl.getUniformLocation(pr,n)]));
 Object.values(A).forEach(a=>gl.enableVertexAttribArray(a));
 const tex=(img,rep)=>{const t=gl.createTexture(),up=()=>{if(s.dead)return;gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);if(rep)gl.generateMipmap(gl.TEXTURE_2D)};
  gl.bindTexture(gl.TEXTURE_2D,t);const w=rep?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE===w?w:gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,rep?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);up();return{t,up}};
 const mesh=(data)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);return{b,n:data.length/6}};
 const dyn=gl.createBuffer();
 // 地形
 const grid=map.g,W=grid[0].length,H=grid.length,cell=(x,z)=>{const r=grid[Math.floor(z/CS)];return r?r[Math.floor(x/CS)]||'#':'#'},hAt=(x,z)=>HGT[cell(x,z)]||0;
 const quad=(o,a,b,c,d,u,v,l)=>{const P=[[a,0,v],[b,u,v],[c,u,0],[a,0,v],[c,u,0],[d,0,0]];for(const [p,tu,tv] of P)o.push(p[0],p[1],p[2],tu,tv,l)};
 const geo={'#':[],P:[],B:[],f:[],sh:[]},spawns=[[],[]];
 for(let r=0;r<H;r++)for(let c=0;c<W;c++){const k=grid[r][c],x0=c*CS,x1=x0+CS,z0=r*CS,z1=z0+CS;if(k==='a')spawns[0].push([x0+1,z0+1]);if(k==='b')spawns[1].push([x0+1,z0+1]);const h=HGT[k];if(!h)continue;const o=geo[k],vr=k==='B'?1:h/3.2,u=1,n=(dc,dr)=>HGT[(grid[r+dr]||[])[c+dc]]>=h;
  if(!n(0,1))quad(o,[x0,0,z1],[x1,0,z1],[x1,h,z1],[x0,h,z1],u,vr,.9);if(!n(0,-1))quad(o,[x1,0,z0],[x0,0,z0],[x0,h,z0],[x1,h,z0],u,vr,.62);if(!n(1,0))quad(o,[x1,0,z1],[x1,0,z0],[x1,h,z0],[x1,h,z1],u,vr,.76);if(!n(-1,0))quad(o,[x0,0,z0],[x0,0,z1],[x0,h,z1],[x0,h,z0],u,vr,.7);
  quad(o,[x0,h,z1],[x1,h,z1],[x1,h,z0],[x0,h,z0],1,1,1.05);
  // 足元の影
  const e=.55,sq=(a,b,cc,d)=>{for(const [p,l] of [[a,1],[b,1],[cc,0],[a,1],[cc,0],[d,0]])geo.sh.push(p[0],.012,p[1],.5,l?.02:.98,1)};
  if(!HGT[(grid[r+1]||[])[c]])sq([x0,z1],[x1,z1],[x1,z1+e],[x0,z1+e]);if(!HGT[(grid[r-1]||[])[c]])sq([x1,z0],[x0,z0],[x0,z0-e],[x1,z0-e]);if(!HGT[grid[r][c+1]])sq([x1,z1],[x1,z0],[x1+e,z0],[x1+e,z1]);if(!HGT[grid[r][c-1]])sq([x0,z0],[x0,z1],[x0-e,z1],[x0-e,z0])}
 const WX=W*CS,WZ=H*CS;quad(geo.f,[0,0,WZ],[WX,0,WZ],[WX,0,0],[0,0,0],W/2,H/2,1);
 const sky=[];for(let k=0;k<32;k++){const a=k/32*Math.PI*2,b=(k+1)/32*Math.PI*2,rr=90;const p=(an,y)=>[Math.cos(an)*rr,y,Math.sin(an)*rr],P=[[p(a,-30),k/32*2,1],[p(b,-30),(k+1)/32*2,1],[p(b,62),(k+1)/32*2,0],[p(a,-30),k/32*2,1],[p(b,62),(k+1)/32*2,0],[p(a,62),k/32*2,0]];for(const [v,u,t] of P)sky.push(...v,u,t,1)}
 const T={wall:tex(wallTex(map),true),P:tex(wallTex({...map,wall:'#6b5ca8'}),true),B:tex(crateTex(map),true),f:tex(floorTex(map),true),
  sky:tex(skyTex(map),false),white:tex(canv(4,4,x=>{x.fillStyle='#fff';x.fillRect(0,0,4,4)})),dot:tex(canv(64,64,x=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'#fff');g.addColorStop(.35,'#ffffffcc');g.addColorStop(1,'#fff0');x.fillStyle=g;x.fillRect(0,0,64,64)})),
  shade:tex(canv(4,64,x=>{const g=x.createLinearGradient(0,0,0,64);g.addColorStop(0,'#000b');g.addColorStop(1,'#0000');x.fillStyle=g;x.fillRect(0,0,4,64)})),
  leg:tex(canv(64,128,x=>{x.fillStyle='#262a44';x.beginPath();x.roundRect(18,0,28,96,13);x.fill();x.fillStyle='#e8ecff';x.beginPath();x.roundRect(8,90,48,34,15);x.fill();x.fillStyle='#5b628c';x.fillRect(22,6,7,78)}))};
 gl.bindTexture(gl.TEXTURE_2D,T.sky.t);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
 const M3={'#':mesh(geo['#']),P:mesh(geo.P),B:mesh(geo.B),f:mesh(geo.f),sh:mesh(geo.sh),sky:null};
 // 空は2回繰り返すので、半分ずつ貼る
 for(let i=0;i<sky.length;i+=6){const k=Math.floor(i/36);sky[i+3]=sky[i+3]-(k>=16?1:0)}M3.sky=mesh(sky);
 // 出場者
 const pool=C.map((c,i)=>i).filter(i=>C[i][2]!=='SECRET'&&inPool(i)&&faceSrc(i)),mates=owned().filter(i=>i!==me);
 const used_=new Set([me]),take=src=>{let a=src.filter(i=>!used_.has(i));if(!a.length)a=pool.filter(i=>!used_.has(i));const i=pickA(a);used_.add(i);return i};
 const botGun=()=>{const r=clamp(rnd(2)+g.diff,0,3);const t=pickA(['ar','ar','smg','pistol','shot','snipe']);return{id:'bot'+t+r,t,r,a:[],n:'支給品'}};
 const mk=(card,team,gun,isMe)=>{const e={card,team,me:!!isMe,name:C[card][0],max:isMe?hpOf(card):team?Math.round(100+g.diff*25+rnd(30)):140,x:0,z:0,yaw:0,hp:1,alive:true,resp:0,k:0,d:0,walk:0,flash:0,slow:0,cd:0,reload:0,react:0,path:[],pt:0,strafe:1,st:0,hurt:99,inv:0,fall:0};
  e.guns=gun.map(x=>({gun:x,s:gunStat(x),ammo:gunStat(x).mag}));e.cur=0;if(!isMe){const c=charTex(card,team,()=>e.tx.up());e.tx=tex(c);const gc=gunCanvas(gun[0]),gt=tex(gc);e.gtx=gt;gc.addEventListener('art',()=>gt.up())}s.ents.push(e);return e};
 const P=mk(me,0,g.eq.map(gunById).filter(Boolean),true);let F=null;if(!P.guns.length)P.guns=[{gun:BASE,s:gunStat(BASE),ammo:12}];
 const m2=mates.slice(0,12);if(!on)for(let k=0;k<2;k++)mk(take(m2.length?m2:pool),0,[botGun()]);
 const strong=pool.filter(i=>g.diff===0?['N','R','SR'].includes(C[i][2]):g.diff===2?['SSR','UR','XR','LR'].includes(C[i][2]):true);if(!on)for(let k=0;k<3;k++)mk(take(strong),1,[botGun()]);
 else{F=mk(on.foe.card,1,on.foe.guns);F.remote=true;F.name=on.foe.name;F.max=on.foe.hp}
 s.me=P;P.pitch=0;
 // ── 当たり判定 ──
 const solid=(x,z,r=.42)=>hAt(x-r,z-r)||hAt(x+r,z-r)||hAt(x-r,z+r)||hAt(x+r,z+r);
 function cast(ox,oy,oz,dx,dy,dz,range){for(let d=0;d<range;d+=.16){const x=ox+dx*d,y=oy+dy*d,z=oz+dz*d;if(y<0||y<hAt(x,z))return Math.max(0,d-.1)}return range}
 function openYaw(x,z){const mid=Math.atan2(WX/2-x,-(WZ/2-z));let best=mid,bv=-1;for(let k=0;k<16;k++){const a=k/16*Math.PI*2,v=cast(x,1.5,z,Math.sin(a),0,-Math.cos(a),18)+Math.cos(a-mid)*5;if(v>bv){bv=v;best=a}}return best}
 function spawn(e){const sp=spawns[e.team^side],foes=s.ents.filter(o=>o.team!==e.team&&o.alive);let best=sp[0],bd=-1;for(const p of sp){const d=Math.min(99,...foes.map(o=>Math.hypot(o.x-p[0],o.z-p[1])),99)+rand(0,6)+Math.min(3,...s.ents.filter(o=>o!==e&&o.alive).map(o=>Math.hypot(o.x-p[0],o.z-p[1])),3)*5;if(d>bd){bd=d;best=p}}
  Object.assign(e,{x:best[0],z:best[1],hp:e.max,alive:true,inv:1.6,fall:0,path:[],reload:0,slow:0,yaw:openYaw(best[0],best[1])});e.guns.forEach(w=>w.ammo=w.s.mag);if(e.me){e.pitch=0;s.zoom=false}}
  s.ents.forEach(spawn);
 function move(e,dx,dz){if(!solid(e.x+dx,e.z))e.x+=dx;if(!solid(e.x,e.z+dz))e.z+=dz}
 const sees=(a,b)=>{const dx=b.x-a.x,dz=b.z-a.z,d=Math.hypot(dx,dz);return d<46&&cast(a.x,1.5,a.z,dx/d,-.1/d,dz/d,d)>=d-.5};
 function rayEnt(e,ox,oy,oz,dx,dy,dz,max,pad){const a=dx*dx+dz*dz;if(a<1e-6)return null;const t=((e.x-ox)*dx+(e.z-oz)*dz)/a;if(t<0||t>max)return null;const px=ox+dx*t-e.x,pz=oz+dz*t-e.z,y=oy+dy*t;if(px*px+pz*pz>(.58+pad*t)**2||y<-pad*t||y>2.15+pad*t)return null;return{t,head:y>1.5}}
 const snd={};const sfx=(k,v,gap)=>{const t=realNow();if(t-(snd[k]||0)<gap)return;snd[k]=t;se(k,v)};
 const part=(x,y,z,col,n,sp,size,life)=>{for(let i=0;i<n;i++)s.fx.push({k:'dot',x,y,z,vx:rand(-sp,sp),vy:rand(-sp*.4,sp),vz:rand(-sp,sp),size:size*rand(.6,1.4),col,life:life*rand(.6,1.2),max:life,grav:7})};
 function feed(html){const d=el('p','',html);q('.feed').prepend(d);while(q('.feed').children.length>4)q('.feed').lastChild.remove();setTimeout(()=>d.remove(),4500)}
 function center(html,t=1100){const c=q('.ctr');c.innerHTML=html;c.getAnimations().forEach(a=>a.cancel());c.animate([{opacity:0,scale:1.3},{opacity:1,scale:1,offset:.12},{opacity:1,offset:.8},{opacity:0}],{duration:t,fill:'forwards'})}
 function hurt(v,from,dmg,head,crit,gs){if(!v.alive||v.inv>0||s.over||s.count>0)return false;dmg=Math.round(dmg);if(!v.remote)v.hp-=dmg;else netHit(v,dmg,gs);v.flash=.12;v.hurt=0;
  if(from.me){const h=q('.xh');h.classList.remove('hit','head');void h.offsetWidth;h.classList.add(head||crit?'head':'hit');sfx(head||crit?'crit':'guard',head||crit?.5:.25,110);num(v,dmg,head||crit)}
  if(gs?.a.vamp&&from.alive)from.hp=Math.min(from.max,from.hp+dmg*gs.a.vamp/100);
  if(gs?.a.freeze&&Math.random()*100<gs.a.freeze){v.slow=1.4;part(v.x,1,v.z,[.6,.9,1],8,2,.16,.6)}
  if(v.me){s.shake=.25;const vg=q('.vig'),ang=Math.atan2(from.x-v.x,-(from.z-v.z))-v.yaw;vg.style.setProperty('--a',ang+'rad');vg.classList.remove('on');void vg.offsetWidth;vg.classList.add('on')}
  else if(!v.target||Math.random()<.5)v.target=from;
  if(v.hp<=0&&!v.remote)die(v,from,head);
  return true}
 function die(v,from,head){{v.hp=0;v.alive=false;v.resp=3.2;v.d++;from.k++;s.score[from.team]++;v.fall=.001;part(v.x,1.2,v.z,v.team?[1,.45,.55]:[.45,.75,1],26,4.5,.24,1);part(v.x,1.4,v.z,[1,.92,.5],14,3,.18,1.1);
   feed(`<b class="t${from.team}">${esc(from.name)}</b> ▶ <b class="t${v.team}">${esc(v.name)}</b>`);
   if(from.me){sfx('ko',.8,200);center(head?'<b>HEADSHOT</b>':'<b>撃破！</b>',900)}if(v.me){se('down',1);center(`<b>やられた</b><small>3秒で復帰</small>`,2800);s.zoom=false}
   if(s.score[from.team]>=s.goal)end()}}
 const nums=[];function num(v,d,big){const n=el('span','dn'+(big?' big':''),d);ui.append(n);nums.push({n,x:v.x+rand(-.3,.3),y:2.2,z:v.z+rand(-.3,.3),t:.75})}
 function shoot(e,dir,w){if(e.me)s.shots=(s.shots||0)+1;const st=w.s,ox=e.x,oy=1.55,oz=e.z;
  for(let p=0;p<st.pel;p++){const sp=st.spr*(e.me?(s.zoom?.25:1):1),dx0=dir[0]+rand(-sp,sp),dy0=dir[1]+rand(-sp,sp),dz0=dir[2]+rand(-sp,sp),l=Math.hypot(dx0,dy0,dz0),dx=dx0/l,dy=dy0/l,dz=dz0/l;
   const wd=cast(ox,oy,oz,dx,dy,dz,st.range),pad=e.me?.006*(1+(st.a.aim||0)/18):0,hits=[];for(const o of s.ents)if(o.team!==e.team&&o.alive){const h=rayEnt(o,ox,oy,oz,dx,dy,dz,wd,pad);if(h)hits.push([h.t,o,h.head])}
   hits.sort((a,b)=>a[0]-b[0]);const list=st.a.pierce?hits:hits.slice(0,1);let end_=list.length&&!st.a.pierce?list[0][0]:wd;
   for(const [t,o,head] of list){const fall=st.pel>1?clamp(1.25-t/st.range,.25,1):1,crit=Math.random()*100<(st.a.crit||0);hurt(o,e,st.dmg*fall*(head?1.5:1)*(crit?2:1)*(e.me?1:e.team?s.diff.dmg:.6),head,crit,st);part(ox+dx*t,oy+dy*t,oz+dz*t,[1,.95,.7],5,2.5,.14,.35)}
   const ex=ox+dx*end_,ey=oy+dy*end_,ez=oz+dz*end_;
   if(st.a.boom&&Math.random()*100<st.a.boom&&(list.length||wd<st.range)){part(ex,ey,ez,[1,.6,.2],26,6,.45,.55);sfx('blast',.35,160);for(const o of s.ents)if(o.team!==e.team&&o.alive&&Math.hypot(o.x-ex,o.z-ez)<3)hurt(o,e,st.dmg*.9,false,false,null)}
   if(!list.length&&wd<st.range)part(ex,ey,ez,[.8,.85,1],3,1.6,.1,.3);
   const rx=Math.cos(e.yaw),rz=Math.sin(e.yaw),side=e.me?(s.zoom?0:.28):.45,my=e.me?1.32:1.15;
   s.fx.push({k:'line',a:[ox+dx*.9+rx*side,my+dy*.9,oz+dz*.9+rz*side],b:[ex,ey,ez],col:e.team?[1,.4,.5]:[1,.9,.55],life:.07,max:.07,w:st.pel>1?.018:.03})}
  if(e.me){const v=q('.vm');v.getAnimations().forEach(a=>a.cancel());v.animate([{translate:'14px 18px',rotate:'9deg'},{translate:'0 0',rotate:'0deg'}],{duration:Math.min(230,900/st.rps),easing:'ease-out'});q('.muz').animate([{opacity:1,scale:1.2},{opacity:0,scale:.4}],{duration:80});e.pitch=Math.min(1.1,e.pitch+(st.pel>1?.014:w.gun.t==='snipe'?.022:.0025));sfx('shot',.42,95)}
  else{const d=Math.hypot(e.x-P.x,e.z-P.z);s.fx.push({k:'dot',x:e.x+Math.sin(e.yaw)*.6,y:1.15,z:e.z-Math.cos(e.yaw)*.6,vx:0,vy:0,vz:0,size:.7,col:[1,.85,.45],life:.06,max:.06,grav:0});if(d<26)sfx('shot',.16*(1-d/30),170)}}
 function trigger(e,dir){const w=e.guns[e.cur];if(e.cd>0||e.reload>0||s.count>0)return;if(w.ammo<=0){reload(e);return}w.ammo--;e.cd=1/w.s.rps;shoot(e,dir,w);if(w.s.a.twin&&Math.random()*100<w.s.a.twin)setTimeout(()=>{if(!s.dead&&e.alive&&!s.paused)shoot(e,dir,w)},90);if(w.ammo<=0)reload(e)}
 function reload(e){const w=e.guns[e.cur];if(e.reload>0||w.ammo>=w.s.mag)return;e.reload=w.s.rl;if(e.me){se('swish',.6);q('.vm').animate([{translate:'0 0',rotate:'0deg'},{translate:'10px 90px',rotate:'38deg',offset:.25},{translate:'10px 90px',rotate:'38deg',offset:.75},{translate:'0 0',rotate:'0deg'}],{duration:w.s.rl*1000,easing:'ease-in-out'})}}
 function showGun(){const w=P.guns[P.cur],v=q('.vm');v.replaceChildren(gunImg(w.gun));q('.zm').classList.toggle('hide',w.gun.t!=='snipe');s.zoom=false}
 function swap(){if(P.guns.length<2||!P.alive)return;P.cur=1-P.cur;P.reload=0;P.cd=.35;showGun();q('.vm').animate([{translate:'0 160px'},{translate:'0 0'}],{duration:300,easing:'ease-out'});se('pa',.8)}
 showGun();
 const fwd=e=>[Math.sin(e.yaw)*Math.cos(e.pitch||0),Math.sin(e.pitch||0),-Math.cos(e.yaw)*Math.cos(e.pitch||0)];
 // ── 経路探索 ──
 const walk=(c,r)=>!HGT[(grid[r]||'')[c]]&&(grid[r]||'')[c]!==undefined;
 function path(a,b){const sc=a.x/CS|0,sr=a.z/CS|0,gc=b.x/CS|0,gr=b.z/CS|0,prev=new Int16Array(W*H).fill(-1),st=sr*W+sc,go=gr*W+gc,qu=[st];prev[st]=st;for(let h=0;h<qu.length;h++){const v=qu[h];if(v===go)break;const c=v%W,r=v/W|0;for(const [dc,dr] of [[1,0],[-1,0],[0,1],[0,-1]]){const n=(r+dr)*W+c+dc;if(walk(c+dc,r+dr)&&prev[n]<0){prev[n]=v;qu.push(n)}}}
  if(prev[go]<0)return[];const out=[];for(let v=go;v!==st;v=prev[v])out.unshift([(v%W)*CS+1,(v/W|0)*CS+1]);return out}
 function bot(e,dt){const foes=s.ents.filter(o=>o.team!==e.team&&o.alive);if(!foes.length)return;e.pt-=dt;e.st-=dt;
  if(!e.target||!e.target.alive||e.pt<=0){let best=null,bd=1e9;for(const o of foes){const d=Math.hypot(o.x-e.x,o.z-e.z)-(sees(e,o)?20:0)+(o.me?-1:0);if(d<bd){bd=d;best=o}}e.target=best}
  const t=e.target,d=Math.hypot(t.x-e.x,t.z-e.z),vis=sees(e,t),w=e.guns[e.cur],sp=(e.slow>0?1.1:3.5)*dt;let mx=0,mz=0;
  if(e.pt<=0){e.pt=.7+Math.random()*.6;e.path=vis?[]:path(e,t)}
  if(vis&&d<w.s.range){const want=Math.atan2(t.x-e.x,-(t.z-e.z));let df=Math.atan2(Math.sin(want-e.yaw),Math.cos(want-e.yaw));e.yaw+=clamp(df,-6*dt,6*dt);e.react+=dt;
   if(e.st<=0){e.st=.5+Math.random();e.strafe=pickA([-1,1,0,1,-1])}const ux=(t.x-e.x)/d,uz=(t.z-e.z)/d,near=w.gun.t==='shot'?4:w.gun.t==='snipe'?20:9,f=d>near+2?1:d<near-3?-1:0;mx=ux*f-uz*e.strafe*.8;mz=uz*f+ux*e.strafe*.8;
   if(e.react>s.diff.react*(w.gun.t==='snipe'?1.9:1)&&Math.abs(df)<.3&&e.cd<=0){const miss=(1-(e.team?s.diff.acc:.45))*.16,ty=1.15+rand(-.25,.3),dd=Math.max(d,.1),vx=(t.x-e.x)/dd+rand(-miss,miss),vy=(ty-1.55)/dd+rand(-miss,miss)*.6,vz=(t.z-e.z)/dd+rand(-miss,miss);trigger(e,[vx,vy,vz]);e.cd*=1.25+Math.random()*.5}}
  else{e.react=0;if(!e.path.length)e.path=path(e,t);const n=e.path[0];if(n){const ux=n[0]-e.x,uz=n[1]-e.z,l=Math.hypot(ux,uz);if(l<.35)e.path.shift();else{mx=ux/l;mz=uz/l;const want=Math.atan2(ux,-uz);e.yaw+=clamp(Math.atan2(Math.sin(want-e.yaw),Math.cos(want-e.yaw)),-7*dt,7*dt)}}}
  const l=Math.hypot(mx,mz);if(l>.05){move(e,mx/l*sp,mz/l*sp);e.walk+=dt*9}
  for(const o of s.ents)if(o!==e&&o.alive){const ax=e.x-o.x,az=e.z-o.z,q_=Math.hypot(ax,az);if(q_<.9&&q_>.001)move(e,ax/q_*(.9-q_)*.5,az/q_*(.9-q_)*.5)}}
 // ── 操作 ──
 const stick={id:null,x:0,y:0,vx:0,vy:0},looks=new Map();let firing=new Set();
 const look=(dx,dy)=>{const k=.0056*g.sens*(s.zoom?.4:1);P.yaw+=dx*k;P.pitch=clamp(P.pitch-dy*k*.85,-1.1,1.1)};
 const stickEl=q('.stick'),knob=stickEl.firstChild;
 ui.addEventListener('pointerdown',e=>{if(s.paused||s.over||e.target.closest('.menu,.pz,.rl,.sw,.zm,.au'))return;e.preventDefault();try{ui.setPointerCapture(e.pointerId)}catch{}const r=ui.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
  if(e.target.closest('.fire')){firing.add(e.pointerId);looks.set(e.pointerId,[e.clientX,e.clientY]);q('.fire').classList.add('on')}
  else if(stick.id===null&&x<r.width*.46&&y>r.height*.28&&e.pointerType!=='mouse'){Object.assign(stick,{id:e.pointerId,x:e.clientX,y:e.clientY,vx:0,vy:0});stickEl.classList.remove('hide');stickEl.style.left=x+'px';stickEl.style.top=y+'px';knob.style.translate=''}
  else looks.set(e.pointerId,[e.clientX,e.clientY])},sig);
 ui.addEventListener('pointermove',e=>{if(e.pointerId===stick.id){let dx=e.clientX-stick.x,dy=e.clientY-stick.y;const l=Math.hypot(dx,dy),m=52;if(l>m){dx*=m/l;dy*=m/l}stick.vx=dx/m;stick.vy=dy/m;knob.style.translate=`${dx}px ${dy}px`;return}const q_=looks.get(e.pointerId);if(q_){look(e.clientX-q_[0],e.clientY-q_[1]);looks.set(e.pointerId,[e.clientX,e.clientY])}},sig);
 const up=e=>{if(e.pointerId===stick.id){stick.id=null;stick.vx=stick.vy=0;stickEl.classList.add('hide')}looks.delete(e.pointerId);firing.delete(e.pointerId);if(!firing.size)q('.fire').classList.remove('on')};
 ui.addEventListener('pointerup',up,sig);ui.addEventListener('pointercancel',up,sig);
 for(const n of ['touchstart','touchmove','touchend','gesturestart','dblclick','contextmenu'])ui.addEventListener(n,e=>{if(!e.target.closest('button,.menu'))e.preventDefault()},{passive:false,signal:abort.signal});
 const tap=(sel,fn)=>q(sel).addEventListener('pointerdown',e=>{e.preventDefault();fn()},sig);
 tap('.rl',()=>P.alive&&reload(P));tap('.sw',swap);tap('.zm',()=>s.zoom=!s.zoom);
 const autoLabel=()=>{q('.au').textContent='オート射撃 '+(g.auto?'ON':'OFF');q('.au').classList.toggle('on',!!g.auto)};autoLabel();tap('.au',()=>{g.auto=g.auto?0:1;saveStats();autoLabel()});
 function pause(){if(s.over||s.paused)return;s.paused=!on;firing.clear();looks.clear();stick.id=null;stick.vx=stick.vy=0;stickEl.classList.add('hide');const m=q('.menu');m.classList.remove('hide');
  m.innerHTML=`<div><h3>一時停止</h3><p>左の画面をなぞって移動／右の画面をなぞって視点<br>「撃つ」を押したままでも狙えます</p><label>視点の速さ<input type="range" min="0.4" max="2.4" step="0.1" value="${g.sens}"></label><button type="button" class="fgo">再開</button><button type="button" class="quit">${on?'降参する（負けになります）':'やめる（ptはもらえません）'}</button>${on?'<p>オンラインでは試合は止まりません</p>':''}</div>`;
  m.querySelector('input').oninput=e=>{g.sens=+e.target.value;saveStats()};m.querySelector('.fgo').onclick=()=>{m.classList.add('hide');s.paused=false;s.last=realNow()};m.querySelector('.quit').onclick=()=>{if(on)return finishOnline(-1,'降参した');stopGame();lobby()}}
 q('.pz').onclick=pause;document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()},sig);
 addEventListener('keydown',e=>{s.keys[e.code]=1;if(e.code==='KeyR')reload(P);if(e.code==='KeyQ')swap();if(e.code==='Escape')pause();if(e.code==='Space')e.preventDefault()},sig);addEventListener('keyup',e=>s.keys[e.code]=0,sig);
 function end(){if(on)return timeUp();if(s.over)return;s.over=true;countKills();const [a,b]=s.score,win=a>b,draw=a===b,pt=Math.round(((win?80:draw?45:25)+Math.min(60,P.k*5))*s.diff.mul);
  stats.pt+=pt;if(win)g.w=(g.w||0)+1;else if(!draw)g.l=(g.l||0)+1;upDone();se(win?'win':'lose',1.1);
  setTimeout(()=>{if(s.dead)return;const m=q('.menu');m.classList.remove('hide');const mvp=[...s.ents].sort((x,y)=>y.k-x.k||x.d-y.d)[0];
   m.innerHTML=`<div class="end ${win?'win':''}"><h3>${win?'VICTORY':draw?'DRAW':'DEFEAT'}</h3><p class="sc"><b class="t0">${a}</b> - <b class="t1">${b}</b></p><table>${[...s.ents].sort((x,y)=>x.team-y.team||y.k-x.k).map(e=>`<tr class="t${e.team}${e.me?' me':''}"><td>${e===mvp?'👑':''}${esc(e.name)}${e.me?'（あなた）':''}</td><td>${e.k}キル</td><td>${e.d}デス</td></tr>`).join('')}</table><p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度</button><button type="button" class="quit">ロビーへ</button></div>`;
   m.querySelector('.fgo').onclick=()=>{stopGame();startGame()};title();m.querySelector('.quit').onclick=()=>{stopGame();lobby()}},900)}
 function countKills(){g.k=(g.k||0)+P.k;if(P.k){g.ck={...g.ck,[P.card]:(g.ck?.[P.card]||0)+P.k}}}
 // ── 通信（自分のHPは自分の端末が決める。相手へのダメージは「相手の何回目の命に合計いくつ」で送るので、届き遅れても二重にならない） ──
 const out={life:0,dmg:0,ice:0},seen={life:0,dmg:0,ice:0,shots:0,n:0};let seq=0,sending=false,sentAt=0,okAt=realNow(),gotAt=realNow(),last=null,fin=0;
 function netHit(v,dmg,gs){if(out.life!==v.d){out.life=v.d;out.dmg=0}out.dmg+=dmg;if(gs?.a.freeze&&Math.random()*100<gs.a.freeze)out.ice++}
 function netPush(force){const t=realNow();if(!force&&(sending||t-sentAt<100))return;sending=true;sentAt=t;const r=v=>Math.round(v*100)/100;
  const v=JSON.stringify([++seq,r(P.x),r(P.z),r(P.yaw),r(P.pitch),Math.ceil(P.hp),P.alive?1:0,P.inv>0?1:0,P.d,P.cur,s.shots||0,out.life,out.dmg,out.ice,fin]);
  netReq('PUT',`fpsRooms/${on.code}/p/${on.role}`,v).then(()=>okAt=realNow()).catch(()=>{}).finally(()=>sending=false)}
 function netRead(v){if(typeof v!=='string'||s.dead)return;let a;try{a=JSON.parse(v)}catch{return}if(!Array.isArray(a)||a[0]<=seen.n)return;const f=(k,lo,hi)=>{const x=+a[k];return Number.isFinite(x)?clamp(x,lo,hi):lo};seen.n=a[0];gotAt=realNow();
  const d=f(8,0,99)|0,alive=!!a[6];
  while(F.d<d&&!s.over){F.alive=true;die(F,P,false)}
  if(alive&&!F.alive&&F.d===d){F.alive=true;F.fall=0;F.x=f(1,0,WX);F.z=f(2,0,WZ)}
  last={x:f(1,0,WX),z:f(2,0,WZ),yaw:f(3,-1e6,1e6),pitch:f(4,-1.2,1.2)};F.hp=f(5,0,F.max);F.inv=a[7]?.3:0;F.cur=Math.min(f(9,0,1)|0,F.guns.length-1);
  const shots=f(10,0,1e7)|0;if(shots>seen.shots){if(F.alive&&seen.shots)foeShot();seen.shots=shots}
  const life=f(11,0,99)|0,dm=f(12,0,99999),ice=f(13,0,1e6)|0;if(life!==seen.life){seen.life=life;seen.dmg=0}
  if(dm>seen.dmg){const delta=Math.min(dm-seen.dmg,P.max);seen.dmg=dm;if(life===P.d&&P.alive)hurt(P,F,delta,false,false,null)}
  if(ice>seen.ice){seen.ice=ice;P.slow=1.4}
  if(a[14])seen.fin=true;if(P.d>=s.goal||F.d>=s.goal)end()}
 function foeShot(){const w=F.guns[F.cur],cp=Math.cos(F.pitch||0),dx=Math.sin(F.yaw)*cp,dy=Math.sin(F.pitch||0),dz=-Math.cos(F.yaw)*cp,wd=cast(F.x,1.5,F.z,dx,dy,dz,w.s.range),rx=Math.cos(F.yaw),rz=Math.sin(F.yaw);
  s.fx.push({k:'line',a:[F.x+dx*.9+rx*.45,1.15+dy*.9,F.z+dz*.9+rz*.45],b:[F.x+dx*wd,1.5+dy*wd,F.z+dz*wd],col:[1,.4,.5],life:.09,max:.09,w:.03});F.cd=0;const d=Math.hypot(F.x-P.x,F.z-P.z);if(d<30)sfx('shot',.2*(1-d/34),150)}
 function remote(dt){if(!last)return;const k=Math.min(1,dt*11),dx=last.x-F.x,dz=last.z-F.z,d=Math.hypot(dx,dz);if(d>6){F.x=last.x;F.z=last.z}else{F.x+=dx*k;F.z+=dz*k}if(d>.05)F.walk+=dt*9;F.yaw+=Math.atan2(Math.sin(last.yaw-F.yaw),Math.cos(last.yaw-F.yaw))*k;F.pitch=last.pitch}
 function timeUp(){if(s.over)return;if(P.d>=s.goal||F.d>=s.goal)return decide();if(!fin){fin=1;netPush(true);setTimeout(()=>{if(!s.dead&&!s.over)decide()},1800)}}
 function decide(){const a=F.d,b=P.d;finishOnline(a>b?1:a<b?-1:0,'')}
 function finishOnline(res,why){if(s.over)return;s.over=true;fin=1;netPush(true);countKills();const o=O();o.kill+=P.k;const r=applyOnline(res),pt=res===null?0:res>0?80:res<0?25:45;stats.pt+=pt;upDone();pushRank().catch(()=>{});title();if(res!==null)se(res>0?'win':'lose',1.1);if(r.up)setTimeout(()=>se('lvup',1.3),900);
  if(why==='降参した')netReq('PUT',`fpsRooms/${on.code}/quit/${on.role}`,true).catch(()=>{});
  if(on.role==='h')setTimeout(()=>netReq('DELETE','fpsRooms/'+on.code).catch(()=>{}),15000);
  const m=q('.menu');m.classList.remove('hide');m.innerHTML=`<div class="end ${res>0?'win':''}"><h3>${res===null?'中断':res>0?'VICTORY':res<0?'DEFEAT':'DRAW'}</h3>${why?`<p>${why}</p>`:''}<p class="sc"><b class="t0">${F.d}</b> - <b class="t1">${P.d}</b></p><p>VS ${esc(F.name)} ${tierTag(on.foe.rate)}</p><p>${tierTag(o.rate)} レート <b>${o.rate}</b>（${r.diff>0?'+':''}${r.diff}）</p>${r.up?`<p class="up">⬆ ${r.up}ランクに昇格！ +${r.bonus}pt</p>`:''}<p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度さがす</button><button type="button" class="quit">ロビーへ</button></div>`;
  m.querySelector('.fgo').onclick=()=>{stopGame();page='net';lobby();randomMatch()};m.querySelector('.quit').onclick=()=>{stopGame();page='rank';lobby()}}
 if(on){O().pend=1;saveStats();
  const w1=netWatch(`fpsRooms/${on.code}/p/${on.role==='h'?'g':'h'}`,netRead),w2=netWatch(`fpsRooms/${on.code}/quit/${on.role==='h'?'g':'h'}`,v=>{if(v&&!s.over&&!s.dead)setTimeout(()=>{if(!s.over&&!s.dead)finishOnline(1,'相手が対戦を抜けた')},600)});
  const beat=setInterval(()=>{if(s.dead||s.over)return;netPush();const t=realNow();if(t-gotAt>12000){if(t-okAt<4000)finishOnline(1,'相手の通信が切れた');else finishOnline(null,'通信が切れたため、勝敗はつきません')}},250);
  let hid=0;document.addEventListener('visibilitychange',()=>{if(document.hidden)hid=Date.now();else if(hid&&Date.now()-hid>11000&&!s.over)finishOnline(-1,'画面を長く離れたため負けになりました');else{gotAt=okAt=realNow()}},sig);
  s.netOff=()=>{w1();w2();clearInterval(beat);if(!s.over){applyOnline(-1);saveStats();netReq('PUT',`fpsRooms/${on.code}/quit/${on.role}`,true).catch(()=>{})}};
  s.net={read:netRead,out,F}}
 s.api={P,pause,end,hurt,sees,spawn};
 // ── 更新 ──
 let aimOn=false;
 function update(dt){if(s.count>0){const n=Math.ceil(s.count-.5);s.count-=dt;const m=Math.ceil(s.count-.5);if(m!==n&&m>=0)center(m?`<b>${m}</b>`:'<b>FIGHT!</b>',800)}
  if(on){remote(dt);netPush()}
  if(!s.over&&s.count<=0){s.t-=dt;if(s.t<=0){s.t=0;end()}}
  for(const e of s.ents){e.flash=Math.max(0,e.flash-dt);e.slow=Math.max(0,e.slow-dt);e.cd-=dt;e.inv-=dt;e.hurt+=dt;
   if(e.remote){if(!e.alive)e.fall+=dt;continue}
   if(!e.alive){e.fall+=dt;e.resp-=dt;if(e.resp<=0&&!s.over)spawn(e);continue}
   if(e.reload>0){e.reload-=dt;if(e.reload<=0){const w=e.guns[e.cur];w.ammo=w.s.mag}}
   if(e.hurt>5)e.hp=Math.min(e.max,e.hp+e.max*.07*dt);
   if(!e.me&&!s.over)bot(e,dt)}
  if(P.alive&&!s.over&&s.count<=0){const k=s.keys;let fx=(k.KeyD?1:0)-(k.KeyA?1:0)+stick.vx,fz=(k.KeyW||k.ArrowUp?1:0)-(k.KeyS||k.ArrowDown?1:0)-stick.vy;P.yaw+=((k.ArrowRight?1:0)-(k.ArrowLeft?1:0))*2.4*dt;
   const l=Math.hypot(fx,fz);if(l>.08){const m=Math.min(1,l),w=P.guns[P.cur],sp=5.2*(1+(w.s.a.speed||0)/100)*(s.zoom?.5:1)*(P.slow>0?.4:1)*m*dt/l,sn=Math.sin(P.yaw),cs=Math.cos(P.yaw);move(P,(sn*fz+cs*fx)*sp,(-cs*fz+sn*fx)*sp);P.walk+=dt*9*m}
   // 照準補正と自動射撃
   const w=P.guns[P.cur],f=fwd(P);let near=null,na=9;const help=1+(w.s.a.aim||0)/60;
   for(const o of s.ents)if(o.team&&o.alive){const dx=o.x-P.x,dz=o.z-P.z,d=Math.hypot(dx,dz),ang=Math.atan2(Math.sin(Math.atan2(dx,-dz)-P.yaw),Math.cos(Math.atan2(dx,-dz)-P.yaw));if(Math.abs(ang)<na&&d<w.s.range&&Math.abs(ang)<(.12+.5/Math.max(d,3))*help&&sees(P,o)){na=Math.abs(ang);near={o,ang,d}}}
   if(near&&(stick.id!==null||looks.size||firing.size||k.Space)){P.yaw+=near.ang*Math.min(1,dt*3.2*help);const tp=Math.atan2(-.4,near.d);P.pitch+=(tp-P.pitch)*Math.min(1,dt*1.8*help)}
   aimOn=false;if(near){const f2=fwd(P);aimOn=!!rayEnt(near.o,P.x,1.55,P.z,f2[0],f2[1],f2[2],w.s.range,.012*help)}
   if(firing.size||k.Space||g.auto&&aimOn)trigger(P,fwd(P))}
  for(const f of s.fx){f.life-=dt;if(f.k==='dot'){f.x+=f.vx*dt;f.y+=f.vy*dt;f.z+=f.vz*dt;f.vy-=f.grav*dt;f.vx*=.95;f.vz*=.95}}
  s.fx=s.fx.filter(f=>f.life>0).slice(-420);s.shake=Math.max(0,s.shake-dt)}
 // ── 描画 ──
 const mul=(a,b)=>{const o=new Float32Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o};
 let VP,cam,fov=1.15;
 function bind(b){gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.vertexAttribPointer(A.p,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(A.t,2,gl.FLOAT,false,24,12);gl.vertexAttribPointer(A.l,1,gl.FLOAT,false,24,20)}
 const draw=(m,t,tint=[1,1,1,1],fk=1,fl=0)=>{if(!m.n)return;bind(m.b);gl.bindTexture(gl.TEXTURE_2D,t.t);gl.uniform4fv(U.tint,tint);gl.uniform1f(U.fk,fk);gl.uniform1f(U.flashy,fl);gl.drawArrays(gl.TRIANGLES,0,m.n)};
 function spr(t,c,w,h,tint,opt={}){const rx=Math.cos(P.yaw),rz=Math.sin(P.yaw),rl=opt.roll||0,cr=Math.cos(rl),sr=Math.sin(rl),pt=(a,b)=>{const u=a*cr-b*sr,v=a*sr+b*cr;return[c[0]+rx*u,c[1]+v,c[2]+rz*u]},p=[pt(-w/2,-h/2),pt(w/2,-h/2),pt(w/2,h/2),pt(-w/2,h/2)],uv=opt.flip?[[1,1],[0,1],[0,0],[1,0]]:[[0,1],[1,1],[1,0],[0,0]],d=[];for(const i of [0,1,2,0,2,3])d.push(...p[i],...uv[i],1);
  gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:6},t,tint,opt.fk??1,opt.fl||0)}
 function flat(t,x,y,z,r,tint){const d=[],p=[[x-r,y,z+r,0,1],[x+r,y,z+r,1,1],[x+r,y,z-r,1,0],[x-r,y,z-r,0,0]];for(const i of [0,1,2,0,2,3])d.push(...p[i],1);gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:6},t,tint)}
 function render(){const dpr=Math.min(devicePixelRatio||1,isLite()?1:1.6),w=Math.round(cv.clientWidth*dpr),h=Math.round(cv.clientHeight*dpr);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}gl.viewport(0,0,w,h);
  const asp=w/Math.max(h,1),wantF=(s.zoom?.34:asp<1?1.22:.98);fov+=(wantF-fov)*.28;const f=1/Math.tan(fov/2),near=.08,far=220,proj=[f/asp,0,0,0,0,f,0,0,0,0,(far+near)/(near-far),-1,0,0,2*far*near/(near-far),0];
  const bobv=P.alive?Math.sin(P.walk*1.1)*.045:0,eye=P.alive?1.55+bobv:Math.max(.35,1.55-P.fall*2.4),shk=s.shake*.05;cam=[P.x+rand(-shk,shk),eye+rand(-shk,shk),P.z];
  const cy=Math.cos(P.yaw),sy=Math.sin(P.yaw),cp=Math.cos(P.pitch),sp=Math.sin(P.pitch);
  const view=mul([1,0,0,0,0,cp,-sp,0,0,sp,cp,0,0,0,0,1],mul([cy,0,-sy,0,0,1,0,0,sy,0,cy,0,0,0,0,1],[1,0,0,0,0,1,0,0,0,0,1,0,-cam[0],-cam[1],-cam[2],1]));VP=mul(proj,view);
  const fogc=hex(map.sky[1]);gl.clearColor(...fogc,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniform3fv(U.fog,fogc);
  gl.disable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.uniformMatrix4fv(U.M,false,mul(VP,[1,0,0,0,0,1,0,0,0,0,1,0,cam[0],0,cam[2],1]));gl.uniform3f(U.cam,0,0,0);draw(M3.sky,T.sky,[1,1,1,1],0);
  gl.enable(gl.DEPTH_TEST);gl.uniformMatrix4fv(U.M,false,VP);gl.uniform3fv(U.cam,cam);draw(M3.f,T.f);draw(M3['#'],T.wall);draw(M3.P,T.P);draw(M3.B,T.B);
  gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);draw(M3.sh,T.shade);
  for(const e of s.ents)if(!e.me&&e.alive)flat(T.dot,e.x,.02,e.z,.75,[0,0,0,.6]);
  gl.depthMask(true);
  const others=s.ents.filter(e=>!e.me&&(e.alive||e.fall<.7)).sort((a,b)=>Math.hypot(b.x-P.x,b.z-P.z)-Math.hypot(a.x-P.x,a.z-P.z));
  for(const e of others){const a=e.alive?1:Math.max(0,1-e.fall/.7),bob=Math.abs(Math.sin(e.walk))*.09+Math.sin(realNow()/420+e.card)*.015,drop=e.alive?0:e.fall*1.4,fl=e.flash>0?.7:0,roll=(e.alive?Math.sin(e.walk)*.05:e.fall*2),rx=Math.cos(P.yaw),rz=Math.sin(P.yaw),tx=(P.x-e.x),tz=(P.z-e.z),tl=Math.hypot(tx,tz)||1,fx=tx/tl,fz=tz/tl,ghost=e.inv>0&&e.alive?.55:1;
   for(const k of [-1,1]){const sw=Math.sin(e.walk+(k>0?Math.PI:0));spr(T.leg,[e.x+rx*k*.2-fx*.03,.34+Math.max(0,sw)*.14-drop*.3,e.z+rz*k*.2-fz*.03],.34,.68,[1,1,1,a],{roll:sw*.16,fl})}
   spr(e.tx,[e.x,1.22+bob-drop,e.z],1.12,1.68,[1,1,1,a*ghost],{roll,fl});
   if(e.alive){const side=Math.sin(e.yaw-P.yaw),toRight=side>=0;spr(e.gtx,[e.x+rx*(toRight?.34:-.34)+fx*.12,.9+bob,e.z+rz*(toRight?.34:-.34)+fz*.12],.98,.6,[1,1,1,1],{flip:toRight,roll:toRight?.05:-.05,fl:fl*.5})}}
  gl.depthMask(false);
  for(const e of others)if(e.alive&&(!e.team||e.hurt<4)){const wd=1,hp=e.hp/e.max,y=2.38,rx=Math.cos(P.yaw),rz=Math.sin(P.yaw);spr(T.white,[e.x,y,e.z],wd,.09,[0,0,0,.65],{fk:0});spr(T.white,[e.x-rx*wd*(1-hp)/2,y,e.z-rz*wd*(1-hp)/2],wd*hp,.065,e.team?[1,.3,.38,1]:[.3,.8,1,1],{fk:0});if(!e.team)spr(T.dot,[e.x,y+.24,e.z],.26,.26,[.4,.85,1,1],{fk:0})}
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE);
  for(const p of s.fx){const a=Math.min(1,p.life/p.max*1.6);if(p.k==='dot')spr(T.dot,[p.x,p.y,p.z],p.size,p.size,[...p.col,a],{fk:0});else{const [ax,ay,az]=p.a,[bx,by,bz]=p.b,dx=bx-ax,dy=by-ay,dz=bz-az,vx=cam[0]-ax,vy=cam[1]-ay,vz=cam[2]-az;let nx=dy*vz-dz*vy,ny=dz*vx-dx*vz,nz=dx*vy-dy*vx;const l=Math.hypot(nx,ny,nz)||1;nx*=p.w/l;ny*=p.w/l;nz*=p.w/l;const q_=[[ax+nx,ay+ny,az+nz,.5,.2],[ax-nx,ay-ny,az-nz,.5,.8],[bx-nx,by-ny,bz-nz,.5,.8],[bx+nx,by+ny,bz+nz,.5,.2]],d=[];for(const i of [0,1,2,0,2,3])d.push(...q_[i],1);gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:6},T.dot,[...p.col,a],0)}}
  gl.depthMask(true)}
 // ── HUD ──
 const mini=q('.mini').getContext('2d');let hudKey='';
 function hud(dt){const w=P.guns[P.cur],tm=Math.ceil(s.t),key=[tm,s.score,Math.ceil(P.hp),w.ammo,P.reload>0,P.cur,s.zoom].join();
  if(key!==hudKey){hudKey=key;q('.tm').textContent=(tm/60|0)+':'+String(tm%60).padStart(2,'0');q('.sa').textContent=s.score[0];q('.sb').textContent=s.score[1];q('.hp i').style.width=Math.max(0,P.hp/P.max*100)+'%';q('.hp span').textContent=`HP ${Math.ceil(P.hp)} / ${P.max}`;q('.hp').classList.toggle('low',P.hp<P.max*.3);
   q('.ammo b').textContent=P.reload>0?'装填中':w.ammo+' / '+w.s.mag;q('.ammo small').textContent=w.gun.n;ui.classList.toggle('zoom',s.zoom)}
  q('.xh').classList.toggle('on',aimOn);q('.vm').style.setProperty('--b',(P.alive?Math.sin(P.walk*1.1)*5:0)+'px');q('.vm').classList.toggle('off',!P.alive);
  for(let i=nums.length-1;i>=0;i--){const n=nums[i];n.t-=dt;n.y+=dt*.9;const X=VP[0]*n.x+VP[4]*n.y+VP[8]*n.z+VP[12],Y=VP[1]*n.x+VP[5]*n.y+VP[9]*n.z+VP[13],Wp=VP[3]*n.x+VP[7]*n.y+VP[11]*n.z+VP[15];if(n.t<=0){n.n.remove();nums.splice(i,1);continue}n.n.style.display=Wp>0?'':'none';n.n.style.left=(X/Wp*.5+.5)*100+'%';n.n.style.top=(.5-Y/Wp*.5)*100+'%';n.n.style.opacity=Math.min(1,n.t*3)}
  s.mini-=dt;if(s.mini>0)return;s.mini=.1;const k=168/WX;mini.clearRect(0,0,168,168);mini.fillStyle='#070918b0';mini.fillRect(0,0,168,168);for(let r=0;r<H;r++)for(let c=0;c<W;c++){const h_=HGT[grid[r][c]];if(h_){mini.fillStyle=grid[r][c]==='B'?'#a87c46':'#8d97c4';mini.fillRect(c*CS*k,r*CS*k,CS*k+.5,CS*k+.5)}}
  for(const e of s.ents){if(!e.alive||e.me)continue;if(e.team&&!(e.cd>-.9||s.ents.some(o=>!o.team&&o.alive&&sees(o,e))))continue;mini.fillStyle=e.team?'#ff5468':'#3fb4ff';mini.beginPath();mini.arc(e.x*k,e.z*k,4.5,0,7);mini.fill()}
  mini.save();mini.translate(P.x*k,P.z*k);mini.rotate(P.yaw);mini.fillStyle='#ffe27a';mini.beginPath();mini.moveTo(0,-8);mini.lineTo(6,6);mini.lineTo(0,3);mini.lineTo(-6,6);mini.fill();mini.restore()}
 function loop(){if(s.dead)return;const now=realNow(),dt=Math.min(.05,(now-s.last)/1000);s.last=now;if(!s.paused){update(dt);if(s.dead)return;render();hud(dt)}else render();realRAF(loop)}
 gl.canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();if(!s.dead){stopGame();lobby('描画が止まったため試合を中断しました')}},sig);
 center(on?`<b>VS ${esc(F.name)}</b><small>先に${WINK}回倒した方の勝ち</small>`:'<b>FIGHT!</b><small>先に12回倒したチームの勝ち</small>',1600);se('open',.8);realRAF(loop)}
window.FPS={open,close,get state(){return S},G,gunStat,start:()=>startGame(),O,applyOnline,get net(){return N}};
setTimeout(title,800);
})();
