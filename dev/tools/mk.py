import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
for k in ('hoshi2stats','hoshi_net','hoshi2'):
    s=s.replace("'%s'"%k,"'trial_%s'"%k)
assert "'hoshi2'" not in s
# オンラインは切る
a="const FB={key:'"; assert s.count(a)==1
s,n=re.subn(r"const FB=\{key:'[^']*',db:'[^']*'",lambda m:"const FB={key:'',db:'https://trial.invalid'",s); assert n==1
bar='''<style>#trial{position:fixed;left:0;right:0;bottom:0;z-index:99999;display:flex;gap:8px;padding:8px 10px calc(8px + env(safe-area-inset-bottom));background:#000d}
#trial button{flex:1;min-height:46px;border:0;border-radius:12px;font:900 .9rem sans-serif;color:#111}#trial small{position:absolute;top:-18px;left:0;right:0;text-align:center;color:#ffd23d;font:700 .7rem sans-serif;text-shadow:0 0 4px #000}
#trial.off{display:none}body{padding-bottom:70px}</style><div id="trial"><small>試し引き版（公開しないでください）</small><button type="button" data-n="LR" style="background:#ffd700">LRを引く</button><button type="button" data-n="SECRET" style="background:#3dffd0">シークレットを引く</button></div>
<script>(()=>{const bar=document.getElementById('trial');
bar.onclick=e=>{const b=e.target.closest('button');if(!b||ripping&&state!=='done'||state==='open')return;
 const q=C.map((c,i)=>i).filter(i=>C[i][2]===b.dataset.n),n=+(b.dataset.k||0);b.dataset.k=n+1;const i=q[n%q.length];document.getElementById('detail')?.remove();delete own[i];setTab('gacha');
 stats.pack='normal';stats.mode=1;stats.skip=false;stats.queue=[i];showSkip();build();bar.classList.add('off');$('auto').click()};
setInterval(()=>bar.classList.toggle('off',state==='open'&&!(document.querySelector('#big')?.onclick)),300)})()</script>'''
k=s.rindex('</body>') if '</body>' in s else len(s)
s=s[:k]+bar+s[k:]
s=re.sub(r'<title>[^<]*</title>','<title>試し引き版</title>',s,count=1)
open(sys.argv[2],'w',encoding='utf-8').write(s)
