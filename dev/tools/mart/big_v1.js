(()=>{
// ══ 大型アップデート「召喚録II 星降りの夜」: 星屑・流れ星・ルーレット・特訓・収集報酬・週替わりイベント・称号 ══
const RK=['N','R','SR','SSR','UR','XR','LR','GR'];
const B=()=>{const b=stats.big||={};if(!b.cnt)b.cnt={};if(!b.tr)b.tr={};if(!b.col)b.col={};if(!b.tg)b.tg={};return b};
const bc=k=>B().cnt[k]||0,bcount=(k,n=1)=>{B().cnt[k]=bc(k)+n};
const nowMs=()=>Date.now();
const dayKey=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const weekIdx=()=>Math.floor((nowMs()/864e5+3)/7);
const THEMES=[['🌟 星屑2倍週間','流れ星・開封・ルーレットでもらえる星屑が2倍'],['💪 特訓30%OFF週間','特訓のptが3割引'],['🎡 ルーレットおかわり週間','ルーレットの無料が1日2回'],['👑 主役ブースト週間','今週の主役カードの力が+50%（ふだんは+25%）']];
const theme=()=>weekIdx()%4;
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
 b.tr[i]=tLv(i)+1;bcount('train');saveStats();return C[i][0]+' が 特訓Lv.'+tLv(i)+' に！ 力 +'+(TPER[C[i][2]]||1)}
// ── 収集（図鑑の達成率）──
const ALLR=r=>C.filter((c,i)=>c[2]===r&&i!==RUKIL).length,HAVER=r=>Object.keys(own).filter(i=>C[i]&&+i!==RUKIL&&C[i][2]===r&&own[i]>0).length;
const MULR={N:1,R:1.5,SR:2,SSR:3,UR:5,XR:8,LR:12,GR:20};
const STEPS=[.25,.5,.75,1];
const colRew=(r,k)=>{const m=MULR[r],f=k+1;return{pt:Math.round(100*m*f),dust:Math.ceil(4*m*f/2),tt:k===3?Math.ceil(m/2):0,stars:k>=2?Math.round(5*m):0}};
const colKey=(r,k)=>r+k;
const colOk=(r,k)=>{const t=ALLR(r);return t>0&&HAVER(r)>=Math.ceil(t*STEPS[k])};
const colBonus=()=>{const kinds=Object.keys(own).filter(i=>own[i]>0&&C[i]&&+i!==RUKIL).length,tot=C.length-1;return Math.floor(Math.min(1,kinds/tot)*10)*.01};
function claimCol(r,k){const b=B(),key=colKey(r,k);if(b.col[key]||!colOk(r,k))return '';const w=colRew(r,k);b.col[key]=1;stats.pt+=w.pt;addDust(w.dust);if(w.tt)b.tt=(b.tt||0)+w.tt;if(w.stars)stats.stars=(stats.stars||0)+w.stars;saveStats();return `${r} ${STEPS[k]*100}% 達成！ +${w.pt}pt・星屑${w.dust}${w.tt?'・特訓チケット'+w.tt:''}${w.stars?'・しるし'+w.stars:''}`}
// ── 週替わりイベント ──
const WM=[['pk','カードを60枚引く',()=>stats.packs,60,[20,300]],['win','バトルで8回勝つ',()=>wins(),8,[25,400]],['mg','合成を5回する',()=>cnt('mok')+cnt('mfail'),5,[15,250]],['tr','特訓を10回する',()=>bc('train'),10,[20,300]],['st','流れ星を15個つかまえる',()=>bc('star'),15,[15,200]],['sp','ルーレットを3回まわす',()=>bc('spin'),3,[10,200]]];
function wk(){const b=B(),k=String(weekIdx());if(!b.wk||b.wk.k!==k){if(b.wk&&b.wk.all)bcount('weeks');b.wk={k,base:Object.fromEntries(WM.map(m=>[m[0],m[2]()])),got:{},all:false};saveStats()}return b.wk}
const wNow=m=>Math.min(m[3],m[2]()-wk().base[m[0]]);
function starCard(){const pool=C.map((c,i)=>i).filter(i=>C[i][3]>0&&['SR','SSR','UR'].includes(C[i][2])&&i!==RUKIL);if(!pool.length)return -1;return pool[seed('star'+weekIdx())%pool.length]}
function claimWk(k){const w=wk();if(k==='all'){if(w.all||!WM.every(m=>w.got[m[0]]))return '';w.all=true;giveTicket('SSR');B().tt=(B().tt||0)+3;addDust(30);saveStats();return '全部達成！ SSR以上確定チケット・特訓チケット3・星屑30'}
 const m=WM.find(x=>x[0]===k);if(!m||w.got[k]||wNow(m)<m[3])return '';w.got[k]=1;stats.pt+=m[4][1];addDust(m[4][0]);saveStats();return `${m[1]} 達成！ +${m[4][1]}pt・星屑${m[4][0]}`}
// ── ルーレット ──
const PRIZE=[['100pt','💰',30,()=>stats.pt+=100],['300pt','💰',20,()=>stats.pt+=300],['1000pt','💎',8,()=>stats.pt+=1000],['しるし10','⭐',14,()=>stats.stars=(stats.stars||0)+10],['しるし40','🌟',6,()=>stats.stars=(stats.stars||0)+40],['星屑15','✨',10,()=>{B().dust=(B().dust||0)+15}],['特訓チケット','🎫',7,()=>{B().tt=(B().tt||0)+1}],['SR確定','🎴',3,()=>giveTicket('SR')],['SSR確定','🌈',1.5,()=>giveTicket('SSR')],['大お守り','🍀',.5,()=>stats.charmB=(stats.charmB||0)+1]];
const SPIN_COST=10;
const freeLeft=()=>{const b=B();if(b.sd!==dayKey()){b.sd=dayKey();b.sf=0}return (theme()===2?2:1)-(b.sf||0)};
function pickPrize(){let x=Math.random()*PRIZE.reduce((a,p)=>a+p[2],0);for(let i=0;i<PRIZE.length;i++){if(x<PRIZE[i][2])return i;x-=PRIZE[i][2]}return 0}
// ── 称号 ──
const kinds_=()=>Object.keys(own).filter(i=>own[i]>0&&C[i]&&+i!==RUKIL).length,pct_=()=>kinds_()/(C.length-1);
const TITLES=[['見習い召喚士','はじめから',()=>true],['星屑ひろい','流れ星を30個つかまえる',()=>bc('star')>=30],['パックの虜','カードを500枚引く',()=>stats.packs>=500],['千の召喚','カードを1000枚引く',()=>stats.packs>=1000],['一万の召喚','カードを10000枚引く',()=>stats.packs>=10000],['図鑑ハンター','図鑑 25%',()=>pct_()>=.25],['図鑑博士','図鑑 50%',()=>pct_()>=.5],['図鑑マスター','図鑑 90%',()=>pct_()>=.9],['特訓の鬼','特訓を100回',()=>bc('train')>=100],['修行僧','特訓を500回',()=>bc('train')>=500],['勝負師','バトルで50勝',()=>wins()>=50],['無敗の覇者','バトルで300勝',()=>wins()>=300],['ルーレット王','ルーレットを50回',()=>bc('spin')>=50],['週間チャンピオン','週替わりイベントを全部達成',()=>bc('weeks')>=1||(wk().all)],['キラキラ使い','キラカードを50種',()=>Object.keys(stats.kira||{}).length>=50]];
function claimTitle(k){const b=B(),t=TITLES[k];if(!t||b.tg[k]||!t[2]())return '';b.tg[k]=1;stats.pt+=100;saveStats();return t[0]+' を手に入れた！ +100pt'}
// ── 力の補正（特訓・図鑑・今週の主役）──
if(typeof cpow==='function'){const _cp=cpow;cpow=function(i){const base=_cp(i);if(!(base>0))return base;let v=base+tBonus(i),pct=colBonus();if(i===starCard())pct+=theme()===3?.5:.25;return Math.round(v*(1+pct))}}
// ── 開封で星屑 ──
if(typeof countPack==='function'){const _cpk=countPack;countPack=function(){const r=_cpk.apply(this,arguments);try{let d=0;for(const i of got)d+=DUST[C[i][2]]||0;if(d){d=addDust(d);note(`✨ 星屑 +${d}`)}}catch{}return r}}
// ── 提供割合ページにルーレットの確率 ──
if(typeof rates==='function'){const _rt=rates;rates=function(){_rt.apply(this,arguments);try{const sum=PRIZE.reduce((a,p)=>a+p[2],0);$('table').insertAdjacentHTML('beforeend','<small><b>🎡 星屑ルーレット（1回'+SPIN_COST+'星屑・毎日無料1回）</b></small><table><tr><th>景品</th><th>確率</th></tr>'+PRIZE.map(p=>`<tr><td>${p[1]} ${p[0]}</td><td>${+(p[2]/sum*100).toFixed(2)}%</td></tr>`).join('')+'</table><small>特訓：カードごとに、ptまたは特訓チケットで力が上がります（ふつうの合成とは別・上限あり）。図鑑の達成率10%ごとに全カードの力+1%（最大+10%）。</small>')}catch{}}}
// ── 小さな通知 ──
function note(t){const d=document.createElement('div');d.className='bignote';d.textContent=t;document.body.append(d);setTimeout(()=>d.remove(),2200)}
// ── 流れ星 ──
let layer=null;
const onGacha=()=>{const h=document.getElementById('hubbtn');return h&&h.offsetParent!==null&&!document.getElementById('detail')&&!document.documentElement.classList.contains('locked')};
function spawnStar(){if(!layer){layer=document.createElement('div');layer.id='biglayer';document.body.append(layer)}
 const s=document.createElement('button');s.type='button';s.className='bigstar';s.textContent='🌠';s.style.left=(15+Math.random()*70)+'vw';s.style.animationDuration=(4+Math.random()*2)+'s';
 s.onclick=e=>{e.stopPropagation();if(s.dataset.d)return;s.dataset.d=1;const r=Math.random(),n=r<.7?1:r<.95?2:3;const got_=addDust(n);bcount('star');let extra='';if(Math.random()<.03){stats.pt+=50;extra='　+50pt'}saveStats();s.textContent='✨';s.classList.add('pop');note(`🌠 星屑 +${got_}${extra}`);try{se('heal',1.1)}catch{}setTimeout(()=>s.remove(),500)};
 s.addEventListener('animationend',()=>s.remove());layer.append(s)}
function starLoop(){setTimeout(()=>{if(onGacha()&&document.visibilityState==='visible')spawnStar();starLoop()},20000+Math.random()*30000)}
// ── 画面 ──
let tab='spin',trRank='SR',spinning=false,more=false;
const row=(t,s,btn,k,off,bar,extra='')=>`<div class="sitem"><span><b>${t}</b><small>${s}</small>${bar!=null?`<i class="hbar"><i style="width:${Math.min(100,bar*100)}%"></i></i>`:''}</span>${extra}<button class="sbuy" data-k="${k}"${off?' disabled':''}>${btn}</button></div>`;
const claimable=()=>{let n=0;const b=B(),w=wk();for(const r of RK)for(let k=0;k<4;k++)if(!b.col[colKey(r,k)]&&colOk(r,k))n++;for(const m of WM)if(!w.got[m[0]]&&wNow(m)>=m[3])n++;if(!w.all&&WM.every(m=>w.got[m[0]]))n++;if(freeLeft()>0)n++;TITLES.forEach((t,k)=>{if(!b.tg[k]&&t[2]())n++});return n};
function open_(msg=''){const keep=document.querySelector('#detail .bigbox')?document.getElementById('detail').scrollTop:0;document.getElementById('detail')?.remove();
 const o=document.createElement('div');o.id='detail';const b=B();let body='';
 if(tab==='spin'){const fl=freeLeft(),can=fl>0||dust()>=SPIN_COST;
  body=`<div class="bigwheel"><svg viewBox="-110 -110 220 220" id="bigw"><g id="bigrot">${PRIZE.map((p,i)=>{const a0=i*36-90-18,a1=a0+36,x0=Math.cos(a0*Math.PI/180)*100,y0=Math.sin(a0*Math.PI/180)*100,x1=Math.cos(a1*Math.PI/180)*100,y1=Math.sin(a1*Math.PI/180)*100,am=(a0+18)*Math.PI/180;return `<path d="M0 0L${x0.toFixed(1)} ${y0.toFixed(1)}A100 100 0 0 1 ${x1.toFixed(1)} ${y1.toFixed(1)}Z" fill="hsl(${i*36} 70% ${i%2?28:36}%)" stroke="#fff4" stroke-width="1"/><text x="${(Math.cos(am)*68).toFixed(1)}" y="${(Math.sin(am)*68+5).toFixed(1)}" text-anchor="middle" font-size="18" transform="rotate(${i*36} ${(Math.cos(am)*68).toFixed(1)} ${(Math.sin(am)*68).toFixed(1)})">${p[1]}</text>`}).join('')}</g><circle r="14" fill="#1b1b3a" stroke="#ffd23d" stroke-width="3"/></svg><i class="bigpin">▼</i></div>
  <p class="snote" id="bigres">${msg||'ルーレットをまわして景品をゲット！'}</p>
  <button class="sbuy bigspin" data-k="spin"${can&&!spinning?'':' disabled'}>${fl>0?`無料でまわす（残り${fl}）`:`星屑${SPIN_COST}でまわす`}</button>
  <p class="snote">景品：${PRIZE.map(p=>p[1]+p[0]).join('　')}<br>くわしい確率は「提供割合」ページに載っています。</p>`}
 else if(tab==='train'){const ids=Object.keys(own).map(Number).filter(i=>C[i]&&own[i]>0&&C[i][2]===trRank&&C[i][3]>0).sort((a,c)=>cpow(c)-cpow(a));const show=more?ids:ids.slice(0,30);
  body=`<p class="snote">ptか特訓チケットで、カードの力が永久に上がります（上限あり）。🎫 特訓チケット ${b.tt||0}枚${theme()===1?'　<b style="color:#7fffd4">今週は3割引！</b>':''}</p><div class="hchips">${RK.map(r=>`<button class="mode${r===trRank?' on':''}" data-r="${r}">${r}</button>`).join('')}</div>
  ${show.map(i=>{const l=tLv(i),mx=tMax(i),full=l>=mx;return row(`${C[i][0]}　<em style="font-style:normal;color:#ffe27a">Lv.${l}/${mx}</em>`,`力 ${cpow(i)}　（特訓で +${tBonus(i)}）${full?'　<b>最大</b>':'　次 +'+(TPER[C[i][2]]||1)+' / '+tCost(i)+'pt'}`,full?'最大':'特訓','t:'+i,full||stats.pt<tCost(i),l/mx,(b.tt>0&&!full)?`<button class="sbuy tkt" data-k="k:${i}">🎫</button>`:'')}).join('')||'<p class="snote">このレア度のカードを持っていません</p>'}
  ${!more&&ids.length>30?'<button class="sbuy" data-k="more" style="width:100%;margin-top:8px">ぜんぶ見る（'+ids.length+'枚）</button>':''}`}
 else if(tab==='col'){const kinds=kinds_(),tot=C.length-1;
  body=`<h4>図鑑ボーナス</h4>${row('全カードの力 +'+Math.round(colBonus()*100)+'%',`図鑑 ${kinds}/${tot}（${Math.floor(kinds/tot*100)}%）　10%ごとに+1%・最大+10%`,'','none',true,kinds/tot)}
  ${RK.map(r=>`<h4>${r}　${HAVER(r)}/${ALLR(r)}</h4>`+STEPS.map((s,k)=>{const w=colRew(r,k),done=b.col[colKey(r,k)],ok=colOk(r,k);return row(`${r} ${s*100}% 達成`,`報酬 ${w.pt}pt・星屑${w.dust}${w.tt?'・特訓チケット'+w.tt:''}${w.stars?'・しるし'+w.stars:''}`,done?'受取済':'受け取る','c:'+r+':'+k,done||!ok,Math.min(1,ALLR(r)?HAVER(r)/Math.ceil(ALLR(r)*s):0))}).join('')).join('')}`}
 else if(tab==='wk'){const w=wk(),sc=starCard(),th=THEMES[theme()],left=Math.max(0,Math.ceil(((weekIdx()+1)*7-3)*864e5-nowMs())/864e5);
  body=`<h4>${th[0]}</h4><p class="snote">${th[1]}　（あと約${Math.ceil(left)}日）</p>
  <h4>今週の主役カード</h4>${sc>=0?`<div class="sitem">${IMG[C[sc][1]]?`<img src="${IMG[C[sc][1]]}" alt="" style="width:54px;height:54px;border-radius:10px;object-fit:cover">`:''}<span><b>${C[sc][0]}（${C[sc][2]}）</b><small>持っていれば 力 +${theme()===3?50:25}%　${own[sc]?'所持中':'未所持'}</small></span></div>`:'<p class="snote">なし</p>'}
  <h4>今週のミッション</h4>${WM.map(m=>{const v=wNow(m);return row(m[1],`${v}/${m[3]}　報酬 ${m[4][1]}pt・星屑${m[4][0]}`,w.got[m[0]]?'受取済':'受け取る','w:'+m[0],w.got[m[0]]||v<m[3],v/m[3])}).join('')}
  ${row('全部達成ボーナス','SSR以上確定チケット・特訓チケット3・星屑30',w.all?'受取済':'受け取る','w:all',w.all||!WM.every(m=>w.got[m[0]]))}`}
 else{const cur=b.title??0;body=`<p class="snote">いまの称号：<b style="color:#ffe27a">👑 ${TITLES[cur]?.[0]||'見習い召喚士'}</b>　初めて手に入れた時に100pt</p>${TITLES.map((t,k)=>{const ok=t[2](),got=b.tg[k];return row((cur===k&&got?'👑 ':'')+t[0],t[1],got?(cur===k?'装備中':'装備'):ok?'受け取る':'まだ','g:'+k,!got&&!ok)}).join('')}`}
 const unread=claimable();
 o.innerHTML=`<div class="dbox shop ghub bigbox" style="--k:#c58bff" role="dialog" aria-label="召喚録II"><p class="bighead">🌌 召喚録II　星降りの夜<small>👑 ${TITLES[b.title??0]?.[0]||'見習い召喚士'}</small></p><p class="spt">✨ 星屑 <b>${dust()}</b>　所持 ${stats.pt}pt</p><div class="htabs">${[['spin','🎡'],['train','💪'],['col','📚'],['wk','🌟'],['ti','👑']].map(([k,t])=>`<button class="mode${k===tab?' on':''}" data-t="${k}">${t}</button>`).join('')}</div>${msg&&tab!=='spin'?`<p class="snote hnote">${msg}</p>`:''}${body}<button class="dclose">閉じる</button></div>`;
 o.onclick=ev=>{if(spinning)return;if(ev.target===o||ev.target.closest('.dclose')){o.remove();refreshBtn();return showModes()}
  const t=ev.target.closest('[data-t]');if(t){tab=t.dataset.t;more=false;return open_()}const r=ev.target.closest('[data-r]');if(r){trRank=r.dataset.r;more=false;return open_()}
  const bt=ev.target.closest('.sbuy');if(!bt||bt.disabled)return;const k=bt.dataset.k;let m='';
  if(k==='more'){more=true;return open_()}
  if(k==='spin')return spin(o);
  if(k[0]==='t')m=doTrain(+k.slice(2));else if(k[0]==='k')m=doTrain(+k.slice(2),true);
  else if(k[0]==='c'){const[,r,kk]=k.split(':');m=claimCol(r,+kk)}
  else if(k[0]==='w')m=claimWk(k.slice(2));
  else if(k[0]==='g'){const n=+k.slice(2);if(!B().tg[n])m=claimTitle(n);else{B().title=n;saveStats();m='称号を「'+TITLES[n][0]+'」にしました'}}
  if(!m)return;if(/足りません|ありません/.test(m)){return open_(m)}try{se('heal',1.2)}catch{}saveStats();showModes();open_(m)};
 document.body.append(o);o.scrollTop=keep;refreshBtn()}
function spin(o){if(spinning)return;const b=B();let free=freeLeft()>0;if(!free){if(dust()<SPIN_COST)return;b.dust-=SPIN_COST}else b.sf=(b.sf||0)+1;
 const i=pickPrize(),rot=document.getElementById('bigrot'),res=document.getElementById('bigres');spinning=true;o.querySelectorAll('.sbuy,.mode').forEach(x=>x.disabled=true);
 const turn=360*6-i*36+(Math.random()*20-10);rot.style.transition='none';rot.style.transform='rotate(0deg)';void rot.getBoundingClientRect();rot.style.transition='transform 3.6s cubic-bezier(.12,.6,.1,1)';rot.style.transform=`rotate(${turn}deg)`;
 bcount('spin');saveStats();try{se('bsel',1.2)}catch{}
 setTimeout(()=>{spinning=false;PRIZE[i][3]();saveStats();showModes();try{se("heal",1.3)}catch{}open_(`🎉 ${PRIZE[i][1]} ${PRIZE[i][0]} をゲット！`)},3900)}
// ── 入口のボタン ──
function refreshBtn(){const bt=document.getElementById('bigbtn');if(!bt)return;const n=claimable();bt.innerHTML='🌌 召喚録II　星降りの夜'+(n?`<em>${n}</em>`:'')}
function mount(){if(document.getElementById('bigbtn'))return true;const h=document.getElementById('hubbtn');if(!h)return false;const bt=document.createElement('button');bt.id='bigbtn';bt.className='mode';bt.type='button';bt.onclick=()=>{if(typeof ripping!=='undefined'&&ripping||typeof p!=='undefined'&&p>0)return;try{se('bsel',1.4)}catch{}tab='spin';open_()};h.after(bt);refreshBtn();return true}
const iv=setInterval(()=>{mount()},700);setInterval(refreshBtn,5000);starLoop();
window.BIG={open:open_,state:B,addDust,spawnStar,claimable,tLv,tBonus,colBonus,starCard,PRIZE};
})();
