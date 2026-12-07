p='fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'let aFilt=' in s: print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep("const APER=6,ADEG=54;let aWall=0,aSel='';","const APER=6,ADEG=54;let aWall=0,aSel='',aFilt='all',aSort='pow',aBulk=[1,1,0,0,0],aOpen=false;\nconst gPow=g=>{const t=gunStat(g);return t.dmg*(t.pel||1)*t.rps*(1+Math.min(t.mag,40)/200)};")
rep("function pArm(m,g){const list=[BASE,...[...g.list].sort((a,b)=>b.r-a.r)],walls","""function pArm(m,g){const ord=new Map(g.list.map((x,i)=>[x,i])),srt={pow:(a,b)=>gPow(b)-gPow(a),new:(a,b)=>ord.get(b)-ord.get(a),rar:(a,b)=>b.r-a.r||gPow(b)-gPow(a)}[aSort],shown=g.list.filter(x=>aFilt==='all'||x.t===aFilt).sort(srt),list=aFilt==='all'?[BASE,...shown]:shown;
 if(!list.length)list.push(BASE);const walls""")
rep(" m.append(el('p','fnote',`${g.list.length}/${INV}丁・能力の引き直し ${REROLL}pt・銃をタップで手に取る`),view,bar,det);turn(aWall);detail()}",
""" const tb=el('div','atools'),chip=(box,t,on,fn)=>{const b=el('button',on?'on':'',t);b.type='button';b.onclick=fn;box.append(b)};
 const f1=el('div','fseg','<small>武器の種類</small>');chip(f1,'全部',aFilt==='all',()=>{aFilt='all';aWall=0;lobby()});Object.entries(TYPE).forEach(([k,t])=>{const n=g.list.filter(x=>x.t===k).length;if(n)chip(f1,`${t.n} ${n}`,aFilt===k,()=>{aFilt=k;aWall=0;lobby()})});
 const f2=el('div','fseg','<small>並び順</small>');[['pow','強い順'],['new','新しい順'],['rar','レア順']].forEach(([k,t])=>chip(f2,t,aSort===k,()=>{aSort=k;aWall=0;lobby()}));
 const cand=g.list.filter(x=>aBulk[x.r]&&(aFilt==='all'||x.t===aFilt)&&!g.eq.includes(x.id)),tot=cand.reduce((a,x)=>a+GSELL[x.r],0);
 const f3=el('div','fseg','<small>まとめて売る（装備中の銃は売れません）</small>');chip(f3,aOpen?'▲ 閉じる':'🗑 一括売却',aOpen,()=>{aOpen=!aOpen;lobby()});
 if(aOpen){GR.forEach((r,i)=>{const n=g.list.filter(x=>x.r===i&&(aFilt==='all'||x.t===aFilt)&&!g.eq.includes(x.id)).length;chip(f3,`${r} ${n}`,aBulk[i],()=>{aBulk[i]=aBulk[i]?0:1;lobby()})});
  const sb=el('button','fgo gold',`選んだ${cand.length}丁を売る<small>+${tot}pt${aFilt==='all'?'':'（表示中の種類のみ）'}</small>`);sb.type='button';sb.disabled=!cand.length;sb.style.flex='1 1 100%';
  sb.onclick=()=>twice(sb,`本当に${cand.length}丁を売る？`,()=>{const ids=new Set(cand.map(x=>x.id));g.list=g.list.filter(x=>!ids.has(x.id));for(const x of cand)if(x.d)delete arts()[x.id];saveArt();stats.pt+=tot;aSel='';ding();upDone();lobby(`${cand.length}丁を売って${tot}pt獲得`)});f3.append(sb)}
 tb.append(f1,f2,f3);
 m.append(el('p','fnote',`${g.list.length}/${INV}丁（表示 ${shown.length}丁）・能力の引き直し ${REROLL}pt・銃をタップで手に取る`),tb,view,bar,det);turn(aWall);detail()}""")
open(p,'w',encoding='utf-8').write(s)
c=open('fps_pre_world.css',encoding='utf-8').read()
c+="\n#fps .atools{margin:4px 0 8px}#fps .atools .fseg{margin:6px 0}#fps .atools .fseg button{flex:0 1 auto;padding:6px 10px;font-size:.78rem}\n"
open('fps_pre_world.css','w',encoding='utf-8').write(c)
