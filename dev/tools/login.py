p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("const saveOwn=()=>{try{","const saveOwn=()=>{if(window.CLOUD_FREEZE)return;try{")
rep("const saveStats=()=>{try{","const saveStats=()=>{if(window.CLOUD_FREEZE)return;try{")
rep("let own={},lv={},used={},aw={};","// 起動した時点の保存内容（クラウドと比べる用）\nconst BOOT_RAW=(()=>{try{return[localStorage.getItem('hoshi2'),localStorage.getItem('hoshi2stats')]}catch{return[null,null]}})();\nlet own={},lv={},used={},aw={};")
rep("if(r.ok){const j=await r.json();return keep(j.id_token,j.refresh_token,j.user_id,j.expires_in)}if(r.status>=500)throw new Error('auth '+r.status)}",
    "if(r.ok){const j=await r.json();return keep(j.id_token,j.refresh_token,j.user_id,j.expires_in)}if(r.status>=500||r.status===429)throw new Error('auth '+r.status);\n  if(net.me.acc){forget();throw new Error('relogin')}}// ログイン中のアカウントは、勝手に別の匿名アカウントに切り替えない")
i=s.index("// 指定した場所を見張る（変化が届くたびに全体を渡す）")
# setTab などの画面側がそろってから読み込む
js=open('login.js',encoding='utf-8').read()
k=s.index("function setTab(t){");s=s[:k]+js+s[k:]
rep("function showSettings(){const o=opt(),box=document.getElementById('settings');if(!box)return;","function showSettings(){const o=opt(),box=document.getElementById('settings');if(!box)return;\n accRender();")
css="""#settings #account{margin:0 0 14px;padding:12px;border:1px solid #7c5cff;border-radius:14px;background:#ffffff0d;display:flex;flex-direction:column;gap:8px;text-align:center}#account p{margin:0;font-size:.85rem;overflow-wrap:anywhere}#account small{font-size:.7rem;opacity:.85;line-height:1.5}#account input{font-size:16px;padding:10px;border-radius:10px;border:1px solid #8f86d8;background:#0d0b24;color:#fff;width:100%;box-sizing:border-box}#account .arow{display:flex;gap:8px}#account .arow button{flex:1}#account .amsg{color:#ffe259;min-height:1em;opacity:1}#account .amsg:empty{display:none}#account .agoogle{display:flex;justify-content:center;min-height:20px}#account .adel{font-size:.72rem;opacity:.7}
#cloudask{position:fixed;inset:0;z-index:2000;background:#05041299;display:flex;align-items:center;justify-content:center;padding:16px}#cloudask>div{width:100%;max-width:340px;max-height:100%;overflow:auto;background:#1b1646;border:2px solid #7c5cff;border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:10px;color:#fff;text-align:center}#cloudask h3{margin:0;font-size:1rem}#cloudask p{margin:0;padding:8px;border-radius:10px;background:#ffffff12;display:flex;flex-direction:column;font-size:.85rem}#cloudask small{font-size:.7rem;opacity:.8}#cloudask .cmsg{color:#ffe259}
"""
k=s.index("</style>");s=s[:k]+css+s[k:]
open(p,'w',encoding='utf-8').write(s)
