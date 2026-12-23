import re
from playwright.sync_api import sync_playwright
import base64
T={'C1':('U55',0,'8 SOVIET<br><i>SECRETS</i>'),'C2':('U44',0,'YOU LEARNED<br><i>IT WRONG</i>'),'C3':('U74',0,'9 STORIES THEY<br><i>NEVER TAUGHT</i>'),'C4':('U42',0,'6 TRICKS THAT<br><i>FOOLED A WAR</i>'),'C5':('U73',0,'THEY<br><i>SAID NO</i>')}
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=br.new_page(viewport={'width':1280,'height':720})
    for k,(u,i,t) in T.items():
        g.set_content(f'<style>@font-face{{font-family:A;src:url(data:font/ttf;base64,{b(A)})}}*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;background:#0d0d0d;position:relative}}img{{position:absolute;right:0;top:0;width:760px;height:720px;object-fit:cover;object-position:center 45%}}.g{{position:absolute;inset:0;background:linear-gradient(90deg,#0d0d0d 40%,rgba(13,13,13,.55) 58%,rgba(13,13,13,0) 78%)}}h1{{position:absolute;left:46px;top:190px;font:400 128px/1.12 A;color:#fff;white-space:nowrap;text-shadow:0 4px 18px #000}}i{{font-style:normal;color:#e2402f}}b{{position:absolute;left:50px;top:44px;font:400 34px A;color:#ddd;letter-spacing:.14em}}</style><img src="data:image/jpeg;base64,{b(f"img/{u}_{i}.jpg")}"><div class=g></div><b>UNEASY HISTORY</b><h1>{t}</h1>'); g.wait_for_timeout(400); g.screenshot(path=f'dlout/{k}_thumb.jpg',type='jpeg',quality=90)
    br.close()
