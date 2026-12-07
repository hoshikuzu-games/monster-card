import base64,io,sys
from PIL import Image
p=sys.argv[1]+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
im=Image.open(sys.argv[2]).convert('RGB'); bg=im.getpixel((5,5))
c=Image.new('RGB',(1500,2250),bg); c.paste(im.crop((135,0,1635,im.height)),(0,(2250-im.height)//2))
c=c.resize((480,720),Image.LANCZOS); c.save('bikuri.jpg',quality=86)
rep('const IMG={','const IMG={"84": "data:image/jpeg;base64,'+base64.b64encode(open('bikuri.jpg','rb').read()).decode()+'", ')
rep("const SQUARE=['","const SQUARE=['84','")
open(p,'w',encoding='utf-8').write(s)
h=sys.argv[1]+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace("img'84'(未設定=人影、画像が来たら追加しSQUAREも確認)","img'84'(ユーザー提供の絵。2:3に余白調整、SQUAREにも追加)")
open(h,'w',encoding='utf-8').write(t)
