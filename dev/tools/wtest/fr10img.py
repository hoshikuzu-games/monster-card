import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
U='/root/.claude/uploads/c0f70f64-d66e-54a2-b369-acbe50e96ec2/'
def u(f):
    im=Image.open(U+f).convert('RGB').resize((340,340));b=io.BytesIO();im.save(b,'JPEG',quality=88);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
cards=[('8801f801-image.jpg','十字架_mania','UR','#ff6ad9'),('9bef2f62-image.png','エイージャ','SSR','#ffc83d'),('be577549-image.jpg','らい。','UR','#ff6ad9')]
h='<body style="margin:0;width:1200px;height:675px;background:radial-gradient(circle at 50% 0,#3a2a8a,#0a0a24 70%);font-family:-apple-system,sans-serif;color:#fff;position:relative;overflow:hidden"><div style="text-align:center;margin-top:34px"><div style="color:#8eefff;letter-spacing:.4em;font-size:22px">NEW FRIEND CARDS</div><div style="font-size:60px;font-weight:900">フレンドカード3枚追加！</div></div><div style="display:flex;justify-content:center;gap:48px;margin-top:34px">'
for f,n,r,c in cards:
    h+=f'<div style="width:340px;text-align:center"><div style="border:6px solid {c};border-radius:22px;overflow:hidden;box-shadow:0 0 30px {c}88;position:relative"><img src="{u(f)}" style="display:block;width:340px;height:340px"><div style="position:absolute;left:10px;top:10px;background:#000b;border:2px solid {c};border-radius:999px;padding:2px 16px;font-weight:900;font-size:26px;color:{c}">{r}</div></div><div style="font-size:32px;font-weight:900;margin-top:14px">{n}</div></div>'
h+='</div><div style="text-align:center;font-size:20px;opacity:.8;margin-top:22px">ほしくず召喚録 ─ ガチャで出会えます</div></body>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1200,'height':675});pg.set_content(h);pg.wait_for_timeout(500);pg.screenshot(path='/home/user/monster-card/dev/tools/vid/tweet_friends10.png')
