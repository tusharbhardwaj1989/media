import re
from playwright.sync_api import sync_playwright
import base64
T={'UL1':('UL1_1_3',0,'HE HAD<br><i>5 WEEKS</i>'),'UL2':('UL2_1_2',0,'HE DID NOT<br><i>PASS IT ON</i>'),'UL3':('UL3_1_1',0,'THIS NEVER<br><i>HAPPENED</i>')}
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=br.new_page(viewport={'width':1280,'height':720})
    for k,(u,i,t) in T.items():
        g.set_content(f'<style>@font-face{{font-family:A;src:url(data:font/ttf;base64,{b(A)})}}*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;background:#0d0d0d;position:relative}}img{{position:absolute;right:0;top:0;width:760px;height:720px;object-fit:cover;object-position:center 45%}}.g{{position:absolute;inset:0;background:linear-gradient(90deg,#0d0d0d 40%,rgba(13,13,13,.55) 58%,rgba(13,13,13,0) 78%)}}h1{{position:absolute;left:46px;top:190px;font:400 128px/1.12 A;color:#fff;white-space:nowrap;text-shadow:0 4px 18px #000}}i{{font-style:normal;color:#e2402f}}b{{position:absolute;left:50px;top:44px;font:400 34px A;color:#ddd;letter-spacing:.14em}}</style><img src="data:image/jpeg;base64,{b(f"limg/{u}.jpg")}"><div class=g></div><b>UNEASY HISTORY</b><h1>{t}</h1>'); g.wait_for_timeout(400); g.screenshot(path=f'dlout/{k}_thumb.jpg',type='jpeg',quality=90)
    br.close()
