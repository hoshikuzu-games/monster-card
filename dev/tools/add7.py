import base64,io,json
from PIL import Image,ImageFilter
U='/mnt/user-data/uploads/'
op=lambda f:Image.open(U+f).convert('RGB')
def pad(im,fill=None,W=480,H=720):
    sq=im.resize((W,W),Image.LANCZOS)
    if fill is None:
        bg=im.resize((H,H),Image.LANCZOS).crop(((H-W)//2,0,(H-W)//2+W,H)).filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.8))
        m=Image.new('L',(W,W),255)
        for y in range(24):
            a=int(255*y/24)
            for x in range(W): m.putpixel((x,y),a); m.putpixel((x,W-1-y),a)
    else: bg=Image.new('RGB',(W,H),fill);m=None
    bg.paste(sq,(0,(H-W)//2),m);return bg
def square(im,cx,cy,side):
    c=Image.new('RGB',(side,side),(0,0,0));c.paste(im.crop((cx-side//2,cy-side//2,cx+side//2,cy+side//2)),(0,0));return c
tea=op('b66e52c0-image.jpg');fox=op('ca79cb08-image.jpg');iro=op('e12ce76d-image.jpg');mona=op('6e23afb6-image.jpg');hiyo=op('0c8ac8fa-image.jpg');bin_=op('8676f700-image.jpg')
w,h=fox.size;box=fox.point(lambda v:255 if v>40 else 0).getbbox();cx,cy=(box[0]+box[2])//2,(box[1]+box[3])//2;side=int(max(box[2]-box[0],box[3]-box[1])*1.18)
hw,hh=hiyo.size;cw=hh*2//3;x0=max(0,min(hw-cw,int(hw*.5-cw/2)-30))
tw,th=tea.size;ts=max(tw,th);t2=Image.new('RGB',(ts,ts),tea.getpixel((2,2)));t2.paste(tea,((ts-tw)//2,(ts-th)//2))
art={'86':pad(t2,tea.getpixel((2,2))),'87':pad(square(fox,cx,cy,side),(0,0,0)),'88':pad(iro),'90':pad(mona,(255,255,255)),'91':hiyo.crop((x0,0,x0+cw,hh)).resize((480,720),Image.LANCZOS),'92':pad(bin_)}
for k,im in art.items(): im.save(f'art{k}.png')
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rows=[('麦茶','86','UR',100,4797,'mugimugi_ochan'),('居眠りができる夢','87','SSR',91,1420,'snz_zzz_0'),('色々p','88','UR',98,2854,'gai__bitch'),('暴君ディオニス','89','SSR',88,1100,None),('モナリゾート','90','UR',98,2978,'monarizoot'),('ひヨ','91','SR',83,638,'claun0'),('びんだ〜','92','SR',84,663,'inteere3')]
rep("['瑠紀','62','LR',102],\n];","['瑠紀','62','LR',102],\n"+''.join(f"['{n}','{k}','{r}',{pw}],\n" for n,k,r,pw,f,x in rows)+"];")
rep("const FRIEND={","const FRIEND={"+''.join(f"'{k}':{{followers:{f}"+(f",x:'{x}'" if x else '')+"}," for n,k,r,pw,f,x in rows))
rep("const SQUARE=['85',","const SQUARE=['92','90','88','87','86','85',")
rep("const FOCUS={'83':52,","const FOCUS={'91':38,'83':52,")
def uri(im):
    b=io.BytesIO();im.save(b,'JPEG',quality=84,optimize=True,progressive=True);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
i=s.index("\nIMG['62']=");s=s[:i]+''.join(f"\nIMG['{k}']='{uri(im)}';" for k,im in art.items())+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 友達カード7枚追加(C末尾): 麦茶86 UR100/居眠りができる夢87 SSR91/色々p88 UR98/暴君ディオニス89 SSR88(画像なし=人影。送られた画像が商用アニメの画面のため)/モナリゾート90 UR98/ひヨ91 SR83/びんだ〜92 SR84。レア度はフォロワー数から自動\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
