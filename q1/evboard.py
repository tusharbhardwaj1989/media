# python3 evboard.py D44 : evidence-board Short. Spec in evboard.json: head, sub, cards[[sentence, tag, title, small, icon]], verdict[sentence, text], ask[sentence, text], src
import sys,json,subprocess,os,shutil
from ddauto import sent_times,O
IC={
'building':'<rect x="20" y="40" width="70" height="110" fill="#33507a"/><rect x="100" y="15" width="80" height="135" fill="#b3312b"/><g fill="#f6f1e4"><rect x="32" y="54" width="14" height="14"/><rect x="60" y="54" width="14" height="14"/><rect x="32" y="82" width="14" height="14"/><rect x="60" y="82" width="14" height="14"/><rect x="114" y="32" width="16" height="16"/><rect x="148" y="32" width="16" height="16"/><rect x="114" y="64" width="16" height="16"/><rect x="148" y="64" width="16" height="16"/><rect x="114" y="96" width="16" height="16"/><rect x="148" y="96" width="16" height="16"/></g>',
'crowd':'<g fill="#33507a"><circle cx="40" cy="70" r="17"/><rect x="20" y="90" width="40" height="60" rx="14"/><circle cx="160" cy="70" r="17"/><rect x="140" y="90" width="40" height="60" rx="14"/></g><g fill="#b3312b"><circle cx="100" cy="52" r="21"/><rect x="74" y="76" width="52" height="74" rx="16"/></g><g stroke="#1c2230" stroke-width="9" stroke-linecap="round"><path d="M52 18l16 16M68 18l-16 16M132 18l16 16M148 18l-16 16"/></g>',
'land':'<rect x="30" y="118" width="140" height="34" fill="#5c8f6b"/><path d="M62 118V52h-6l0 0h88v66" fill="none"/><rect x="94" y="78" width="12" height="42" fill="#7a5a3a"/><rect x="38" y="20" width="124" height="64" rx="6" fill="#33507a"/><text x="100" y="73" font-size="58" font-weight="800" text-anchor="middle" fill="#fff">?</text>',
'letter':'<rect x="15" y="35" width="170" height="112" rx="6" fill="#f6f1e4" stroke="#33507a" stroke-width="7"/><path d="M18 40l82 62 82-62" fill="none" stroke="#33507a" stroke-width="7"/><circle cx="100" cy="112" r="20" fill="#b3312b"/>',
'cash':'<g transform="rotate(-6 100 90)"><rect x="18" y="45" width="164" height="88" rx="6" fill="#5c8f6b"/><circle cx="100" cy="89" r="28" fill="#f6f1e4"/><text x="100" y="104" font-size="42" font-weight="800" text-anchor="middle" fill="#2f5b3e">₹</text></g><g stroke="#b3312b" stroke-width="16" stroke-linecap="round"><path d="M35 25l130 130M165 25L35 155"/></g>',
'swap':'<rect x="12" y="55" width="62" height="70" fill="#f6f1e4" stroke="#1c2230" stroke-width="6" stroke-dasharray="11 8"/><rect x="126" y="55" width="62" height="70" fill="#b3312b"/><g stroke="#33507a" stroke-width="9" fill="none" stroke-linecap="round"><path d="M58 35q42-28 84 0M142 35l-4-18M142 35l-19 1M142 147q-42 28-84 0M58 147l4 18M58 147l19-1"/></g>',
}
def strg(i,pos,W,H):
    (x1,y1),(x2,y2)=pos[i],pos[i+1]; a=(x1+W/2,y1+20) if y1==y2 else (x1+60,y1+H-14); b=(x2+W/2,y2+20) if y1==y2 else (x2+W-40,y2+16)
    return f'<path id="s{i}" d="M{a[0]} {a[1]} Q {(a[0]+b[0])/2} {(a[1]+b[1])/2+(60 if y1==y2 else 0)} {b[0]} {b[1]}" fill="none" stroke="#d8342c" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
