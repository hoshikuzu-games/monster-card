import base64,io
from PIL import Image
im=Image.open('/mnt/user-data/uploads/d5977b54-image.jpg').convert('RGB');w,h=im.size;cw=h*2//3;x0=max(0,min(w-cw,int(w*.5-cw/2)))
art=im.crop((x0,0,x0+cw,h)).resize((480,720),Image.LANCZOS);art.save('art93.png')
b=io.BytesIO();art.save(b,'JPEG',quality=85,optimize=True,progressive=True)
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,c):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,c)
rep("['びんだ〜','92','SR',84],\n];","['びんだ〜','92','SR',84],\n['ゆっすぃ','93','SR',87],\n];")
rep("const FRIEND={","const FRIEND={'93':{followers:953,x:'yusswidayo'},")
rep("const FOCUS={","const FOCUS={'93':22,")
i=s.index("\nIMG['62']=");s=s[:i]+"\nIMG['93']='data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()+"';"+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 友達カード追加: ゆっすぃ(index93, IMG['93'], SR87, 953フォロワー, x=yusswidayo)\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
