import base64,glob
from playwright.sync_api import sync_playwright
f=[base64.b64encode(open('/home/claude/q1/dl4pic/st/house_5.jpg','rb').read()).decode()][0]
F=open('/home/claude/q1/dl4pic/render.py').read()
h=f'''<meta charset=utf8><style>body{{margin:0;width:1280px;height:720px;background:#131210;position:relative;overflow:hidden;font-family:Anton;color:#f4ecdc}}
.p{{position:absolute;right:0;top:0;width:520px;height:720px;background:url(data:image/jpeg;base64,{f}) center 60%/cover}}.p:before{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#131210,transparent 30%)}}
.a{{position:absolute;left:56px;top:50px;font-size:120px;line-height:1.05;color:#b9ad97;text-decoration:line-through;text-decoration-color:#d9482b;text-decoration-thickness:14px}}.b{{position:absolute;left:56px;top:205px;font-size:270px;line-height:1.05;color:#e9a63a}}.c{{position:absolute;left:60px;top:530px;font-size:96px;line-height:1.1}}</style><div class=p></div><div class=a>$47 BILLION</div><div class=b>$9 BN</div><div class=c>WEWORK</div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1280,height=720));g.set_content(h);g.wait_for_timeout(600);g.screenshot(path='/home/claude/media/q1/thumbs/DL4.jpg',type='jpeg',quality=90);b.close()
