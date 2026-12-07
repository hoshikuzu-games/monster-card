import base64,io
from PIL import Image,ImageDraw,ImageFilter
im=Image.open('/mnt/user-data/uploads/94fd9246-image.jpg').convert('RGB')
# 撮影した画面の少し楕円な丸アイコンを、丸に直して切り抜く
av=im.crop((103,308,254,435)).resize((880,880),Image.LANCZOS)
av=av.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.UnsharpMask(radius=4,percent=60))
W,H=480,720
bg=av.resize((H,H),Image.LANCZOS).crop(((H-W)//2,0,(H-W)//2+W,H)).filter(ImageFilter.GaussianBlur(28)).point(lambda v:int(v*.6))
D=440
m=Image.new('L',(D*3,D*3),0);ImageDraw.Draw(m).ellipse((6,6,D*3-6,D*3-6),fill=255);m=m.resize((D,D),Image.LANCZOS)
ring=Image.new('L',(D*3+36,D*3+36),0);ImageDraw.Draw(ring).ellipse((0,0,D*3+35,D*3+35),fill=255);ring=ring.resize((D+12,D+12),Image.LANCZOS)
bg.paste((190,255,240),((W-D-12)//2,(H-D-12)//2),ring)
bg.paste(av.resize((D,D),Image.LANCZOS),((W-D)//2,(H-D)//2),m);bg.save('art82.png')
o=io.BytesIO();bg.save(o,'JPEG',quality=88,optimize=True,progressive=True);u='data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
assert "IMG['82']" not in s and '"82": "' not in s
rep("const SECRET_RATE=1e-7;// 0.00001%","const SECRET_RATE=1e-5;// 0.001%")
rep("[tag('SECRET')+' '+C[SECRET][0],'0.00001%']","[tag('SECRET')+' '+C[SECRET][0],'0.001%']")
rep("const SQUARE=[","const SQUARE=['82',")
i=s.index("\nIMG['62']=");s=s[:i]+"\nIMG['82']='"+u+"';"+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: シークレット(ゆーでぃ)の確率を0.001%(SECRET_RATE=1e-5)に変更。アイコンはXプロフィール画面の写真から切り抜いてIMG['82'](低解像度。元画像待ち、公式作品の絵でないかも確認待ち)\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
