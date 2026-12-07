p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'const surv=' in s or ',surv=!on' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
rep("function startGame(on){const g=G(),","function startGame(on){const g=G(),surv=!on&&g.mode===1,")
rep("t:180,score:[0,0]","t:surv?1e9:180,score:[0,0]")
rep("goal:on?WINK:12","goal:on?WINK:surv?1e9:12")
rep("const botGun=()=>{const r=clamp(rnd(2)+g.diff,0,3);","const botGun=(bonus=0)=>{const r=clamp(rnd(2)+g.diff+bonus,0,3);")
rep("if(!on)for(let k=0;k<3;k++)mk(take(strong),1,[botGun()]);","if(!on&&!surv)for(let k=0;k<3;k++)mk(take(strong),1,[botGun()]);")
# 開始時の敵なし + ウェーブ関数
rep("  s.ents.forEach(spawn);","""  s.ents.forEach(spawn);
 if(surv)s.sv={w:0,t:2.5,pend:true};
 function waveStart(){const v=s.sv;v.w++;v.pend=false;const w=v.w,n=Math.min(2+w,8),boss=w%5===0;
  for(let k=0;k<n;k++){const e=mk(take(strong),1,[botGun(Math.floor(w/4)+(boss&&k===0?2:0))]);e.max=Math.round((90+g.diff*25+w*13)*(boss&&k===0?4:1));if(boss&&k===0){e.boss=1;e.name='👑 '+e.name}spawn(e)}
  center(`<b>WAVE ${w}</b><small>${boss?'ボス登場！':'敵 '+n+' 体'}</small>`,1800);
  if(w>1&&P.alive){P.hp=Math.min(P.max,P.hp+P.max*.3);P.gn=Math.max(P.gn||0,2);P.po=Math.max(P.po||0,2)}}""")
# 敵は復活させない・倒れたら片付ける・次のウェーブ
rep("if(!e.alive){e.fall+=dt;e.resp-=dt;if(e.resp<=0&&!s.over)spawn(e);continue}","if(!e.alive){e.fall+=dt;e.resp-=dt;if(surv&&e.team===1){if(e.fall>4)e.gone=1;continue}if(e.resp<=0&&!s.over)spawn(e);continue}")
rep("if(!s.over&&s.count<=0){s.t-=dt;if(s.t<=0){s.t=0;end()}}","""if(!s.over&&s.count<=0){s.t-=dt;if(s.t<=0){s.t=0;end()}}
   if(surv&&!s.over&&s.count<=0){const v=s.sv;if(s.ents.some(e=>e.gone))s.ents=s.ents.filter(e=>{if(e.gone){used_.delete(e.card);return false}return true});
    if(v.pend){v.t-=dt;if(v.t<=0)waveStart()}else if(!s.ents.some(e=>e.team===1&&e.alive)){v.pend=true;v.t=3.5;center(`<b>WAVE ${v.w} CLEAR!</b>`,1600);sfx('ko',.8,200)}}""")
rep("if(s.score[from.team]>=s.goal)end()}}","if(s.score[from.team]>=s.goal)end();if(surv&&v.me&&v.d>=3)end()}}")
# 終了
rep("function end(){if(on)return timeUp();if(s.over)return;","""function endSurv(){if(s.over)return;s.over=true;countKills();const v=s.sv,cl=v.pend?v.w:Math.max(0,v.w-1),best=cl>(g.sbest||0),pt=Math.round((cl*22+Math.min(150,P.k*3))*s.diff.mul);
  if(best){g.sbest=cl;g.sk=P.k}stats.pt+=pt;g.sn=(g.sn||0)+1;upDone();se(cl>=3?'win':'lose',1.1);pushSurv().catch(()=>{});
  setTimeout(()=>{if(s.dead)return;const m=q('.menu');m.classList.remove('hide');
   m.innerHTML=`<div class="end ${cl>=5?'win':''}"><h3>GAME OVER</h3><p class="sc"><b class="t0">WAVE ${cl}</b> クリア</p>${best?'<p class="get">🎉 自己ベスト更新！</p>':`<p class="fnote">自己ベスト WAVE ${g.sbest||0}</p>`}<table>${[...s.ents].filter(e=>e.team===0).sort((x,y)=>y.k-x.k).map(e=>`<tr class="t0${e.me?' me':''}"><td>${esc(e.name)}${e.me?'（あなた）':''}</td><td>${e.k}キル</td><td>${e.d}デス</td></tr>`).join('')}</table><p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度</button><button type="button" class="quit">ロビーへ</button></div>`;
   m.querySelector('.fgo').onclick=()=>{stopGame();startGame()};title();m.querySelector('.quit').onclick=()=>{stopGame();lobby()}},900)}
 function end(){if(on)return timeUp();if(surv)return endSurv();if(s.over)return;""")
