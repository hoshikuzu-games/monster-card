(()=>{
// ══ 大型アップデート「召喚録II 星降りの夜」: 星屑・流れ星・ルーレット・特訓・収集報酬・週替わりイベント・称号 ══
const RK=['N','R','SR','SSR','UR','XR','LR','GR'];
const B=()=>{const b=stats.big||={};if(!b.cnt)b.cnt={};if(!b.tr)b.tr={};if(!b.col)b.col={};if(!b.tg)b.tg={};return b};
const bc=k=>B().cnt[k]||0,bcount=(k,n=1)=>{B().cnt[k]=bc(k)+n};
const nowMs=()=>Date.now();
const dayKey=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const weekIdx=()=>Math.floor((nowMs()/864e5+3)/7);
const THEMES=[['🌟 星屑2倍週間','流れ星・開封・ルーレットでもらえる星屑が2倍','#f59e0b','#7c3aed'],['💪 特訓30%OFF週間','特訓にかかるptが3割引','#10b981','#2563eb'],['🎡 ルーレットおかわり週間','ルーレットの無料が1日2回','#ec4899','#7c3aed'],['👑 主役ブースト週間','今週の主役カードの力が+50%（ふだんは+25%）','#ef4444','#f59e0b']];
const theme=()=>weekIdx()%4;
const rc=r=>(R[r]||['#9aa0b5'])[0];
// ── 星屑 ──
const DUST={N:0,R:0,SR:1,SSR:3,UR:8,XR:20,LR:40,GR:80,SECRET:100};
const dustMul=()=>theme()===0?2:1;
const addDust=n=>{n=Math.round(n*dustMul());B().dust=(B().dust||0)+n;saveStats();return n};
const dust=()=>B().dust||0;
// ── 特訓 ──
const TMAX={N:5,R:8,SR:10,SSR:12,UR:15,XR:20,LR:25,GR:30,SECRET:30},TPER={N:1,R:1,SR:1,SSR:2,UR:2,XR:3,LR:3,GR:4,SECRET:4},TBASE={N:15,R:40,SR:100,SSR:260,UR:700,XR:2000,LR:4500,GR:8000,SECRET:8000};
const tLv=i=>B().tr[i]||0,tMax=i=>TMAX[C[i][2]]||5,tBonus=i=>tLv(i)*(TPER[C[i][2]]||1);
const tCost=i=>Math.round(TBASE[C[i][2]]*Math.pow(tLv(i)+1,1.35)*(theme()===1?.7:1));
const canTrain=i=>C[i]&&C[i][3]>0&&own[i]&&tLv(i)<tMax(i);
function doTrain(i,useTicket){if(!canTrain(i))return '';const b=B();if(useTicket){if(!(b.tt>0))return '特訓チケットがありません';b.tt--}else{const c=tCost(i);if(stats.pt<c)return 'ptが足りません（必要 '+c+'pt）';stats.pt-=c}
 b.tr[i]=tLv(i)+1;bcount('train');saveStats();flashId=i;return '⚡ '+C[i][0]+' が 特訓Lv.'+tLv(i)+' に！ 力 +'+(TPER[C[i][2]]||1)}
let flashId=-1,bulkArm='';
function bulkTrain(rank){const ids=Object.keys(own).map(Number).filter(i=>C[i]&&C[i][2]===rank&&canTrain(i));let n=0,spent=0;for(let g=0;g<400;g++){let best=-1,bcst=Infinity;for(const i of ids){if(!canTrain(i))continue;const c=tCost(i);if(c<bcst){bcst=c;best=i}}if(best<0||stats.pt<bcst)break;stats.pt-=bcst;spent+=bcst;B().tr[best]=tLv(best)+1;n++}
 if(!n)return 'ptが足りません';bcount('train',n);saveStats();return `🔥 まとめ特訓！ ${n}回・${spent}pt`}
// ── 収集（図鑑の達成率）──
const ALLR=r=>C.filter((c,i)=>c[2]===r&&i!==RUKIL).length,HAVER=r=>Object.keys(own).filter(i=>C[i]&&+i!==RUKIL&&C[i][2]===r&&own[i]>0).length;
const MULR={N:1,R:1.5,SR:2,SSR:3,UR:5,XR:8,LR:12,GR:20};
const STEPS=[.25,.5,.75,1];
const colRew=(r,k)=>{const m=MULR[r],f=k+1;return{pt:Math.round(100*m*f),dust:Math.ceil(4*m*f/2),tt:k===3?Math.ceil(m/2):0,stars:k>=2?Math.round(5*m):0}};
const colKey=(r,k)=>r+k;
const colOk=(r,k)=>{const t=ALLR(r);return t>0&&HAVER(r)>=Math.ceil(t*STEPS[k])};
const colBonus=()=>{const kinds=Object.keys(own).filter(i=>own[i]>0&&C[i]&&+i!==RUKIL).length,tot=C.length-1;return Math.floor(Math.min(1,kinds/tot)*10)*.01};
function claimCol(r,k){const b=B(),key=colKey(r,k);if(b.col[key]||!colOk(r,k))return '';const w=colRew(r,k);b.col[key]=1;stats.pt+=w.pt;addDust(w.dust);if(w.tt)b.tt=(b.tt||0)+w.tt;if(w.stars)stats.stars=(stats.stars||0)+w.stars;saveStats();return `📚 ${r} ${STEPS[k]*100}% 達成！ +${w.pt}pt・星屑${w.dust}${w.tt?'・特訓チケット'+w.tt:''}${w.stars?'・しるし'+w.stars:''}`}
function claimAllCol(){let n=0,pt=0;for(const r of RK)for(let k=0;k<4;k++)if(!B().col[colKey(r,k)]&&colOk(r,k)){pt+=colRew(r,k).pt;claimCol(r,k);n++}return n?`📚 ${n}個まとめて受け取り！ +${pt}pt ほか`:''}
// ── 週替わりイベント ──
const WM=[['pk','カードを60枚引く',()=>stats.packs,60,[20,300]],['win','バトルで8回勝つ',()=>wins(),8,[25,400]],['mg','合成を5回する',()=>cnt('mok')+cnt('mfail'),5,[15,250]],['tr','特訓を10回する',()=>bc('train'),10,[20,300]],['st','流れ星を15個つかまえる',()=>bc('star'),15,[15,200]],['sp','ルーレットを3回まわす',()=>bc('spin'),3,[10,200]]];
function wk(){const b=B(),k=String(weekIdx());if(!b.wk||b.wk.k!==k){if(b.wk&&b.wk.all)bcount('weeks');b.wk={k,base:Object.fromEntries(WM.map(m=>[m[0],m[2]()])),got:{},all:false};saveStats()}return b.wk}
const wNow=m=>Math.min(m[3],m[2]()-wk().base[m[0]]);
function starCard(){const pool=C.map((c,i)=>i).filter(i=>C[i][3]>0&&['SR','SSR','UR'].includes(C[i][2])&&i!==RUKIL);if(!pool.length)return -1;return pool[seed('star'+weekIdx())%pool.length]}
function claimWk(k){const w=wk();if(k==='all'){if(w.all||!WM.every(m=>w.got[m[0]]))return '';w.all=true;giveTicket('SSR');B().tt=(B().tt||0)+3;addDust(30);saveStats();return '🎁 全部達成！ SSR以上確定チケット・特訓チケット3・星屑30'}
 const m=WM.find(x=>x[0]===k);if(!m||w.got[k]||wNow(m)<m[3])return '';w.got[k]=1;stats.pt+=m[4][1];addDust(m[4][0]);saveStats();return `🌟 ${m[1]} 達成！ +${m[4][1]}pt・星屑${m[4][0]}`}
// ── ルーレット ──
const PRIZE=[['100pt','💰',30,()=>stats.pt+=100,'#2b6cff'],['300pt','💰',20,()=>stats.pt+=300,'#0ea5e9'],['1000pt','💎',8,()=>stats.pt+=1000,'#7c5cff'],['しるし10','⭐',14,()=>stats.stars=(stats.stars||0)+10,'#f59e0b'],['しるし40','🌟',6,()=>stats.stars=(stats.stars||0)+40,'#f97316'],['星屑15','✨',10,()=>{B().dust=(B().dust||0)+15},'#14b8a6'],['特訓チケット','🎫',7,()=>{B().tt=(B().tt||0)+1},'#22c55e'],['SR確定','🎴',3,()=>giveTicket('SR'),'#d946ef'],['SSR確定','🌈',1.5,()=>giveTicket('SSR'),'#ec4899'],['大お守り','🍀',.5,()=>stats.charmB=(stats.charmB||0)+1,'#ef4444']];
const SPIN_COST=10;
const freeLeft=()=>{const b=B();if(b.sd!==dayKey()){b.sd=dayKey();b.sf=0}return (theme()===2?2:1)-(b.sf||0)};
function pickPrize(){let x=Math.random()*PRIZE.reduce((a,p)=>a+p[2],0);for(let i=0;i<PRIZE.length;i++){if(x<PRIZE[i][2])return i;x-=PRIZE[i][2]}return 0}
// ── 称号 ──
const kinds_=()=>Object.keys(own).filter(i=>own[i]>0&&C[i]&&+i!==RUKIL).length,pct_=()=>kinds_()/(C.length-1);
const TITLES=[['見習い召喚士','はじめから','🌱',()=>true],['星屑ひろい','流れ星を30個つかまえる','🌠',()=>bc('star')>=30],['パックの虜','カードを500枚引く','🎴',()=>stats.packs>=500],['千の召喚','カードを1000枚引く','🔮',()=>stats.packs>=1000],['一万の召喚','カードを10000枚引く','🌌',()=>stats.packs>=10000],['図鑑ハンター','図鑑 25%','📖',()=>pct_()>=.25],['図鑑博士','図鑑 50%','📚',()=>pct_()>=.5],['図鑑マスター','図鑑 90%','🏛️',()=>pct_()>=.9],['特訓の鬼','特訓を100回','💪',()=>bc('train')>=100],['修行僧','特訓を500回','🥋',()=>bc('train')>=500],['勝負師','バトルで50勝','⚔️',()=>wins()>=50],['無敗の覇者','バトルで300勝','👑',()=>wins()>=300],['ルーレット王','ルーレットを50回','🎡',()=>bc('spin')>=50],['週間チャンピオン','週替わりイベントを全部達成','🏆',()=>bc('weeks')>=1||(wk().all)],['キラキラ使い','キラカードを50種','✨',()=>Object.keys(stats.kira||{}).length>=50]];
const TCOL=['#9aa0b5','#38bdf8','#4cb3ff','#a78bfa','#f472b6','#34d399','#fbbf24','#fb7185','#f97316','#ef4444','#60a5fa','#facc15','#e879f9','#fcd34d','#22d3ee'];
function claimTitle(k){const b=B(),t=TITLES[k];if(!t||b.tg[k]||!t[3]())return '';b.tg[k]=1;stats.pt+=100;saveStats();return `👑 称号「${t[0]}」を手に入れた！ +100pt`}
// ── 力の補正（特訓・図鑑・今週の主役）──
if(typeof cpow==='function'){const _cp=cpow;cpow=function(i){const base=_cp(i);if(!(base>0))return base;let v=base+tBonus(i),pct=colBonus();if(i===starCard())pct+=theme()===3?.5:.25;return Math.round(v*(1+pct))}}
// ── 開封で星屑 ──
if(typeof countPack==='function'){const _cpk=countPack;countPack=function(){const r=_cpk.apply(this,arguments);try{let d=0;for(const i of got)d+=DUST[C[i][2]]||0;if(d){d=addDust(d);note(`✨ 星屑 +${d}`)}}catch{}return r}}
// ── 提供割合ページにルーレットの確率 ──
if(typeof rates==='function'){const _rt=rates;rates=function(){_rt.apply(this,arguments);try{const sum=PRIZE.reduce((a,p)=>a+p[2],0);$('table').insertAdjacentHTML('beforeend','<small><b>🎡 星屑ルーレット（1回'+SPIN_COST+'星屑・毎日無料1回）</b></small><table><tr><th>景品</th><th>確率</th></tr>'+PRIZE.map(p=>`<tr><td>${p[1]} ${p[0]}</td><td>${+(p[2]/sum*100).toFixed(2)}%</td></tr>`).join('')+'</table><small>特訓：カードごとに、ptまたは特訓チケットで力が上がります（ふつうの合成とは別・上限あり）。図鑑の達成率10%ごとに全カードの力+1%（最大+10%）。</small>')}catch{}}}
// ── 通知・演出 ──
function note(t){const d=document.createElement('div');d.className='bignote';d.textContent=t;document.body.append(d);setTimeout(()=>d.remove(),2200)}
function burst(x,y,n=12,col){for(let k=0;k<n;k++){const s=document.createElement('i');s.className='bspark';const a=Math.PI*2*k/n+Math.random()*.4,d=40+Math.random()*50;s.style.left=x+'px';s.style.top=y+'px';s.style.setProperty('--dx',Math.cos(a)*d+'px');s.style.setProperty('--dy',Math.sin(a)*d+'px');if(col)s.style.background=col;document.body.append(s);setTimeout(()=>s.remove(),750)}}
function floatTxt(x,y,t){const f=document.createElement('div');f.className='bfloat';f.textContent=t;f.style.left=x+'px';f.style.top=y+'px';document.body.append(f);setTimeout(()=>f.remove(),1150)}
// ── 流れ星 ──
let layer=null;
const onGacha=()=>{const h=document.getElementById('hubbtn');return h&&h.offsetParent!==null&&!document.getElementById('detail')&&!document.documentElement.classList.contains('locked')};
function spawnStar(){if(!layer){layer=document.createElement('div');layer.id='biglayer';document.body.append(layer)}
 const s=document.createElement('button');s.type='button';s.className='bigstar';s.innerHTML='<i class="tail"></i><i class="core">✦</i>';s.style.left=(25+Math.random()*68)+'vw';s.style.animationDuration=(4.2+Math.random()*2)+'s';
 s.onclick=e=>{e.stopPropagation();if(s.dataset.d)return;s.dataset.d=1;const r=s.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,q=Math.random(),n=q<.7?1:q<.95?2:3;const g=addDust(n);bcount('star');let ex='';if(Math.random()<.03){stats.pt+=50;ex=' +50pt'}saveStats();burst(x,y,n>1?16:10);floatTxt(x,y,`✨+${g}${ex}`);try{se('heal',1.1)}catch{}s.remove()};
 s.addEventListener('animationend',()=>s.remove());layer.append(s)}
function starLoop(){setTimeout(()=>{if(onGacha()&&document.visibilityState==='visible')spawnStar();starLoop()},20000+Math.random()*30000)}
// ── 画面 ──
let tab='spin',trRank='SR',spinning=false,more=false,wrot=0;
const TABS=[['spin','🎡','ルーレット'],['train','💪','特訓'],['col','📚','収集'],['wk','🌟','今週'],['ti','👑','称号']];
const colAny=()=>RK.some(r=>[0,1,2,3].some(k=>!B().col[colKey(r,k)]&&colOk(r,k)));
const wkAny=()=>{const w=wk();return WM.some(m=>!w.got[m[0]]&&wNow(m)>=m[3])||(!w.all&&WM.every(m=>w.got[m[0]]))};
const tiAny=()=>TITLES.some((t,k)=>!B().tg[k]&&t[3]());
const dots=()=>({spin:freeLeft()>0?1:0,train:0,col:colAny()?1:0,wk:wkAny()?1:0,ti:tiAny()?1:0});
const claimable=()=>{let n=0;const b=B(),w=wk();for(const r of RK)for(let k=0;k<4;k++)if(!b.col[colKey(r,k)]&&colOk(r,k))n++;for(const m of WM)if(!w.got[m[0]]&&wNow(m)>=m[3])n++;if(!w.all&&WM.every(m=>w.got[m[0]]))n++;if(freeLeft()>0)n++;TITLES.forEach((t,k)=>{if(!b.tg[k]&&t[3]())n++});return n};
const pic=i=>`<div class="pic">${IMG[C[i][1]]?`<img src="${IMG[C[i][1]]}" alt="" loading="lazy">`:'👤'}<i>${C[i][2]}</i></div>`;
function wheelSvg(){const N=PRIZE.length,seg=360/N;let g='<defs><radialGradient id="bgl" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset=".6" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient><linearGradient id="brim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff2b0"/><stop offset=".5" stop-color="#d4a017"/><stop offset="1" stop-color="#7a5200"/></linearGradient></defs>';
 g+='<circle r="121" fill="url(#brim)"/><circle r="113" fill="#1a0f3a"/>';
 let leds='';for(let k=0;k<24;k++){const a=k*15*Math.PI/180;leds+=`<circle class="led" cx="${(Math.cos(a)*117).toFixed(1)}" cy="${(Math.sin(a)*117).toFixed(1)}" r="2.6" fill="${k%2?'#fff6c0':'#ff9d00'}"/>`}
 g+=leds+`<g id="brot" transform="rotate(${wrot})">`;
 PRIZE.forEach((p,i)=>{const a0=i*seg-90-seg/2,a1=a0+seg,rad=Math.PI/180,x0=Math.cos(a0*rad)*108,y0=Math.sin(a0*rad)*108,x1=Math.cos(a1*rad)*108,y1=Math.sin(a1*rad)*108,am=(a0+seg/2)*rad;
  g+=`<path d="M0 0L${x0.toFixed(1)} ${y0.toFixed(1)}A108 108 0 0 1 ${x1.toFixed(1)} ${y1.toFixed(1)}Z" fill="${p[4]}" stroke="#ffffff66" stroke-width="1.2"/><path d="M0 0L${x0.toFixed(1)} ${y0.toFixed(1)}A108 108 0 0 1 ${x1.toFixed(1)} ${y1.toFixed(1)}Z" fill="url(#bgl)"/>`;
  const rot=i*seg;g+=`<g transform="rotate(${rot})"><text x="0" y="-78" text-anchor="middle" font-size="21">${p[1]}</text><text x="0" y="-60" text-anchor="middle" font-size="8.2" font-weight="900" fill="#fff" stroke="#0007" stroke-width=".6" paint-order="stroke">${p[0]==='特訓チケット'?'特訓券':p[0]}</text></g>`});
 g+='</g><circle r="19" fill="url(#brim)" stroke="#fff6" stroke-width="2"/><circle r="13" fill="#2a1066"/><text y="5" text-anchor="middle" font-size="14" fill="#ffe27a">★</text>';
 g+='<path d="M-9 -128 L9 -128 L0 -106 Z" fill="#ff3b5c" stroke="#fff" stroke-width="2" style="filter:drop-shadow(0 2px 4px #000)"/>';
 return `<svg viewBox="-128 -130 256 260">${g}</svg>`}
function open_(msg=''){const keep=document.querySelector('#detail .bx')?document.getElementById('detail').scrollTop:0;document.getElementById('detail')?.remove();
 const o=document.createElement('div');o.id='detail';o.className='bigov';const b=B();let body='';
 if(tab==='spin'){const fl=freeLeft(),can=fl>0||dust()>=SPIN_COST,sum=PRIZE.reduce((a,p)=>a+p[2],0);
  body=`<div class="bwheel" id="bwh">${wheelSvg()}</div>
  <button class="bbtn bspinbtn" data-k="spin"${can&&!spinning?'':' disabled'}>${fl>0?`🎡 無料でまわす（残り${fl}）`:`✨ 星屑${SPIN_COST}でまわす`}</button>
  <p class="bnote">毎日1回無料／星屑は 🌠流れ星・開封・ミッションで集まります</p>
  <div class="bsec">景品一覧</div><div class="bprize">${PRIZE.map(p=>`<div style="border-color:${p[4]}88"><i>${p[1]}</i>${p[0]}<em>${+(p[2]/sum*100).toFixed(1)}%</em></div>`).join('')}</div>`}
 else if(tab==='train'){const all=Object.keys(own).map(Number).filter(i=>C[i]&&own[i]>0&&C[i][2]===trRank&&C[i][3]>0).sort((a,c)=>cpow(c)-cpow(a)),show=more?all:all.slice(0,30),totB=all.reduce((a,i)=>a+tBonus(i),0),totL=all.reduce((a,i)=>a+tLv(i),0),nt=all.filter(canTrain).length;
  body=`<div class="bsum"><div><b>${b.tt||0}</b>🎫 特訓チケット</div><div><b>${totL}</b>${trRank} 特訓Lv合計</div><div><b>+${totB}</b>${trRank} 力ボーナス</div></div>${theme()===1?'<p class="bmsg">💪 今週は特訓30%OFF！</p>':''}
  <div class="brk" style="--c:${rc(trRank)}">${RK.map(r=>`<button style="--c:${rc(r)}" class="${r===trRank?'on':''}" data-r="${r}">${r}</button>`).join('')}</div>
  ${nt?`<button class="bbtn pu sm wide" data-k="bulk">${bulkArm===trRank?'もう一度おして実行（'+trRank+'をptの許すかぎり特訓）':'🔥 '+trRank+'をまとめて特訓'}</button>`:''}
  ${show.map(i=>{const l=tLv(i),mx=tMax(i),full=l>=mx,c=rc(C[i][2]),per=TPER[C[i][2]]||1;return `<div class="btr${flashId===i?' flash':''}" style="--c:${c}">${pic(i)}<div class="mid"><div class="nm"><span>${C[i][0]}</span><em>Lv.${l}/${mx}</em></div><div class="pw">力 <b>${cpow(i)}</b>${full?' <s>MAX</s>':` → <b>${cpow(i)+per}</b>`}　<s>特訓+${tBonus(i)}</s></div><div class="pips">${Array.from({length:mx},(_,k)=>`<i class="${k<l?'on':''}"></i>`).join('')}</div></div><div class="acts">${full?'<button class="bbtn" disabled>MAX</button>':`<button class="bbtn" data-k="t:${i}"${stats.pt<tCost(i)?' disabled':''}>特訓<small>${tCost(i)}pt</small></button>${b.tt>0?`<button class="bbtn pu" data-k="k:${i}">🎫<small>チケット</small></button>`:''}`}</div></div>`}).join('')||'<p class="bnote">このレア度のカードを持っていません</p>'}
  ${!more&&all.length>30?`<button class="bbtn sm wide" data-k="more" style="margin-top:8px">ぜんぶ見る（${all.length}枚）</button>`:''}`}
 else if(tab==='col'){const kinds=kinds_(),tot=C.length-1,pc=kinds/tot,cl=colAny();
  body=`<div class="bbonus"><div class="pct">+${Math.round(colBonus()*100)}%<small>全カードの力</small></div><div class="bbar"><p>図鑑 <b>${kinds}</b>/${tot}（${Math.floor(pc*100)}%）<br>10%ごとに+1%・最大+10%</p><div class="bar2"><i style="width:${pc*100}%"></i></div></div></div>
  ${cl?'<button class="bbtn wide" data-k="call" style="margin-top:10px">🎁 受け取れる報酬をまとめて受け取る</button>':''}
  <div class="bsec">レア度ごとの達成報酬</div><div class="bgrid">${RK.map(r=>{const t=ALLR(r),h=HAVER(r),c=rc(r),f=t?h/t:0,L=2*Math.PI*36;return `<div class="bcol" style="--c:${c}"><div class="ring"><svg viewBox="0 0 90 90"><circle cx="45" cy="45" r="36" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="8"/><circle cx="45" cy="45" r="36" fill="none" stroke="${c}" stroke-width="8" stroke-linecap="round" stroke-dasharray="${(L*f).toFixed(1)} ${L.toFixed(1)}" style="filter:drop-shadow(0 0 5px ${c})"/></svg><div><b>${h}/${t}</b><small>${Math.floor(f*100)}%</small></div></div><h5>${r}</h5><div class="ms">${STEPS.map((s,k)=>{const dn=b.col[colKey(r,k)],ok=!dn&&colOk(r,k);return `<button class="${dn?'dn':ok?'ok':''}" data-k="c:${r}:${k}"${ok?'':' disabled'}>${dn?'✔':s*100+'%'}</button>`}).join('')}</div></div>`}).join('')}</div>
  <p class="bnote">100%達成では 特訓チケット、75%以上では しるしも もらえます。<br>${RK.map(r=>`${r}:${colRew(r,3).pt}pt`).join('　')}（100%時）</p>`}
 else if(tab==='wk'){const w=wk(),sc=starCard(),th=THEMES[theme()],left=Math.max(1,Math.ceil(((weekIdx()+1)*7-3)-nowMs()/864e5));
  body=`<div class="bthm" style="--g1:${th[2]};--g2:${th[3]}"><small>あと約${left}日</small><h3>${th[0]}</h3><p>${th[1]}</p></div>
  <div class="bsec">今週の主役カード</div>${sc>=0?`<div class="bhero" style="--c:${rc(C[sc][2])}"><i class="rb">PICK UP</i><div class="art">${IMG[C[sc][1]]?`<img src="${IMG[C[sc][1]]}" alt="">`:''}</div><div class="hbody"><b>${C[sc][0]}</b>　<small style="color:${rc(C[sc][2])};font-weight:900">${C[sc][2]}</small><br><span class="pb">力 +${theme()===3?50:25}%</span><p>${own[sc]?'✔ 所持中なので効果がついています':'持っていると力がアップ。図鑑で探そう'}</p></div></div>`:''}
  <div class="bsec">今週のミッション</div>${WM.map(m=>{const v=wNow(m),dn=w.got[m[0]],ok=!dn&&v>=m[3];return `<div class="bms${ok?' ok':''}${dn?' dn':''}"><div class="tx"><b>${m[1]}</b><small>${v}/${m[3]}　報酬 ${m[4][1]}pt・星屑${m[4][0]}</small><div class="bar2"><i style="width:${v/m[3]*100}%"></i></div></div><button class="bbtn sm" data-k="w:${m[0]}"${ok?'':' disabled'}>${dn?'✔':'受取'}</button></div>`}).join('')}
  <div class="bms${!w.all&&WM.every(m=>w.got[m[0]])?' ok':''}${w.all?' dn':''}"><div class="tx"><b>🎁 全部達成ボーナス</b><small>SSR以上確定チケット・特訓チケット3・星屑30</small></div><button class="bbtn sm" data-k="w:all"${(!w.all&&WM.every(m=>w.got[m[0]]))?'':' disabled'}>${w.all?'✔':'受取'}</button></div>`}
 else{const cur=b.title??0;body=`<div class="bhdr-title"><small>いまの称号</small><b>👑 ${TITLES[cur]?.[0]||'見習い召喚士'}</b><small>初めて手に入れた時に100pt</small></div><div class="bgrid">${TITLES.map((t,k)=>{const ok=t[3](),got=b.tg[k];return `<div class="btt${got?' got':''}${!got&&ok?' ok':''}${cur===k&&got?' cur':''}" style="--c:${TCOL[k]}"><div class="ic">${t[2]}</div><b>${t[0]}</b><small>${t[1]}</small>${got?(cur===k?'':`<button class="bbtn sm" data-k="g:${k}">装備する</button>`):ok?`<button class="bbtn sm" data-k="g:${k}">受け取る</button>`:''}</div>`}).join('')}</div>`}
 const D=dots();
 o.innerHTML=`<div class="bx"><div class="bhead"><h2>召喚録 II<small>STARFALL NIGHT</small></h2><button class="bclose" type="button" data-k="close">✕</button></div>
  <div class="bchips"><div class="bchip t">✨ 星屑 <b>${dust()}</b></div><div class="bchip">💰 <b>${stats.pt}</b>pt</div><div class="bchip">👑 ${TITLES[b.title??0]?.[0]||'見習い召喚士'}</div></div>
  <div class="btabs">${TABS.map(([k,ic,t])=>`<button type="button" class="btab${k===tab?' on':''}" data-t="${k}">${ic}<small>${t}</small>${D[k]?`<span class="dot">!</span>`:''}</button>`).join('')}</div>${msg?`<p class="bmsg">${msg}</p>`:''}${body}</div>`;
 o.onclick=ev=>{if(spinning)return;const bt0=ev.target.closest('[data-k]');
  if(ev.target===o||(bt0&&bt0.dataset.k==='close')){o.remove();refreshBtn();return showModes()}
  const t=ev.target.closest('[data-t]');if(t){tab=t.dataset.t;more=false;bulkArm='';return open_()}const r=ev.target.closest('[data-r]');if(r){trRank=r.dataset.r;more=false;bulkArm='';return open_()}
  if(!bt0||bt0.disabled)return;const k=bt0.dataset.k;let m='';
  if(k==='more'){more=true;return open_()}
  if(k==='spin')return spin(o);
  if(k==='bulk'){if(bulkArm!==trRank){bulkArm=trRank;return open_()}bulkArm='';m=bulkTrain(trRank)}
  else if(k==='call')m=claimAllCol();
  else if(k[0]==='t')m=doTrain(+k.slice(2));else if(k[0]==='k')m=doTrain(+k.slice(2),true);
  else if(k[0]==='c'){const[,r,kk]=k.split(':');m=claimCol(r,+kk)}
  else if(k[0]==='w')m=claimWk(k.slice(2));
  else if(k[0]==='g'){const n=+k.slice(2);if(!B().tg[n])m=claimTitle(n);else{B().title=n;saveStats();m='👑 称号を「'+TITLES[n][0]+'」にしました'}}
  if(!m)return;if(/足りません|ありません/.test(m)){return open_(m)}try{se('heal',1.2)}catch{}saveStats();showModes();open_(m);flashId=-1};
 document.body.append(o);o.scrollTop=keep;refreshBtn()}
function resultCard(i){const p=PRIZE[i],w=p[2],tier=w<2?['LEGENDARY','#ffd23d']:w<9?['RARE','#d946ef']:['GET!','#7ad9ff'];
 const r=document.createElement('div');r.className='bres';r.style.setProperty('--c',tier[1]);r.innerHTML=`<i class="rays"></i><div class="card"><small>${tier[0]}</small><div class="ic">${p[1]}</div><b>${p[0]}</b><p>タップで閉じる</p></div>`;
 const cf=['✨','⭐','🌟','💫','🎉'];for(let k=0;k<(w<9?36:18);k++){const c=document.createElement('span');c.className='bconf';c.textContent=cf[k%5];c.style.left=Math.random()*100+'vw';c.style.setProperty('--dx',(Math.random()*80-40)+'vw');c.style.setProperty('--r',(Math.random()*720-360)+'deg');c.style.animationDuration=(1.8+Math.random()*1.8)+'s';c.style.animationDelay=Math.random()*.6+'s';r.append(c)}
 r.onclick=()=>r.remove();document.body.append(r);try{se(w<9?'kira':'win',1.2)}catch{}}
function spin(o){if(spinning)return;const b=B();const free=freeLeft()>0;if(!free){if(dust()<SPIN_COST)return;b.dust-=SPIN_COST}else b.sf=(b.sf||0)+1;
 const i=pickPrize(),rot=document.getElementById('brot'),wh=document.getElementById('bwh');spinning=true;o.querySelectorAll('button').forEach(x=>x.disabled=true);wh.classList.add('go');
 const seg=360/PRIZE.length,cur=wrot%360,target=360*7-i*seg-cur+(Math.random()*seg*.6-seg*.3);
 const from=wrot,dur=4400,t0=performance.now(),ease=t=>1-Math.pow(1-t,4);const tick=now=>{const t=Math.min(1,(now-t0)/dur);rot.setAttribute('transform',`rotate(${from+target*ease(t)})`);if(t<1)requestAnimationFrame(tick)};requestAnimationFrame(tick);wrot=(from+target)%360;
 bcount('spin');saveStats();try{se('slotspin',1)}catch{}
 setTimeout(()=>{try{se('slotstop',1.1)}catch{}},4100);
 setTimeout(()=>{spinning=false;PRIZE[i][3]();saveStats();showModes();open_();resultCard(i)},4650)}
// ── 入口のボタン ──
function refreshBtn(){const bt=document.getElementById('bigbtn');if(!bt)return;const n=claimable();bt.innerHTML='🌌 召喚録II　星降りの夜'+(n?`<em>${n}</em>`:'')}
function mount(){if(document.getElementById('bigbtn'))return true;const h=document.getElementById('hubbtn');if(!h)return false;const bt=document.createElement('button');bt.id='bigbtn';bt.className='mode';bt.type='button';bt.onclick=()=>{if(typeof ripping!=='undefined'&&ripping||typeof p!=='undefined'&&p>0)return;try{se('bsel',1.4)}catch{}tab='spin';open_()};h.after(bt);refreshBtn();return true}
setInterval(()=>{mount()},700);setInterval(refreshBtn,5000);starLoop();
window.BIG={open:open_,state:B,addDust,spawnStar,claimable,tLv,tBonus,colBonus,starCard,PRIZE,spin,resultCard};
})();
