import urllib.parse
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
# HP表示: 顔とランク、減ったぶんが遅れて消える白いバー
rep('h.innerHTML=`<div class="top"><b></b>${echip(f.e)}</div><div class="bar"><i></i></div>',
    'const [,ek,rk]=C[i];h.style.setProperty(\'--rk\',R[rk][0]);h.innerHTML=`<span class="face">${IMG[ek]?`<img src="${IMG[ek]}" alt=""${posAttr(ek)}>`:MOB}<em>${rk}</em></span><div class="top"><b></b>${echip(f.e)}</div><div class="bar"><var></var><i></i></div>')
rep("bar.style.width=p+'%';bar.className=","bar.style.width=p+'%';h.querySelector('.bar var').style.width=p+'%';bar.className=")
# コマンド: 絵文字をやめて専用アイコン
rep("bbtn('<b>⚔️ たたかう</b>',bMoves,'cmd fight'),bbtn('<b>🔄</b>こうたい',()=>bSwitch(false),'cmd swap'),bbtn('<b>🎒</b>どうぐ',bItems,'cmd item'),bbtn('<b>🏃</b>にげる',bRun,'cmd run'))",
    "bbtn('<b></b><span>たたかう<small>BATTLE</small></span>',bMoves,'cmd fight'),bbtn('<b></b>こうたい',()=>bSwitch(false),'cmd swap'),bbtn('<b></b>どうぐ',bItems,'cmd item'),bbtn('<b></b>にげる',bRun,'cmd run'))")
rep("bbtn('💥 必殺技を放つ！',","bbtn('必殺技を放つ',")
rep('`<span class="mn">${m.e?EL[m.e].i:\'⚡\'} ${m.n}</span>','`<span class="mn"><u class="gem">${m.e?EL[m.e].n:\'瞬\'}</u>${m.n}</span>')
def icon(d):
    svg=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>{d}</svg>"
    return 'url("data:image/svg+xml,'+urllib.parse.quote(svg)+'")'
