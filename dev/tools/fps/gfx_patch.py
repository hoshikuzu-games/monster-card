s=open('fps.js').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a))
    s=s.replace(a,b)
rep("function result(guns,title){","""// ── 銃ガチャの演出: 補給ケースが落ちる → 色が上がる → フタが開く → 立体の銃が回りながら出る ──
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
function result(guns,title,quiet){""")
rep("const best=Math.max(...guns.map(g=>g.r));se(best>=3?'super':best>=2?'lvup':'capopen',1.2);if(best>=3)flash(GCOL[best],.6,600);",
    "const best=Math.max(...guns.map(g=>g.r));if(quiet)se('pa',1.1);else{se(best>=3?'super':best>=2?'lvup':'capopen',1.2);if(best>=3)flash(GCOL[best],.6,600)}")
rep("g.list.push(...out);upDone();lobby();result(out,n===10?'10連の結果':'銃ガチャ')}","g.list.push(...out);upDone();lobby();gachaShow(out,n===10?'10連の結果':'銃ガチャ')}")
rep("m.append(a,b1,b10,el(","const demo=gun3d({id:'demo',t:'snipe',r:4,a:[],n:''});spinGun(demo);a.prepend(demo);\n m.append(a,b1,b10,el(")
open('fps.js','w').write(s)
