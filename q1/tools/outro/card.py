from playwright.sync_api import sync_playwright
H='''<meta charset=utf8><style>body{margin:0;width:1080px;height:1920px;background:#0e0f11;font-family:Anton;color:#f4ecdc;text-align:center;position:relative}div{position:absolute;left:0;right:0;line-height:1.15}</style>
<div style="top:590px;font-size:66px;color:#c9c9c9">MORE ON YOUTUBE</div><div style="top:700px;font-size:%dpx;color:%s">%s</div><div style="top:870px;font-size:76px;color:#fff">%s</div>
<div style="top:1060px;font-size:84px;color:%s">LIKE &nbsp;·&nbsp; SHARE &nbsp;·&nbsp; SUBSCRIBE</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920})
    for k,a in(('uh',(118,'#e2402f','UNEASY HISTORY','@UneasyHistoryDocs','#f5b82e')),('dd',(108,'#e9a63a','THE DEAL DESK INDIA','@TheDealDeskIndia','#f4ecdc'))):
        g.set_content(H%a);g.wait_for_timeout(400);g.screenshot(path=f'new_{k}.png')
