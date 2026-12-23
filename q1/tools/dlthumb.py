import re
from playwright.sync_api import sync_playwright
from ddlong import P,CSS
ic=lambda n,c,w=340:f'<svg viewBox="0 0 200 200" width="{w}" height="{w}" style="fill:none;stroke:{c};stroke-width:9;stroke-linecap:round;stroke-linejoin:round">{P[n]}</svg>'
F=re.findall(r'@font-face\{.*?\}',CSS)
T={'DL1':('₹5,040 CR.<br><i>NEVER THERE</i>',ic('vault','#e0574f'),'Satyam, 7 January 2009'),
'DL2':('THEY MUST<br><i>ASK YOU</i>',ic('opendoor','#f0a14a'),'Open offers · the 25% rule'),
'DL3':('TAXED FOR 2007.<br><i>IN 2012.</i>',ic('clock','#e0574f'),'Vodafone, Cairn and India'),
'C6':('8 BIG DEALS.<br><i>ALL WENT WRONG</i>',ic('fall','#e0574f'),'Zee, Jet Airways, Satyam and more')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':1280,'height':720})
    for k,(t,i,s) in T.items():
        fs=118 if len(t)<34 else 98
        h=f'<style>{"".join(F).replace("assets/","")}*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;background:#0f1420;color:#f4f2ec;font-family:InterX;font-weight:800;overflow:hidden;position:relative}}i{{font-style:normal;color:#f0a14a}}div{{position:absolute}}</style><div style="left:50px;top:38px;font-size:28px;letter-spacing:.18em">THE DEAL <i>DESK</i> INDIA</div><div style="left:50px;top:190px;font-size:{fs}px;line-height:1.04;letter-spacing:-.02em;white-space:nowrap">{t}</div><div style="left:54px;top:560px;font-size:44px;font-weight:600;color:#aab3c5">{s}</div><div style="right:44px;top:330px">{i}</div>'
        f='/home/claude/q1/dlw/DL1_1/assets/th.html'; open(f,'w').write('<meta charset=utf-8>'+h); g.goto('file://'+f); g.wait_for_timeout(300); g.screenshot(path=f'/home/claude/q1/dlout/{k}_thumb.jpg',type='jpeg',quality=92)
    b.close()
