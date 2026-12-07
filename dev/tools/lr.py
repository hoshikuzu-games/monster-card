import sys
p=sys.argv[1]+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("const R={N:['#9aa0b5',59.4]","const R={N:['#9aa0b5',59.35]")
rep("XR:['#ff3b5c',.1]};","XR:['#ff3b5c',.1],LR:['#ffd700',.05]};")
rep("const n=FRIEND[c[1]]?.followers;if(n!=null)c[2]=followerRank(n)}","const f=FRIEND[c[1]],n=f?.followers;if(n!=null)c[2]=f.rank||followerRank(n)}")
rep("const FRIEND={'83':{followers:4470,","const FRIEND={'83':{rank:'LR',followers:4470,")
rep("['くどしん（擬人）','83','UR',99]","['くどしん（擬人）','83','LR',99]")
rep("XR:1,SECRET:1},LVMAX=5","XR:1,LR:1,SECRET:1},LVMAX=5")
rep("XR:'#ff3b5c',SECRET:'#3dffd0'};","XR:'#ff3b5c',LR:'#ffd700',SECRET:'#3dffd0'};")
rep("XR:800,SECRET:3000},ACH_PT","XR:800,LR:1500,SECRET:3000},ACH_PT")
rep("XR:500,SECRET:3000},BUY=","XR:500,LR:900,SECRET:3000},BUY=")
rep("XR:25000},CHARM","XR:25000,LR:40000},CHARM")
rep("UR:800,XR:2500}","UR:800,XR:2500,LR:5000}")
rep("XR:.7,SECRET:.8})","XR:.7,LR:.75,SECRET:.8})")
# 昇格（XRは通らない）と音・光
rep("const steps=RANKS.slice(1,RANKS.indexOf(to)+1);","const steps=RANKS.slice(1,RANKS.indexOf(to)+1).filter(r=>r!=='XR');")
rep("function glowTo(r){const k=RANKS.indexOf(r),","function glowTo(r){const k=Math.min(4,RANKS.indexOf(r)),")
rep("dim.classList.toggle('ur',r==='UR');","dim.classList.toggle('ur',r==='UR'||r==='LR');")
rep("setProperty('--bo',r==='UR'?.4:","setProperty('--bo',r==='UR'||r==='LR'?.4:")
rep("async function reveal(r){hush();","async function reveal(r){if(r==='LR')r='UR';hush();")
rep("if(rs.includes('UR'))return se('shakin',1.6);","if(rs.includes('UR')||rs.includes('LR'))return se('shakin',1.6);")
rep("if(r==='UR')return urEntrance(d);","if(r==='UR'||r==='LR')return urEntrance(d);")
rep("dim.classList.add('lit');cardFx(d,'UR');","dim.classList.add('lit');cardFx(d,d.dataset.r);")
rep("ring(x,y,R.UR[0]);setTimeout(()=>ring(x,y,'#63f5ff'),160)","ring(x,y,R[d.dataset.r][0]);setTimeout(()=>ring(x,y,auraColors(d.dataset.r)[1]),160)")
rep("const auraColors=r=>r==='UR'?","const auraColors=r=>r==='LR'?['#ffd700','#fff6c2','#ff9d00']:r==='UR'?")
rep("if(best>2&&Math.random()<.3)shown=best-1;","if(best>2&&Math.random()<.3)shown=best-1;if(RANKS[shown]==='XR')shown--;")
# 提供割合
rep("[['XR',R.XR[1]],['UR以上',R.UR[1]+R.XR[1]],['SSR以上',R.SSR[1]+R.UR[1]+R.XR[1]],['SR以上',R.SR[1]+R.SSR[1]+R.UR[1]+R.XR[1]],",
 "[['LR',R.LR[1]],['XR以上',R.XR[1]+R.LR[1]],['UR以上',R.UR[1]+R.XR[1]+R.LR[1]],['SSR以上',R.SSR[1]+R.UR[1]+R.XR[1]+R.LR[1]],['SR以上',R.SR[1]+R.SSR[1]+R.UR[1]+R.XR[1]+R.LR[1]],")
rep("186+k*16);c.textAlign='right';c.fillStyle='#fff';c.fillText(R[r][1]+'%',153,186+k*16)","184+k*14.5);c.textAlign='right';c.fillStyle='#fff';c.fillText(R[r][1]+'%',153,184+k*14.5)")
rep("202+k*12.4);c.textAlign='right';c.fillStyle='#fff';c.fillText(R[r][1]+'%',134,202+k*12.4)","201+k*10.8);c.textAlign='right';c.fillStyle='#fff';c.fillText(R[r][1]+'%',134,201+k*10.8)")
# 見た目
x=".c[data-r=SECRET],.d3[data-r=SECRET]{"
rep(x,""".c[data-r=LR],.d3[data-r=LR]{--m1:#fffbe0;--m2:#7a4a00;--m3:#ffd700}
.c[data-r=LR]:not(.unknown){background:linear-gradient(165deg,#6b4a00,#2a1c02 55%,#100a00) padding-box,conic-gradient(from 20deg,#ffd700,#fff,#ff9d00,#7a4a00,#fff6c2,#ffd700,#fff,#ffd700) border-box;animation:urcard 2.4s ease-in-out infinite}
.rank[data-r=LR]{background:linear-gradient(100deg,#fff6c2,#ffd700,#ff9d00,#fff,#ffd700);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 0 18px #ffd700)}
"""+x)
rep("[data-r=XR],[data-r=SECRET])::before{","[data-r=XR],[data-r=LR],[data-r=SECRET])::before{")
open(p,'w',encoding='utf-8').write(s)
r=sys.argv[1]+'/README.md'; t=open(r,encoding='utf-8').read()
t=t.replace('全81種。N 59.4%','全83種（シークレット1種を含む）。N 59.35%').replace('XR 0.1%。','XR 0.1% / LR 0.05%。');open(r,'w',encoding='utf-8').write(t)
h=sys.argv[1]+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace("index82 img'83' UR 力99","index82 img'83' LR(FRIEND.rankで上書き) 力99")
t=t.replace('## 別チャットへの引き継ぎ',"## LRランク\n- XRの上。0.05%(Nを59.4→59.35%に)。通常のRANKSに含む(天井・プレミアムも対象)。昇格はR→SR→SSR→UR→LR(XRは通らない)、登場はURと同じ演出で金色、音もUR用。pt1500/交換900/購入40000/星のしるし5000。LR専用の実績とスロットの絵柄は無し\n\n## 別チャットへの引き継ぎ")
open(h,'w',encoding='utf-8').write(t)