# HUD
rep("const w=P.guns[P.cur],tm=Math.ceil(s.t),key=[tm,s.score,","const w=P.guns[P.cur],tm=Math.ceil(s.t),sv=s.sv,left=sv?s.ents.filter(e=>e.team===1&&e.alive).length:0,key=[tm,sv?sv.w+'/'+left+'/'+P.d:0,s.score,")
rep("q('.tm').textContent=(tm/60|0)+':'+String(tm%60).padStart(2,'0');q('.sa').textContent=s.score[0];q('.sb').textContent=s.score[1];","if(sv){q('.tm').textContent='WAVE '+sv.w;q('.sa').textContent='❤'+Math.max(0,3-P.d);q('.sb').textContent='敵'+left}else{q('.tm').textContent=(tm/60|0)+':'+String(tm%60).padStart(2,'0');q('.sa').textContent=s.score[0];q('.sb').textContent=s.score[1]}")
# ロビー
rep("seg('つよさ',DIFF,'diff'),go,","seg('モード',[{n:'3対3'},{n:'🧟サバイバル'}],'mode'),seg('つよさ',DIFF,'diff'),go,")
rep("function pGo(m,g){","function pGo(m,g){g.mode=g.mode||0;")
rep("`3対3のチーム戦・先に12回倒すか3分で決着（相手はCPU）。","g.mode===1?`🧟サバイバル：味方2人と組んで、次々に来る敵のウェーブを倒し続けよう！WAVEが進むほど敵が増えて強くなり、5の倍数のWAVEはボス登場。あなたが3回やられたら終了。ウェーブを倒すたびにHPが30%回復、グレネードとポーションも補充。<br>報酬はクリアしたWAVEの数とキル数で決まります。自己ベスト WAVE ${g.sbest||0}（${g.sk||0}キル）<br>`:`3対3のチーム戦・先に12回倒すか3分で決着（相手はCPU）。")
# ランキング
rep("async function pushRank(){","""async function pushSurv(){if(!net.me.name||!G().sbest)return;await netToken();await netReq('PUT','fpsSurv/'+net.me.uid,{name:net.me.name,wave:num(G().sbest,0,9999),kill:num(G().sk,0,99999),card:num(myCard()??0,0,999),t:{'.sv':'timestamp'}})}
async function pushRank(){""")
rep("オンライン対戦で一番乗り！')]))}catch(e){if(list.isConnected)list.innerHTML=`<p class=\"fnote\">${netError(e)}</p>`}})()}","""オンライン対戦で一番乗り！')]))}catch(e){if(list.isConnected)list.innerHTML=`<p class=\"fnote\">${netError(e)}</p>`}})()
 const sl=el('div','frank','<p class="fnote">読み込み中…</p>');m.append(el('h3','','🧟 サバイバル 最高WAVE'),sl);
 (async()=>{try{await netToken();await pushSurv().catch(()=>{});const j=await netReq('GET','fpsSurv',undefined,`&orderBy=${encodeURIComponent('"wave"')}&limitToLast=30`);if(!sl.isConnected)return;
  const top=Object.entries(j||{}).map(([uid,v])=>({uid,name:cleanName(v?.name)||'？',wave:num(v?.wave,0,9999),kill:num(v?.kill,0,99999),card:num(v?.card,0,C.length-1)})).sort((a,b)=>b.wave-a.wave||b.kill-a.kill);
  sl.replaceChildren(...(top.length?top.map((v,i)=>el('div','frow'+(v.uid===net.me.uid?' mine':''),`<b class="no">${i+1}</b><span class="fth" style="--c:${R[C[v.card][2]][0]}">${faceHtml(v.card)}</span><span class="fri"><b>${esc(v.name)}</b><small>${v.kill}キル</small></span><em>WAVE ${v.wave}</em>`)):[el('p','fnote','まだ記録がありません。サバイバルで一番乗り！')]))}catch(e){if(sl.isConnected)sl.innerHTML=`<p class="fnote">${netError(e)}</p>`}})()}""")
open(p,'w',encoding='utf-8').write(s);print('ok')
