(()=>{
// ══ ほしくずマート大型リニューアル: 会員ランク・日替わりセール・くじ10連・スタンプ・ミオの依頼 ══
const M=()=>{const m=stats.mart||={};if(m.d!==today()){m.d=today();m.sale={};m.q=null}return m};
const RANKS=[['ブロンズ',0,0,'🥉',null],['シルバー',5000,3,'🥈',()=>stats.pt+=500],['ゴールド',30000,5,'🥇',()=>{stats.pt+=3000;stats.charmB=(stats.charmB||0)+2}],
 ['プラチナ',100000,8,'💠',()=>{stats.pt+=10000;stats.charmA=(stats.charmA||0)+5}],['ダイヤ',300000,10,'💎',()=>{stats.pt+=30000;stats.kiraUp=(stats.kiraUp||0)+5}],['スター',1000000,15,'🌟',()=>stats.pt+=100000]];
const RWD=['','500pt','3000pt＋大合成お守り×2','10000pt＋覚醒お守り×5','30000pt＋キラ確率アップ券×5','100000pt'];
const rankOf=()=>{const s=cnt('spent');return RANKS.reduce((n,r,i)=>s>=r[1]?i:n,0)};
const mioTier=()=>{try{return window.mio.tier()}catch{return 0}};
const UPG={reg:['レジ増設','🖥️','割引が+2%ずつ増える',[15000,30000,60000,120000,250000]],kuji:['くじ箱の改良','📦','くじのA・B賞が出やすくなる',[20000,60000,150000]],shelf:['セール棚の拡張','🏷️','日替わりセールの品が1つずつ増える',[30000,100000]]};
const upg=k=>M().up?.[k]||0;
const disc=()=>RANKS[rankOf()][2]+mioTier()+upg('reg')*2;
const KB=KUJI.map(k=>k[1]);function applyKuji(){const L=upg('kuji'),a=KB[0]+.5*L,b=KB[1]+1*L;KUJI[0][1]=a;KUJI[1][1]=b;KUJI[5][1]=KB[5]-(a-KB[0])-(b-KB[1])}
const SALE_POOL=[['charm','🧿','合成お守り',CHARM_COST,()=>stats.charm=(stats.charm||0)+1],['charmb','🔮','大合成お守り',CHARMB_COST,()=>stats.charmB=(stats.charmB||0)+1],['charma','🎐','覚醒お守り',AWCHARM_COST,()=>stats.charmA=(stats.charmA||0)+1],['kup','🎫','キラ確率アップ券',KIRAUP_COST,()=>stats.kiraUp=(stats.kiraUp||0)+1],
 ['potion','🧪','キズぐすり',100,()=>bagAdd('potion')],['power','🔴','ちからの実',150,()=>bagAdd('power')],['revive','💫','げんきのかけら',300,()=>bagAdd('revive')]];
const bagAdd=k=>{stats.bag={...stats.bag,[k]:Math.min(BAG_MAX,(stats.bag?.[k]||0)+1)}};
const rng=s=>{let a=s>>>0||1;return()=>(a=(a*1664525+1013904223)>>>0)/4294967296};
const seedOf=s=>[...s].reduce((a,c)=>(a*31+c.charCodeAt(0))>>>0,7);
const todaySale=()=>{const r=rng(seedOf('sale'+today())),pool=[...SALE_POOL],out=[];const N=3+upg('shelf');while(out.length<N){const i=Math.floor(r()*pool.length);const p=pool.splice(i,1)[0];out.push({k:p[0],off:[30,40,50][Math.floor(r()*3)],max:1+Math.floor(r()*3)})}return out};
const sp=(base,off)=>Math.max(1,Math.ceil(base*(100-off)/100));
// ── 依頼 ──
const QP=[['talk','💬','ミオと5回ふれあう',5,()=>fav(10),'親密度+10'],['gift','🎁','差し入れを1回渡す',1,()=>{fav(12);stats.pt+=300},'親密度+12・300pt'],['spend','🛒','ptを500使う',500,()=>{fav(10);stats.pt+=250},'親密度+10・250pt'],
 ['kuji','🎟️','くじを3回引く',3,()=>{fav(10);stats.pt+=200},'親密度+10・200pt'],['sale','🏷️','日替わりセールで1個買う',1,()=>{fav(10);stats.pt+=300},'親密度+10・300pt']];
const fav=v=>{stats.fav=(stats.fav||0)+v};
const quests=()=>{const m=M();if(!m.q){const r=rng(seedOf('q'+today())),pool=[...QP],ids=[];while(ids.length<3){ids.push(pool.splice(Math.floor(r()*pool.length),1)[0][0])}m.q={ids,p:{},c:{}}}return m.q};
function qadd(k,n=1){const q=quests();q.p[k]=(q.p[k]||0)+n;saveStats()}
// ── カウント ──
const _count=count;count=function(k,n=1){_count(k,n);if(k==='spent'){const m=M();qadd('spend',n);if(n>=100){m.st=(m.st||0)+1;if(m.st>=10){m.st-=10;m.stampWin=1;const R=[()=>stats.charmB=(stats.charmB||0)+1,()=>stats.charmA=(stats.charmA||0)+1,()=>stats.kiraUp=(stats.kiraUp||0)+1,()=>stats.pt+=1000];R[Math.floor(Math.random()*R.length)]();m.stampTxt=['大合成お守り ×1','覚醒お守り ×1','キラ確率アップ券 ×1','1000pt'][0]}}saveStats()}};
const _ks=kujiShow;kujiShow=function(p,done){qadd('kuji');return _ks(p,done)};
document.addEventListener('click',e=>{if(e.target.closest('#lovepanel [data-act],#clerktap'))qadd('talk');const g=e.target.closest('[data-lg]');if(g){const b=stats.pt;setTimeout(()=>{if(stats.pt<b)qadd('gift')},120)}},true);

// ── 福袋・貯金箱・じゃんけん・募金・店の拡張 ──
const BAGS=[['小','🛍️',1000,[['合成お守り ×3',()=>stats.charm=(stats.charm||0)+3],['大合成お守り ×1',()=>stats.charmB=(stats.charmB||0)+1],['キラ確率アップ券 ×1',()=>stats.kiraUp=(stats.kiraUp||0)+1],['覚醒お守り ×1',()=>stats.charmA=(stats.charmA||0)+1],['2000pt（大当たり）',()=>stats.pt+=2000]]],
 ['中','🎁',5000,[['大合成お守り ×3',()=>stats.charmB=(stats.charmB||0)+3],['覚醒お守り ×3',()=>stats.charmA=(stats.charmA||0)+3],['キラ確率アップ券 ×3',()=>stats.kiraUp=(stats.kiraUp||0)+3],['SR以上確定パック ×2',()=>{giveTicket('SR');giveTicket('SR')}],['9000pt（大当たり）',()=>stats.pt+=9000]]],
 ['大','💎',20000,[['覚醒お守り ×10',()=>stats.charmA=(stats.charmA||0)+10],['キラ確率アップ券 ×10',()=>stats.kiraUp=(stats.kiraUp||0)+10],['SSR以上確定パック ×2',()=>{giveTicket('SSR');giveTicket('SSR')}],['UR以上確定パック ×1（大当たり）',()=>giveTicket('UR')],['40000pt（大当たり）',()=>stats.pt+=40000]]]];
const BANK_CAP=200000,RATE=1.02;
const bank=()=>{const m=M(),b=m.bank||(m.bank={b:0,d:today()});if(b.d!==today()){const p=x=>{const [y,mo,d]=x.split('-').map(Number);return Date.UTC(y,mo-1,d)/864e5},n=Math.max(0,Math.min(7,Math.round(p(today())-p(b.d))));if(b.b>0&&n>0){const o=b.b;b.b=Math.min(BANK_CAP,Math.floor(b.b*Math.pow(RATE,n)));b.gain=b.b-o}b.d=today();saveStats()}return b};
const DON=[[1000,'合成お守り ×3',()=>stats.charm=(stats.charm||0)+3],[10000,'大合成お守り ×2',()=>stats.charmB=(stats.charmB||0)+2],[50000,'覚醒お守り ×3',()=>stats.charmA=(stats.charmA||0)+3],[200000,'キラ確率アップ券 ×5',()=>stats.kiraUp=(stats.kiraUp||0)+5],[1000000,'UR以上確定パック ×1',()=>giveTicket('UR')]];
const JK=['✊','✌️','✋'];
function sections2(){const m=M(),bk=bank(),bet=m.bet||100,L=n=>n.toLocaleString('ja-JP');
 const bags=`<section id="mbag"><h4>🛍️ ほしくず福袋（中身はお楽しみ）</h4>${BAGS.map(b=>`<div class="sitem"><i>${b[1]}</i><span><b>福袋・${b[0]}</b><small>${b[3].map(x=>x[0].replace(/（.*）/,'')).slice(0,3).join('／')}…など。大当たりも！</small></span><button type="button" class="mbtn${stats.pt<b[2]?' poor':''}" data-m="bag:${b[0]}" data-price="${b[2]}">${L(b[2])}pt</button></div>`).join('')}</section>`;
 const bank_=`<section id="mbank"><h4>🏦 ミオ貯金箱（毎日2%の利息）</h4><div class="mcard"><b>${L(bk.b)}<small>pt</small></b><small>${bk.gain?`きょうの利息 +${L(bk.gain)}pt　`:''}あした +${L(Math.floor(bk.b*(RATE-1)))}pt　／　上限 ${L(BANK_CAP)}pt・預けたまま最大7日分の利息</small><div class="mrow"><button type="button" class="mbtn${stats.pt<1000?' poor':''}" data-m="bank:1000">+1,000</button><button type="button" class="mbtn${stats.pt<10000?' poor':''}" data-m="bank:10000">+10,000</button><button type="button" class="mbtn${stats.pt<1?' poor':''}" data-m="bank:all">ぜんぶ預ける</button><button type="button" class="mbtn go${bk.b?'':' poor'}" data-m="bank:out"${bk.b?'':' disabled'}>引き出す</button></div></div></section>`;
 const jk=`<section id="mjk"><h4>✊✌️✋ ミオとじゃんけん</h4><div class="mcard"><small>勝てば賭けptがそのまま増える。負けたら取られる。あいこはセーフ。${m.jkw?`　戦績 ${m.jkw||0}勝/${m.jkl||0}敗`:''}</small><div class="mrow">${[100,1000,10000].map(v=>`<button type="button" class="mbtn${bet===v?' go':''}" data-m="bet:${v}">${L(v)}pt</button>`).join('')}</div><div class="mrow">${JK.map((c,i)=>`<button type="button" class="mbtn jk${stats.pt<bet?' poor':''}" data-m="jk:${i}">${c}</button>`).join('')}</div><b class="jkres">${m.jkr||'賭けるptを選んで、手を出そう！'}</b></div></section>`;
 const dn=m.don||0,nx=DON.findIndex(d=>dn<d[0]),don=`<section id="mdon"><h4>🌠 星の募金箱（累計 ${L(dn)}pt）</h4><div class="mcard"><small>${nx<0?'すべての達成特典を受け取りました！':`次の特典：累計${L(DON[nx][0])}ptで ${DON[nx][1]}`}（募金は会員ランクの累計には入りません）</small><div class="mrow">${[100,1000,10000].map(v=>`<button type="button" class="mbtn${stats.pt<v?' poor':''}" data-m="don:${v}">${L(v)}pt</button>`).join('')}</div><small>${DON.map(d=>(dn>=d[0]?'✅':'⬜')+L(d[0])).join('　')}</small></div></section>`;
 const ups=`<section id="mup"><h4>🏪 お店の拡張（ずっと効果が続く）</h4>${Object.entries(UPG).map(([k,u])=>{const lv=upg(k),max=u[3].length,c=u[3][lv];return `<div class="sitem"><i>${u[1]}</i><span><b>${u[0]} Lv.${lv}/${max}</b><small>${u[2]}</small></span><button type="button" class="mbtn${c&&stats.pt<c?' poor':''}" data-m="up:${k}" data-price="${c||0}"${c?'':' disabled'}>${c?L(c)+'pt':'MAX'}</button></div>`}).join('')}</section>`;
 return bags+bank_+jk+don+ups}
function pop(title,big,sub,cls){const d=document.createElement('div');d.id='kujiwin';d.className=cls||'gC';d.innerHTML=`<div><small>${title}</small><b>${big}</b><span>${sub}</span></div>`;document.body.append(d);const cl=()=>{d.remove();ding();upDone();shopDraw()};d.onclick=cl;setTimeout(()=>d.isConnected&&cl(),5000);se('lvup',1.2)}
function mClick2(t,k,price,b){const m=M();
 if(t==='bet'){m.bet=+k;saveStats();return shopDraw()}
 if(t==='jk'){const bet=m.bet||100;if(stats.pt<bet){se('bsel',1.4);return}const me=+k,cp=Math.floor(Math.random()*3),r=(me-cp+3)%3;let msg;if(r===0)msg=`あいこ！ ミオも${JK[cp]}`;else if(r===1){stats.pt+=bet;m.jkw=(m.jkw||0)+1;msg=`勝ち！ ミオは${JK[cp]} → +${bet.toLocaleString('ja-JP')}pt`}else{stats.pt-=bet;m.jkl=(m.jkl||0)+1;msg=`負け……ミオは${JK[cp]} → -${bet.toLocaleString('ja-JP')}pt`}
  m.jkr=msg;saveStats();upDone();shopDraw();return note(r===0?'あいこですね。もう一回？':r===1?'わ、負けちゃいました……！':'やった、わたしの勝ちです！',r===1?'o,1,d':r===2?'s,1,k':'g')}
 if(t==='bank'){const bk=bank();if(k==='out'){if(!bk.b)return;stats.pt+=bk.b;note(`${bk.b.toLocaleString('ja-JP')}pt、お返ししますね。`,'s,0,m');bk.b=0;bk.gain=0}else{let v=k==='all'?stats.pt:+k;v=Math.min(v,stats.pt,BANK_CAP-bk.b);if(v<=0){se('bsel',1.4);return k==='all'||bk.b>=BANK_CAP?note('貯金箱がいっぱいです。','n,0,d'):undefined}stats.pt-=v;bk.b+=v;note(`${v.toLocaleString('ja-JP')}pt、お預かりします。毎日ふえますよ。`,'s,0,m')}saveStats();ding();upDone();return shopDraw()}
 if(t==='don'){const v=+k;if(stats.pt<v){se('bsel',1.4);return}stats.pt-=v;const before=m.don||0;m.don=before+v;let got='';DON.forEach(d=>{if(before<d[0]&&m.don>=d[0]){d[2]();got=d[1]}});saveStats();ding();upDone();shopDraw();return got?(note(`募金の累計が達成しました！ 特典：${got}`,'s,1,k'),pop('星の募金箱','特典GET',got,'gA')):note('ありがとうございます。きっと星にも届きます。','s,1,h')}
 twice(b,'もう一度',()=>{if(stats.pt<price)return;
  if(t==='bag'){const bg=BAGS.find(x=>x[0]===k);stats.pt-=price;count('spent',price);const r=bg[3],roll=Math.random(),it=r[roll<.28?0:roll<.52?1:roll<.76?2:roll<.94?3:4];it[1]();pop('ほしくず福袋・'+bg[0],it[0].includes('大当たり')?'大当たり！':'開封！',it[0].replace(/（.*）/,''),it[0].includes('大当たり')?'gA':'gC')}
  if(t==='up'){const u=UPG[k],lv=upg(k),c=u[3][lv];if(!c)return;stats.pt-=c;count('spent',c);M().up={...M().up,[k]:lv+1};applyKuji();saveStats();ding();upDone();shopDraw();note(`${u[0]}が Lv.${lv+1} になりました！`,'s,1,k')}})}
// ── 画面 ──
const note=(t,face)=>{try{window.mio.react(t+'|'+(face||'s,1,k'))}catch{say(t)}};
function sections(){const m=M(),ri=rankOf(),r=RANKS[ri],nx=RANKS[ri+1],sp_=cnt('spent'),d=disc(),q=quests();
 const rk=`<section id="mcard"><h4>会員カード</h4><div class="mcard"><b>${r[3]} ${r[0]}会員</b><span>${d?`全品 ${d}%OFF`:'割引なし'}<small>（ランク${r[2]}%＋ミオ${mioTier()}%・チケットとプレゼントは対象外）</small></span><i><i style="width:${nx?(sp_-r[1])/(nx[1]-r[1])*100:100}%"></i></i><small>${nx?`累計 ${sp_.toLocaleString('ja-JP')}pt ／ 次の「${nx[0]}」まで あと${(nx[1]-sp_).toLocaleString('ja-JP')}pt　ランクアップ特典：${RWD[ri+1]}`:'最高ランクです！'}</small>
 <div class="stamps">${Array.from({length:10},(_,i)=>`<em class="${i<(m.st||0)?'on':''}">★</em>`).join('')}</div><small>100pt以上のお買い物でスタンプ1つ。10個でプレゼント！</small></div></section>`;
 const sale=todaySale(),sl=`<section id="msale"><h4>🏷️ 本日のセール（毎日入れ替わり）</h4>${sale.map(s=>{const p=SALE_POOL.find(x=>x[0]===s.k),left=s.max-(m.sale[s.k]||0),price=sp(p[3],s.off),fin=Math.ceil(price*(100-d)/100);return `<div class="sitem"><i>${p[1]}</i><span><b>${p[2]}</b><small>${s.off}%OFF！ 通常${p[3]}pt ・ のこり${left}個</small></span><button type="button" class="mbtn${left>0&&stats.pt<fin?' poor':''}" data-m="sale:${s.k}" data-price="${fin}"${left>0?'':' disabled'}>${left>0?fin+'pt':'売り切れ'}</button></div>`}).join('')}</section>`;
 const done=q.ids.filter(i=>q.c[i]).length,qs=`<section id="mquest"><h4>💌 ミオの依頼（今日 ${done}/3）</h4>${q.ids.map(id=>{const x=QP.find(y=>y[0]===id),pr=Math.min(x[3],q.p[id]||0),ok=pr>=x[3],cl=q.c[id];return `<div class="sitem"><i>${x[1]}</i><span><b>${x[2]}</b><small>${pr}/${x[3]}　ごほうび：${x[5]}</small></span><button type="button" class="mbtn${ok&&!cl?' go':' poor'}" data-m="q:${id}"${ok&&!cl?'':' disabled'}>${cl?'済み':ok?'受け取る':'進行中'}</button></div>`}).join('')}<small class="snote">3つ達成で、覚醒お守り×1と親密度+20のボーナス！</small></section>`;
 return qs+sl+rk+sections2()}
const _draw=shopDraw;shopDraw=function(){_draw();const box=$('shelves');if(!box)return;const y=scrollY,w=box.querySelector('.wallet');
 // 会員ランクアップ
 const m=M(),ri=rankOf();if((m.rk||0)<ri){let t='';for(let i=(m.rk||0)+1;i<=ri;i++){RANKS[i][4]?.();t=`会員ランクが「${RANKS[i][0]}」に上がりました！ 特典：${RWD[i]}`}m.rk=ri;saveStats();upDone();setTimeout(()=>note(t,'s,1,k'),300)}
 if(m.stampWin){m.stampWin=0;saveStats();setTimeout(()=>note('スタンプがたまりました！ プレゼントをどうぞ。（大合成お守り・覚醒お守り・キラ券・1000ptのどれか）','s,1,k'),300)}
 // 割引
 const d=disc();if(d)box.querySelectorAll('.sbuy[data-price]').forEach(b=>{const k=b.dataset.k,p=+b.dataset.price;if(b.disabled||!p||k==='miocard'||/^t(SR|SSR|UR)$/.test(k)||b.dataset.disc)return;const n=Math.max(1,Math.ceil(p*(100-d)/100));b.dataset.price=n;b.dataset.disc=1;b.innerHTML=`<s style="opacity:.55;font-size:.7em">${p}</s> ${n}pt`;b.classList.toggle('poor',stats.pt<n)});
 w?.insertAdjacentHTML('afterend',sections());
 // くじ10連
 const kb=box.querySelector('.sbuy[data-k=kuji]'),ks=kb?.closest('.sitem');if(ks){const p10=Math.ceil(KUJI_COST*10*(100-d)/100);ks.insertAdjacentHTML('afterend',`<div class="sitem"><i>🎟️</i><span><b>くじ10連</b><small>10回分のお値段で11回引ける！</small></span><button type="button" class="mbtn${stats.pt<p10?' poor':''}" data-m="k10" data-price="${p10}">${p10}pt</button></div>`)}
 scrollTo(0,y)};
function kuji10(price){const res={};let best=null;for(let n=0;n<11;n++){let x=Math.random()*100,p=KUJI[KUJI.length-1];for(const q of KUJI){if(x<q[1]){p=q;break}x-=q[1]}p[3]();res[p[0]]=(res[p[0]]||0)+1;if(!best||p[0]<best[0])best=p}
 count('spent',price);qadd('kuji',10);const d=document.createElement('div');d.id='kujiwin';d.className='g'+best[0];d.innerHTML=`<div><small>レジ横くじ 10連(11回)</small><b>${best[0]}賞</b><span>${KUJI.filter(k=>res[k[0]]).map(k=>`${k[0]}賞×${res[k[0]]}`).join(' ／ ')}</span></div>`;document.body.append(d);const cl=()=>{d.remove();ding();upDone();shopDraw()};d.onclick=cl;setTimeout(()=>d.isConnected&&cl(),6000);se('lvup',1.2)}
function mClick(ev){const b=ev.target.closest('.mbtn');if(!b||b.disabled||!b.dataset.m)return;const [t,k]=b.dataset.m.split(':'),price=+b.dataset.price||0;
 if(['bet','jk','bank','don','bag','up'].includes(t)){if(['bag','up'].includes(t)&&stats.pt<price){se('bsel',1.4);return}return mClick2(t,k,price,b)}
 if(t==='q'){const q=quests(),x=QP.find(y=>y[0]===k);if(!x||q.c[k]||(q.p[k]||0)<x[3])return;q.c[k]=1;x[4]();if(q.ids.every(i=>q.c[i])){stats.charmA=(stats.charmA||0)+1;fav(20);setTimeout(()=>note('今日の依頼、ぜんぶ達成ですね！ 覚醒お守りをどうぞ。','s,1,h'),400)}else note('ありがとうございます、助かりました。','s,1');saveStats();ding();upDone();return shopDraw()}
 if(stats.pt<price){se('bsel',1.4);return}
 twice(b,'もう一度',()=>{if(stats.pt<price)return;
  if(t==='k10'){stats.pt-=price;return kuji10(price)}
  if(t==='sale'){const m=M(),s=todaySale().find(x=>x.k===k),p=SALE_POOL.find(x=>x[0]===k);if(!s||(m.sale[k]||0)>=s.max)return;stats.pt-=price;m.sale[k]=(m.sale[k]||0)+1;p[4]();count('spent',price);qadd('sale');ding();upDone();shopDraw();bow();say('お買い上げありがとうございます！ セール品、お得ですよね。')}})}
applyKuji();let wired=0;const _sb=storeBuild;storeBuild=function(){_sb();const b=$('shelves');if(b&&!b.__m){b.__m=1;b.addEventListener('click',mClick)}};
const _enter=storeEnter;storeEnter=function(n){_enter(n);if(!n&&Math.random()<.45){const s=todaySale()[0],p=SALE_POOL.find(x=>x[0]===s.k);setTimeout(()=>note(`今日のセールは「${p[2]}」が${s.off}%OFFですよ。${Math.random()<.5?'依頼もあるので、見てくださいね。':''}`,'s,0,m'),1500)}};
})();
