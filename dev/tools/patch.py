import sys
p=sys.argv[1]+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
assert '"82":' not in s
rep("const disguise=r=>r==='XR'?'N':r;","const disguise=r=>r==='XR'||r==='SECRET'?'N':r;")
rep("const isHi=r=>RANKS.indexOf(r)>=2,isTop=r=>RANKS.indexOf(r)>=3;",
"""// シークレット: RANKS(通常の抽選・提供割合・交換所など)には入れない別枠。色だけ R から引けるようにする
Object.defineProperty(R,'SECRET',{value:['#3dffd0',0]});
const SECRET_RATE=1e-7;// 0.00001%（カード1枚ごと、どのパックでも同じ）
const rankIdx=r=>r==='SECRET'?RANKS.length:RANKS.indexOf(r);
const isHi=r=>rankIdx(r)>=2,isTop=r=>rankIdx(r)>=3;""")
# キャラは末尾に追加
i=s.index('// 友達カード: キーはIMGの番号'); j=s.rindex('\n];',0,i)
head=s[:j].rstrip()
if not head.endswith(','): head+=','
s=head+"\n['ゆーでぃ','82','SECRET',110],"+s[j:]
rep("for(const c of C){const n=FRIEND[c[1]]?.followers;if(n!=null)c[2]=followerRank(n)}",
"""for(const c of C){const n=FRIEND[c[1]]?.followers;if(n!=null)c[2]=followerRank(n)}
const SECRET=C.findIndex(c=>c[2]==='SECRET'),secretRoll=()=>Math.random()<SECRET_RATE;
const bookN=()=>C.length-(own[SECRET]?0:1);// 図鑑の総数（シークレットは手に入れるまで数えない）""")
rep("XR:1},LVMAX=5","XR:1,SECRET:1},LVMAX=5")
rep("XR:'#ff3b5c'};\nlet p=0","XR:'#ff3b5c',SECRET:'#3dffd0'};\nlet p=0")
rep("function draw(){let x=","function draw(){if(secretRoll())return SECRET;let x=")
rep("const kinds=()=>Object.keys(own).length;","const kinds=()=>Object.keys(own).filter(i=>+i!==SECRET).length;")
rep("XR:800},ACH_PT","XR:800,SECRET:3000},ACH_PT")
rep("['k50','図鑑コンプリート','全キャラを集める',kinds,C.length]","['k50','図鑑コンプリート','全キャラを集める',kinds,C.length-1]")
rep("XR:500},BUY=","XR:500,SECRET:3000},BUY=")
rep("""${own[i]?`<button class="dbuy\"""","""${own[i]&&BUY[r]?`<button class="dbuy\"""")
rep("if(!own[i]||stats.pt<v)return;","if(!v||!own[i]||stats.pt<v)return;")
rep("function rackFill(ids){const q=rackS;q.rows=[];\n for(const r of DESC){","function rackFill(ids){const q=rackS;q.rows=[];\n for(const r of ['SECRET',...DESC]){")
rep("$('rackjump').replaceChildren(...DESC.filter(","$('rackjump').replaceChildren(...['SECRET',...DESC].filter(")
rep("UR:.6,XR:.7})[C[i][2]]","UR:.6,XR:.7,SECRET:.8})[C[i][2]]")
rep("const ids=C.map((c,i)=>i).sort((a,b)=>DESC.indexOf","const ids=C.map((c,i)=>i).filter(i=>i!==SECRET||own[i]).sort((a,b)=>DESC.indexOf")
rep("$('num').textContent=ids.filter(i=>own[i]).length+'/'+C.length;","$('num').textContent=ids.filter(i=>own[i]).length+'/'+ids.length;")
rep("\\n図鑑 ${Object.keys(own).length}/${C.length}","\\n図鑑 ${Object.keys(own).length}/${bookN()}")
rep("if(r==='XR')return xrEntrance(d);","if(r==='XR'||r==='SECRET')return xrEntrance(d);")
rep("ring:RANKS.indexOf(r)>=4}","ring:rankIdx(r)>=4}")
rep("const ok=RANKS.slice(RANKS.indexOf(min));","if(secretRoll()){stats.pt-=price;stats.pack='normal';stats.queue.unshift(SECRET);count('ticket');saveStats();ding();build();$('msg').textContent=min+'以上確定！ このパックを開けよう';return true}\n const ok=RANKS.slice(RANKS.indexOf(min));")
rep("function drawPack(key,min=0){const rt=","function drawPack(key,min=0){if(secretRoll())return SECRET;const rt=")
rep("const pityStep=(p_,i)=>{const k=RANKS.indexOf(C[i][2]);","const pityStep=(p_,i)=>{const k=rankIdx(C[i][2]);")
rep("else if(need&&RANKS.indexOf(C[q[k]][2])<need)","else if(need&&rankIdx(C[q[k]][2])<need)")
rep("sort((a,b)=>RANKS.indexOf(C[b][2])-RANKS.indexOf(C[a][2])||cpow(b)-cpow(a))[0]","sort((a,b)=>rankIdx(C[b][2])-rankIdx(C[a][2])||cpow(b)-cpow(a))[0]")
rep("キラカード　${kn}/${C.length}種","キラカード　${kn}/${bookN()}種")
rep("width:${kn/C.length*100}%","width:${kn/bookN()*100}%")
# 提供割合: 手に入れた後だけ表示
rep("  +table(['演出','1回の開封あたり']","  +(own[SECRET]?table(['シークレット','確率（カード1枚ごと）'],[[tag('SECRET')+' '+C[SECRET][0],'0.00001%']]):'')\n  +table(['演出','1回の開封あたり']")
# 見た目
x=".c[data-r=XR]:not(.unknown){background:"
k=s.index(x)
rep(x,""".c[data-r=SECRET],.d3[data-r=SECRET]{--m1:#eafffa;--m2:#04483c;--m3:#3dffd0}
.c[data-r=SECRET]:not(.unknown){background:linear-gradient(165deg,#0d4a42,#06201f 55%,#020b0c) padding-box,conic-gradient(from 0deg,#3dffd0,#04483c,#fff,#7a8bff,#3dffd0,#ff9ae6,#04483c,#3dffd0) border-box;animation:xrcard 2.4s ease-in-out infinite}
"""+x)
rep("[data-r=UR],[data-r=XR])::before{","[data-r=UR],[data-r=XR],[data-r=SECRET])::before{")
open(p,'w',encoding='utf-8').write(s)
