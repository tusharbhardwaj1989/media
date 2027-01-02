import sys
from playwright.sync_api import sync_playwright
id=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print(e));g.goto('file:///home/claude/q1/sv/p.html')
    for i in range(10):
        for j,f in enumerate((.05,.5,.97)): g.evaluate('a=>draw(...a)',[id,i,3.3*f,3.3]);g.screenshot(path=f'p{i:02d}{j}.jpg',type='jpeg',quality=80)