I={'fight':"<path d='M3 3h4l11 11-4 4L3 7z'/><path d='M21 3h-4L6 14l4 4L21 7z'/><path d='M3.500 20.500l3.500-3.500M20.500 20.500L17 17'/>",
'swap':"<path d='M4 8h13l-3.500-3.500M20 16H7l3.500 3.500'/>",
'item':"<path d='M9.500 3h5M10.500 3v6L5.500 17.500A2.300 2.300 0 007.500 21h9a2.300 2.300 0 002-3.500L13.500 9V3M8 15h8'/>",
'run':"<path d='M14 4h5v16h-5M3 12h11M10 8l4 4-4 4'/>"}
cut='polygon(13px 0,100% 0,100% calc(100% - 13px),calc(100% - 13px) 100%,0 100%,0 13px)'
icons=''.join(f'html.ui2 #bfull .cmd.{k}>b::before{{--ic:{icon(v)}}}\n' for k,v in I.items())
css='''<style id="bgui">
/* ── バトル画面: 黒鉄と金の重厚なデザイン。すべて html.ui2 #bfull の中だけ ── */
html.ui2 #bfull{--gold:#e9c877;--gold2:#8c6a2c;--ink:#0b0c17;--serif:"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif;--cut:CUT;gap:8px;background:radial-gradient(ellipse 120% 55% at 50% 0,#252a4e,transparent 70%),linear-gradient(#0c0d19,#040408)}
html.ui2 #bfull .arena{border:1px solid var(--gold2);border-radius:4px;box-shadow:0 0 0 3px #07070d,0 0 0 4px #e9c87766,0 12px 30px #000c}
html.ui2 #bfull .arena::before{content:'';position:absolute;inset:0;z-index:1;pointer-events:none;box-shadow:inset 0 0 55px 8px #000c;background:linear-gradient(#000a,transparent 16%,transparent 84%,#000a)}
html.ui2 #bfull .arena::after{content:'';position:absolute;inset:4px;z-index:3;pointer-events:none;background:linear-gradient(var(--gold),var(--gold)) 100% 0/26px 2px,linear-gradient(var(--gold),var(--gold)) 100% 0/2px 26px,linear-gradient(var(--gold),var(--gold)) 0 100%/26px 2px,linear-gradient(var(--gold),var(--gold)) 0 100%/2px 26px;background-repeat:no-repeat}
/* HPの札 */
html.ui2 #bfull .bhp{width:min(236px,68%);min-height:66px;padding:6px 10px 7px 66px;border:0;border-radius:2px;background:linear-gradient(180deg,#1b1d33f5,#08080ff5);box-shadow:0 8px 20px #000c}
html.ui2 #bfull .bhp::before,html.ui2 #bfull .bhp::after{content:'';position:absolute;left:0;right:0;height:1.5px;background:linear-gradient(90deg,var(--gold),#fff2c6 30%,var(--gold2) 70%,transparent)}
html.ui2 #bfull .bhp::before{top:0}html.ui2 #bfull .bhp::after{bottom:0}
html.ui2 #bfull .bhp.me::before,html.ui2 #bfull .bhp.me::after{background:linear-gradient(270deg,var(--gold),#fff2c6 30%,var(--gold2) 70%,transparent)}
html.ui2 #bfull .bhp.foe{left:9px;top:9px;border-left:3px solid #e0415a}
html.ui2 #bfull .bhp.me{right:9px;bottom:9px;border-right:3px solid #3f9dff}
html.ui2 #bfull .bhp[data-i=""]{padding-left:10px;min-height:0}
html.ui2 #bfull .bhp .face{position:absolute;left:6px;top:7px;bottom:7px;width:52px;border:1.5px solid var(--gold);background:#14152a;box-shadow:0 0 10px color-mix(in srgb,var(--rk) 70%,transparent)}
html.ui2 #bfull .bhp .face :is(img,.mob){display:block;width:100%;height:100%;object-fit:cover;overflow:hidden}
html.ui2 #bfull .bhp .face em{position:absolute;left:-1px;right:-1px;bottom:-1px;font:900 .55rem/1.5 var(--serif);text-align:center;color:var(--rk);background:#000d;border-top:1px solid var(--gold2)}
html.ui2 #bfull .bhp .top b{font-family:var(--serif);font-size:.82rem;color:#fff7e0;letter-spacing:.03em;text-shadow:0 2px 3px #000}
html.ui2 #bfull .bhp .echip{font-size:.55rem;flex:none}
html.ui2 #bfull .bhp .bar{position:relative;height:10px;margin:5px 0 1px;transform:none;border-radius:0;border:1px solid var(--gold2);background:#000}
html.ui2 #bfull .bhp .bar>:is(i,var){position:absolute;left:0;top:0;bottom:0;display:block}
html.ui2 #bfull .bhp .bar>var{background:#fff1cc;transition:width .9s cubic-bezier(.6,0,.4,1) .35s}
html.ui2 #bfull .bhp .bar>i{z-index:1;background:linear-gradient(#b8ffd0,#2fd57a 45%,#0f8a52)}
html.ui2 #bfull .bhp .bar>i.low{background:linear-gradient(#fff0a8,#f5b52a 45%,#a86a08)}
html.ui2 #bfull .bhp .bar>i.red{background:linear-gradient(#ffb3a8,#f0424e 45%,#8e1024)}
html.ui2 #bfull .bhp .num{font:900 .72rem var(--serif);color:#f2e6c4;letter-spacing:.04em}
html.ui2 #bfull .bhp .balls{gap:6px;padding-left:2px}
html.ui2 #bfull .bhp s{width:7px;height:7px;border-radius:0;rotate:45deg;background:linear-gradient(135deg,#fff3c4,#d9a93a);box-shadow:none}
html.ui2 #bfull .bhp s.now{background:#fff;box-shadow:0 0 8px 2px #ffd870}
html.ui2 #bfull .bhp s.out{background:#2c2c36}
html.ui2 #bfull .bhp .gauge{height:4px;transform:none;border-radius:0;margin-top:5px}
html.ui2 #bfull .rnd{border-radius:0;padding:3px 14px 3px 10px;font:900 .66rem var(--serif);letter-spacing:.14em;color:#20160a;background:linear-gradient(90deg,#fff0bd,#d2a647);clip-path:polygon(0 0,100% 0,calc(100% - 9px) 50%,100% 100%,0 100%)}
html.ui2 #bfull .turnhint{opacity:.55}
/* 台詞の窓 */
html.ui2 #bfull .bmsg2{border-radius:2px;border:1px solid var(--gold);outline:1px solid #e9c87755;outline-offset:-5px;background:linear-gradient(180deg,#161728fa,#07070cfa);box-shadow:0 8px 20px #000a,inset 0 0 30px #31386e55;font-family:var(--serif);letter-spacing:.04em;color:#fbf4e2}
html.ui2 #bfull .bmsg2 b{color:#ffe29a}
html.ui2 #bfull .bmsg2::after{content:'◆';color:var(--gold)}
/* コマンド */
html.ui2 #bfull .cmd{--in:linear-gradient(180deg,#2a2d4a,#12131f 55%,#0a0a12);isolation:isolate;overflow:hidden;border:0;border-radius:0;clip-path:var(--cut);background:linear-gradient(160deg,#fff0c0,#a67f35 35%,#5e451a 70%,#d9b260);box-shadow:none;font-family:var(--serif);font-weight:900;letter-spacing:.08em;color:#fbf2d8;text-shadow:0 2px 3px #000}
html.ui2 #bfull .cmd::before{content:'';position:absolute;inset:1.5px;z-index:-1;clip-path:var(--cut);background:var(--in)}
html.ui2 #bfull .cmd:disabled{filter:grayscale(.85) brightness(.55)}
html.ui2 #bfull .cmd.fight{--in:radial-gradient(ellipse 70% 130% at 18% 50%,#c4283e,transparent 70%),linear-gradient(180deg,#6d1020,#2c0610 60%,#160308);display:flex;align-items:center;justify-content:center;gap:18px;font-style:normal;font-size:1.75rem;letter-spacing:.22em}
html.ui2 #bfull .cmd.fight span small{display:block;font-size:.56rem;letter-spacing:.62em;color:var(--gold);margin-top:2px}
html.ui2 #bfull .cmd.fight>b{display:flex;align-items:center;justify-content:center;width:62px;height:62px;rotate:45deg;border:1.5px solid var(--gold);background:#12040899;box-shadow:0 0 18px #ff4a5e88}
html.ui2 #bfull .cmd.fight>b::before{rotate:-45deg;width:38px;height:38px}
html.ui2 #bfull :is(.swap,.item,.run)>b{display:flex;justify-content:center;margin-bottom:3px}
html.ui2 #bfull .bpanel.main :is(.swap,.item,.run)>b::before{width:23px;height:23px}
html.ui2 #bfull .cmd:is(.fight,.swap,.item,.run)>b::before{content:'';display:block;background:linear-gradient(#fff6d6,#e2b552);-webkit-mask:var(--ic) center/contain no-repeat;mask:var(--ic) center/contain no-repeat}
html.ui2 #bfull .bpanel.yesno .run>b{display:none}
ICONS
html.ui2 #bfull .cmd.swap{--in:linear-gradient(180deg,#15503f,#082119)}
html.ui2 #bfull .cmd.item{--in:linear-gradient(180deg,#5a3d10,#241705)}
html.ui2 #bfull .cmd.run{--in:linear-gradient(180deg,#1a3466,#0a142b)}
html.ui2 #bfull .cmd.special{--in:linear-gradient(90deg,#4a0f63,#a5267a 50%,#4a0f63);font-size:1.05rem;letter-spacing:.3em}
html.ui2 #bfull .cmd.move{--in:linear-gradient(115deg,color-mix(in srgb,var(--e) 46%,#0b0b14),#12131f 62%,#0a0a12)}
html.ui2 #bfull .cmd.move .mn{display:flex;align-items:center;gap:8px;font-size:.92rem}
html.ui2 #bfull .gem{flex:none;display:flex;align-items:center;justify-content:center;width:25px;height:25px;margin:2px;text-decoration:none;font:900 .66rem var(--serif);color:#0a0a12;text-shadow:0 1px 0 #fff8;background:radial-gradient(circle at 35% 28%,#fff,var(--e) 55%,color-mix(in srgb,var(--e) 40%,#000));clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)}
html.ui2 #bfull .cmd.back{--in:linear-gradient(180deg,#22232f,#0e0e15)}
html.ui2 #bfull .cmd.row{--in:linear-gradient(180deg,#222540,#0d0e19)}
html.ui2 #bfull .bresult h2{font-family:var(--serif);filter:drop-shadow(0 0 18px #ffcf5a88)}
html.ui2 .vsx .vsm{font-family:"Hiragino Mincho ProN",serif}
html.ui2.lite #bfull .bhp .bar>var{transition:none}
</style>
'''.replace('CUT',cut).replace('ICONS\n',icons)
# はじめての人向けチュートリアル
tut='''<style id="tutcss">
#tut{position:fixed;inset:0;z-index:80;display:flex;align-items:center;justify-content:center;padding:18px;background:#04030ce6;animation:fadein .3s}
#tut .tbox{width:min(340px,100%);padding:22px 18px 16px;box-sizing:border-box;text-align:center;border:1px solid #e9c877;outline:1px solid #e9c87755;outline-offset:-6px;border-radius:6px;background:linear-gradient(180deg,#1d1b3a,#0a0a14);box-shadow:0 20px 60px #000}
#tut .tic{display:flex;align-items:center;justify-content:center;width:76px;height:76px;margin:0 auto 12px;border-radius:50%;font-size:2.4rem;background:radial-gradient(circle at 50% 35%,#6a54d8,#1b1448 70%);border:1.5px solid #e9c877;box-shadow:0 0 24px #7a5cff88}
#tut h3{margin:4px 0 10px;font-size:1.2rem;color:#ffe29a;letter-spacing:.08em}#tut p{margin:0;min-height:6.4em;font-size:.9rem;line-height:1.8}
#tut .tdots{display:flex;justify-content:center;gap:9px;margin:10px 0}#tut .tdots i{width:7px;height:7px;rotate:45deg;background:#ffffff33}#tut .tdots i.on{background:#ffd870;box-shadow:0 0 8px #ffd870}
#tut .tnav{display:flex;gap:8px}#tut .tnav button{flex:1;margin:0}#tut .tnav .tnext_{flex:1.6}#tut .tskip{margin-top:8px;background:none;color:#fff9;font-size:.76rem;text-decoration:underline}
</style>
<script>
// はじめての人向けの短い案内。初回(カードを1枚も持っていない人)に一度だけ。設定の「あそびかた」でいつでも見られる。記録は別のキー(セーブは変えない)
(()=>{const KEY='hoshi_tut',PAGES=[
['🎴','パックを開ける','パックの点線を<b>右へなぞる</b>と開きます。<br>「ボタンで開ける」でもOK。<br>まずは無料の「ほしくずパック」から！'],
['📖','集めて強くする','引いたカードは<b>図鑑</b>に並びます。<br>カードをタップすると、ダブりを使った<br><b>合成</b>で力を上げられます。'],
['⚔️','バトル','カードを<b>6種類</b>集めたら挑戦。<br>6枚の<b>コスト合計は40まで</b>。<br>相性は 炎→草→水→炎、光と闇は<br>お互いに強いです。'],
['💎','ptと引き継ぎ','開封やバトルで<b>pt</b>がたまり、<br>ショップや有料パックに使えます。<br><b>設定</b>でログインすると、<br>機種変更してもデータを引き継げます。']];
 function open(){if(document.getElementById('tut'))return;let n=0;const o=document.createElement('div');o.id='tut';o.setAttribute('role','dialog');document.body.append(o);
  const close=()=>{try{localStorage.setItem(KEY,'1')}catch{}o.remove()};
  function draw(){const [ic,t,d]=PAGES[n],end=n===PAGES.length-1;o.innerHTML=`<div class="tbox"><div class="tic">${ic}</div><h3>${t}</h3><p>${d}</p><div class="tdots">${PAGES.map((_,k)=>`<i class="${k===n?'on':''}"></i>`).join('')}</div><div class="tnav">${n?'<button type="button" class="mode tprev">戻る</button>':''}<button type="button" class="btn tnext_">${end?'はじめる！':'次へ'}</button></div><button type="button" class="tskip">${end?'閉じる':'スキップ'}</button></div>`;
   o.querySelector('.tnext_').onclick=()=>{if(end)return close();n++;draw()};const b=o.querySelector('.tprev');if(b)b.onclick=()=>{n--;draw()};o.querySelector('.tskip').onclick=close}
  draw()}
 window.showTutorial=open;
 const box=document.getElementById('settings');
 if(box){const row=document.createElement('div');row.className='vrow';row.innerHTML='<div><b>📘 あそびかた</b></div><div class="vctl"><button type="button" class="mode" id="tutbtn" style="flex:1">説明をもう一度見る</button></div>';box.querySelector('h2').after(row);row.querySelector('button').onclick=open}
 try{if(!localStorage.getItem(KEY)&&!Object.keys(own).length&&!location.hash)open()}catch{}})();
</script>
'''
i=s.rindex('</body>') if '</body>' in s else len(s)
s=s[:i]+css+tut+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- バトルGUI刷新: <style id=bgui>(html.ui2 #bfull内, 黒鉄+金)。HP札に顔(.face)と遅れて減る<var>。コマンドは自作SVGアイコン\\n- チュートリアル: #tut(4ページ)。初回(所持0かつlocalStorage hoshi_tutなし)に表示、設定の「あそびかた」から再表示\\n\\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