def go(k):
    J=json.load(open('evboard.json'))[k]; T=json.load(open('batch/dd_text.json'))[k]; wav=f'/home/claude/q1/vo/{k}.wav'
    S,TT,dur=sent_times(T,wav); d=round(dur+O+0.5,2); t=lambda i:0 if i==0 else round(TT[i]+O,2)
    out=f'/home/claude/ddgen/EV_{k}'; shutil.rmtree(out,ignore_errors=True); shutil.copytree('/home/claude/ddgen/D156',out); shutil.copy(wav,out+'/assets/vo.wav')
    W,H,X,Y,GX,GY=415,312,60,335,24,22; n=len(J['cards']); h=[];tl=[]; pos=[(X+(i%2)*(W+GX),Y+(i//2)*(H+GY)) for i in range(n)]; rot=[-2,1.6,1.4,-1.8,-1.2,2]
    for i,(x,y) in enumerate(pos): h.append(f'<div class="slot" style="left:{x}px;top:{y}px"><span>{i+1}</span></div>')
    h.append(f'<svg id="str" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:30">'+''.join(strg(i,pos,W,H) for i in range(0,n-1,2))+'</svg>')
    for i,(s,tag,ti,sm,ic) in enumerate(J['cards']):
        x,y=pos[i]; a=t(s); b=t(J['cards'][i+1][0]) if i+1<n else t(J['verdict'][0]); L=b-a; cx,cy=487-(x+W/2),800-(y+H/2); m=round(a+max(0.9,L-0.75),2)
        h.append(f'<div id="k{i}" class="kard" style="left:{x}px;top:{y}px;z-index:{40+i}"><i></i><small>{tag}</small><svg viewBox="0 0 200 165">{IC[ic]}</svg><b>{ti}</b><em>{sm}</em></div>')
        if i==0: tl.append(f'tl.fromTo("#k{i}",{{x:{cx},y:{cy},scale:1.98,rotation:-3}},{{scale:2.06,rotation:0,duration:{m:.2f},ease:"none"}},0);')
        else: tl.append(f'tl.fromTo("#k{i}",{{opacity:0,x:{cx},y:{cy+500},scale:1.5,rotation:9}},{{opacity:1,y:{cy},scale:2,rotation:0,duration:.38,ease:"back.out(1.5)"}},{a});tl.to("#k{i}",{{scale:2.06,duration:{max(.1,m-a-.4):.2f},ease:"none"}},{a+.4:.2f});')
        tl.append(f'tl.to("#k{i}",{{x:0,y:0,scale:1,rotation:{rot[i%6]},duration:.42,ease:"power3.inOut"}},{m});')
        tl.append(f'tl.set("#k{i}",{{zIndex:20}},{m+.43:.2f});')
        if i%2: tl.append(f'tl.to("#s{i-1}",{{strokeDashoffset:0,duration:.35,ease:"power2.out"}},{m+.36:.2f});')
    v,vt=J['verdict']; q,qt=J['ask']; dc=next(i for i,s in enumerate(S) if s.startswith('This explains the deal'))
    h.append(f'<div id="vd" class="vd">{vt}</div><div id="ask" class="ask">{qt}</div><div id="dis" class="dis">This explains the deal. It is not a recommendation.</div>')
    tl.append(f'tl.fromTo("#bd",{{scale:1}},{{scale:.965,duration:.5,ease:"power2.out",transformOrigin:"487px 830px"}},{t(v)});tl.fromTo("#vd",{{opacity:0,scale:2.3,rotation:-14}},{{opacity:1,scale:1,rotation:-8,duration:.3,ease:"power4.in"}},{t(v)+.45});tl.fromTo("#bd",{{x:0}},{{x:9,duration:.05,yoyo:true,repeat:5}},{t(v)+.75});')
    tl.append(f'tl.fromTo("#ask",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(1.6)"}},{t(q)});tl.fromTo("#dis",{{opacity:0}},{{opacity:1,duration:.3}},{t(dc)});')
    for i in range(q): h.append(f'<div id="c{i}" class="cp">{S[i]}</div>'); tl.append(f'tl.fromTo("#c{i}",{{opacity:{1 if i==0 else 0}}},{{opacity:1,duration:.12}},{t(i)});tl.to("#c{i}",{{opacity:0,duration:.1}},{t(i+1)-.1:.2f});')
    css='''.cp{position:absolute;left:60px;width:854px;top:1336px;text-align:center;font-size:40px;line-height:1.18;font-weight:700;color:#fff}.brand,.cap{}#bd{position:absolute;inset:0}#rt2{position:absolute;inset:0;background:#20283a;overflow:hidden;font-family:Inter,sans-serif}
#rt2:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#33405c 0,#20283a 62%,#161c2a 100%)}
.hd{position:absolute;left:60px;top:178px;width:854px;display:flex;justify-content:space-between;align-items:center;color:#f6f1e4}.hd b{font-size:60px;font-weight:800;letter-spacing:-1px}.hd span{font-size:30px;font-weight:800;color:#20283a;background:#e8b23c;padding:10px 20px;border-radius:6px}.hs{position:absolute;left:60px;top:264px;color:#c9d1e2;font-size:34px;font-weight:600}
.slot{position:absolute;width:415px;height:312px;border:4px dashed #5b6a8a;border-radius:10px;display:flex;align-items:center;justify-content:center}.slot span{font-size:120px;font-weight:800;color:#4a587a}
.kard{position:absolute;width:415px;height:312px;background:#fbf7ec;border-radius:6px;box-shadow:0 16px 34px rgba(0,0,0,.45);text-align:center;color:#1c2230;box-sizing:border-box;padding:30px 20px 0}.kard i{position:absolute;left:50%;top:8px;width:26px;height:26px;margin-left:-13px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff8a80,#c3271f 60%);box-shadow:0 5px 6px rgba(0,0,0,.4);z-index:3}
.kard small{position:absolute;left:18px;top:14px;font-size:19px;font-weight:800;color:#b3312b;letter-spacing:1px}.kard svg{height:140px;display:block;margin:14px auto 8px}.kard b{display:block;font-size:38px;line-height:1.05;font-weight:800;letter-spacing:-.5px}.kard em{display:block;font-style:normal;font-size:24px;font-weight:600;color:#59627a;margin-top:8px}
.vd{position:absolute;left:62px;width:850px;top:745px;text-align:center;z-index:90;font-size:76px;line-height:1;white-space:nowrap;font-weight:900;color:#d8342c;border:12px solid #d8342c;border-radius:14px;padding:30px 10px;background:rgba(251,247,236,.96);box-sizing:border-box}
.ask{position:absolute;left:60px;width:854px;top:1346px;text-align:center;z-index:91;font-size:54px;font-weight:800;color:#20283a;background:#e8b23c;border-radius:10px;padding:18px 0}.dis{position:absolute;left:60px;width:854px;top:1462px;text-align:center;font-size:27px;color:#c9d1e2}.sr{position:absolute;left:60px;top:1506px;font-size:25px;color:#8f9bb5}'''
    H0=open(out+'/index.html').read(); head=H0[:H0.index('</style>')]; root=H0[H0.index('<body'):]; import re
    rt=re.search(r'<div id="(root|main)[^>]*>',root); rt=rt.group(0) if rt else re.search(r'<div [^>]*data-composition-id[^>]*>',root).group(0); rt=re.sub(r'data-duration="[\d.]+"',f'data-duration="{d}"',rt)
    au=f'<audio id="vo" class="clip" src="assets/vo.wav" data-start="{O}" data-duration="{d-O:.2f}" data-volume="1"></audio>'
    bod=f'<body>{rt}<div id="rt2" class="clip" data-start="0" data-duration="{d}" data-track-index="1"><div class="hd"><b>{J["head"]}</b><span>CASE FILE</span></div><div class="hs">{J["sub"]}</div><div id="bd">'+''.join(h)+f'</div><div class="sr">Source: {J["src"]}<br>THE DEAL DESK INDIA</div></div>{au}</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'+'\n'.join(tl)+'window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'
    open(out+'/index.html','w').write(head+css+'</style></head>'+bod)
    r=subprocess.run(['npx','-y','hyperframes','render','-o',f'/home/claude/ddgen/EV_{k}.mp4'],cwd=out,capture_output=True,text=True); print(r.returncode,d,(r.stdout+r.stderr)[-300:] if r.returncode else '')
for k in sys.argv[1:]: go(k)
