# python3 dealmap.py D113 : moving deal map. Spec in dealmap.json; every time is a sentence number, or [sentence, extra seconds]
import sys,json,subprocess,shutil,re
from ddauto import sent_times,O
W,H=384,236
SL={'tl':(60,20),'tr':(530,20),'bl':(60,500),'br':(530,500)}
IC={
'bowl':'<path d="M20 82h160a80 62 0 0 1-160 0z" fill="#d9601a"/><rect x="70" y="140" width="60" height="12" rx="6" fill="#1c2230"/><path d="M70 66q-14-18 0-34M100 66q-14-18 0-34M130 66q-14-18 0-34" stroke="#8b93a5" stroke-width="8" fill="none" stroke-linecap="round"/>',
'scooter':'<circle cx="48" cy="130" r="21" fill="#1c2230"/><circle cx="155" cy="130" r="21" fill="#1c2230"/><circle cx="48" cy="130" r="8" fill="#fffdf8"/><circle cx="155" cy="130" r="8" fill="#fffdf8"/><path d="M48 124h70l22-78h22" fill="none" stroke="#24508f" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><rect x="22" y="48" width="66" height="54" rx="6" fill="#d9601a"/><path d="M100 92h26" stroke="#1c2230" stroke-width="12" stroke-linecap="round"/>',
'people':'<g fill="#24508f"><circle cx="40" cy="66" r="18"/><rect x="18" y="88" width="44" height="58" rx="15"/><circle cx="160" cy="66" r="18"/><rect x="138" y="88" width="44" height="58" rx="15"/></g><circle cx="100" cy="50" r="22" fill="#1c2230"/><rect x="72" y="76" width="56" height="70" rx="17" fill="#1c2230"/>',
'owners':'<circle cx="66" cy="50" r="22" fill="#1c2230"/><rect x="38" y="76" width="56" height="70" rx="17" fill="#1c2230"/><rect x="108" y="84" width="76" height="58" rx="7" fill="#d9601a"/><path d="M130 84V70h32v14" fill="none" stroke="#1c2230" stroke-width="8"/>',
'factory':'<path d="M18 148V80l42 26V80l42 26V80l42 26V28h34v120z" fill="#24508f"/><g fill="#fffdf8"><rect x="36" y="118" width="18" height="16"/><rect x="78" y="118" width="18" height="16"/><rect x="120" y="118" width="18" height="16"/></g>',
'bank':'<path d="M100 18l84 44H16z" fill="#1c2230"/><g fill="#24508f"><rect x="32" y="70" width="20" height="58"/><rect x="72" y="70" width="20" height="58"/><rect x="110" y="70" width="20" height="58"/><rect x="150" y="70" width="20" height="58"/></g><rect x="16" y="134" width="168" height="16" fill="#1c2230"/>'}
IC.update({
'tv':'<rect x="18" y="22" width="164" height="100" rx="10" fill="#1c2230"/><rect x="30" y="34" width="140" height="76" rx="4" fill="#24508f"/><path d="M84 50l40 22-40 22z" fill="#fffdf8"/><path d="M70 146h60M100 122v24" stroke="#1c2230" stroke-width="11" stroke-linecap="round"/>',
'film':'<rect x="26" y="62" width="148" height="88" rx="8" fill="#1c2230"/><g transform="rotate(-9 30 56)"><rect x="26" y="34" width="148" height="24" rx="4" fill="#d9601a"/><g fill="#fffdf8"><path d="M50 34h18l-12 24H38zM92 34h18l-12 24H80zM134 34h18l-12 24h-18z"/></g></g><path d="M86 86l34 20-34 20z" fill="#fffdf8"/>',
'camera':'<rect x="26" y="62" width="104" height="76" rx="10" fill="#24508f"/><path d="M130 90l46-26v72l-46-26z" fill="#1c2230"/><circle cx="54" cy="38" r="22" fill="#d9601a"/><circle cx="102" cy="38" r="22" fill="#d9601a"/>',
'rocket':'<path d="M100 8q34 34 34 82v28H66V90q0-48 34-82z" fill="#24508f"/><circle cx="100" cy="66" r="14" fill="#fffdf8"/><path d="M66 88l-24 34v16l24-12zM134 88l24 34v16l-24-12z" fill="#1c2230"/><path d="M84 122h32l-16 34z" fill="#d9601a"/>',
'chip':'<rect x="52" y="34" width="96" height="96" rx="8" fill="#1c2230"/><rect x="72" y="54" width="56" height="56" rx="4" fill="#d9601a"/><path d="M72 34V14M100 34V14M128 34V14M72 150v-20M100 150v-20M128 150v-20M52 54H30M52 82H30M52 110H30M170 54h-22M170 82h-22M170 110h-22" stroke="#24508f" stroke-width="9"/>',
'man':'<circle cx="100" cy="46" r="30" fill="#1c2230"/><path d="M48 152v-26q0-40 40-40h24q40 0 40 40v26z" fill="#24508f"/><path d="M92 86h16l6 40-14 14-14-14z" fill="#d9601a"/>',
'judge':'<circle cx="60" cy="58" r="20" fill="#1c2230"/><rect x="34" y="82" width="52" height="66" rx="16" fill="#1c2230"/><rect x="100" y="36" width="78" height="100" rx="7" fill="#fffdf8" stroke="#24508f" stroke-width="7"/><path d="M116 64h46M116 84h46" stroke="#8b93a5" stroke-width="7"/><path d="M118 110l12 12 26-26" fill="none" stroke="#2f8f5b" stroke-width="10"/>',
'modem':'<rect x="20" y="88" width="160" height="50" rx="9" fill="#24508f"/><g fill="#d9601a"><circle cx="46" cy="113" r="7"/><circle cx="70" cy="113" r="7"/><circle cx="94" cy="113" r="7"/></g><path d="M150 88V60M118 46q32-32 64 0M130 60q20-20 40 0" fill="none" stroke="#1c2230" stroke-width="9" stroke-linecap="round"/>'})
def go(k):
    J=json.load(open('dealmap.json'))[k]; T=json.load(open('batch/dd_text.json'))[k]; wav=f'/home/claude/q1/vo/{k}.wav'
    S,TT,dur=sent_times(T,wav); d=round(dur+O+0.5,2)
    def t(i): return round((t(i[0])+i[1]),2) if isinstance(i,list) else (0 if i==0 else round(TT[i]+O,2))
    out=f'/home/claude/ddgen/DM_{k}'; shutil.rmtree(out,ignore_errors=True); shutil.copytree('/home/claude/ddgen/D156',out); shutil.copy(wav,out+'/assets/vo.wav')
    h=[];pn=[];tl=[];uid=0; P={n['id']:SL[n['at']] for n in J['nodes']}; C=lambda n:(P[n][0]+W/2,P[n][1]+H/2)
    svg=[]
    for i,l in enumerate(J['links']):
        (x1,y1),(x2,y2)=C(l['a']),C(l['b']); a=t(l['t']); col=l.get('col','#1c2230')
        svg.append(f'<path id="l{i}" d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="9" stroke-dasharray="1" pathLength="1" stroke-dashoffset="1" fill="none" stroke-linecap="round"/>')
        tl.append(f'tl.fromTo("#l{i}",{{strokeDashoffset:1,opacity:0}},{{opacity:1,strokeDashoffset:0,duration:.45,ease:"power2.out"}},{a});')
    for m in J.get('moves',[]):
        (x1,y1),(x2,y2)=C(m['a']),C(m['b']); a=t(m['t']); n=m.get('n',5); gap=m.get('gap',.35); du=m.get('dur',1.1)
        for q in range(n):
            uid+=1; h.append(f'<div id="m{uid}" class="tk {m["kind"]}" style="left:{x1-42}px;top:{y1-34}px">{m["txt"]}</div>')
            f=m.get('stop',1); tl.append(f'tl.fromTo("#m{uid}",{{opacity:0,x:0,y:0}},{{opacity:1,duration:.01}},{a+q*gap:.2f});tl.to("#m{uid}",{{x:{(x2-x1)*f},y:{(y2-y1)*f},rotation:{(-1)**q*8},duration:{du},ease:"power1.inOut"}},{a+q*gap:.2f});tl.to("#m{uid}",{{opacity:0,duration:.12}},{a+q*gap+du:.2f});')
    for n in J['nodes']:
        x,y=P[n['id']]; a=t(n['t'])
        if a>1: h.append(f'<div id="q_{n["id"]}" class="qn" style="left:{x}px;top:{y}px">?</div>'); tl.append(f'tl.fromTo("#q_{n["id"]}",{{opacity:.55}},{{opacity:1,duration:.7,yoyo:true,repeat:{max(1,int(a/.7)//2*2-1)},ease:"sine.inOut"}},0);tl.set("#q_{n["id"]}",{{opacity:0}},{a+.2:.2f});')
        h.append(f'<div id="n_{n["id"]}" class="nd" style="left:{x}px;top:{y}px"><svg viewBox="0 0 200 160">{IC[n["icon"]]}</svg><b>{n["name"]}</b><em>{n["sub"]}</em></div>')
        tl.append(f'tl.fromTo("#n_{n["id"]}",{{scale:.94,rotation:-1.5}},{{scale:1,rotation:0,duration:.5,ease:"back.out(2)"}},0);' if a==0 else f'tl.fromTo("#n_{n["id"]}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.38,ease:"back.out(1.8)"}},{a});')
    for i,m in enumerate(J.get('tags',[])):
        x,y=C(m['on']) if 'on' in m else (C(m['mid'][0])[0]/2+C(m['mid'][1])[0]/2,C(m['mid'][0])[1]/2+C(m['mid'][1])[1]/2); a=t(m['t']); e=t(m['end']) if 'end' in m else None
        dy=m.get('dy',0); h.append(f'<div class="tgw" style="left:{x-300}px;top:{y-40+dy}px"><span id="g{i}" class="tg">{m["txt"]}</span></div>')
        tl.append(f'tl.fromTo("#g{i}",{{opacity:0,scale:2.2,rotation:-12}},{{opacity:1,scale:1,rotation:-5,duration:.26,ease:"power4.in"}},{a});'+(f'tl.to("#g{i}",{{opacity:0,duration:.15}},{e});' if e else ''))
    for a,f,z in J['cam']:
        if f=='all': tx,ty,z=0,0,1
        else: cx,cy=C(f); tx,ty=max(1080*(1-z),min(0,round(487-cx*z))),max(760*(1-z),min(0,round(378-cy*z)))
        tl.append(f'tl.to("#cam",{{x:{tx},y:{ty},scale:{z},duration:.6,ease:"power3.inOut"}},{t(a)});')
    for i,p in enumerate(J['panels']):
        a=t(p['t']); e=t(p['end']) if 'end' in p else None
        if p['type']=='num': body=f'<div class="nm">{p.get("pre","")}<span id="v{i}">{p["to"]:,}</span>{p["post"]}</div><div class="ns">{p["sub"]}</div>'; tl.append(f'(()=>{{const o={{v:{p.get("from",0)}}};tl.to(o,{{v:{p["to"]},duration:{p.get("dur",1.1)},ease:"power2.out",onUpdate:()=>{{document.getElementById("v{i}").textContent={"o.v.toFixed("+str(p["dec"])+")" if p.get("dec") else "Math.round(o.v).toLocaleString(\"en-IN\")"}}}}},{a});}})();')
        elif p['type']=='txt': body=f'<div class="nm">{p["txt"]}</div><div class="ns">{p["sub"]}</div>'
        else:
            body=f'<svg class="dn" viewBox="0 0 230 230"><circle cx="115" cy="115" r="78" fill="none" stroke="#24508f" stroke-width="58"/><circle id="dz{i}" cx="115" cy="115" r="78" fill="none" stroke="#d9601a" stroke-width="58" pathLength="100" stroke-dasharray="0 100" transform="rotate(-90 115 115)"/></svg><div class="dl"><p><i style="background:#24508f"></i>{p["old"]}</p><p><i style="background:#d9601a"></i>{p["new"]}</p><small>Illustration, not to scale</small></div>'
            tl.append(f'tl.fromTo("#dz{i}",{{attr:{{"stroke-dasharray":"0 100"}}}},{{attr:{{"stroke-dasharray":"{p["pct"]} {100-p["pct"]}"}},duration:1.6,ease:"power2.inOut"}},{a+.7:.2f});')
        pn.append(f'<div id="p{i}" class="pn">{body}</div>')
        tl.append((f'tl.fromTo("#p{i}",{{scale:.96}},{{scale:1,duration:.4}},0);' if a==0 else f'tl.fromTo("#p{i}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.3,ease:"back.out(1.5)"}},{a});')+(f'tl.to("#p{i}",{{opacity:0,duration:.12}},{e-.12:.2f});' if e else ''))
    q,qt=J['ask']; dc=next(i for i,s in enumerate(S) if s.startswith('This explains the deal')); cp=''
    for i in range(q): cp+=f'<div id="c{i}" class="cp">{S[i].replace('x A I','xAI').replace('U B S','UBS')}</div>'; tl.append(f'tl.fromTo("#c{i}",{{opacity:{1 if i==0 else 0}}},{{opacity:1,duration:.1}},{t(i)});tl.to("#c{i}",{{opacity:0,duration:.08}},{t(i+1)-.08:.2f});')
    tl.append(f'tl.fromTo("#ask",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(1.6)"}},{t(q)});tl.fromTo("#dis",{{opacity:0}},{{opacity:1,duration:.3}},{t(dc)});')
    css='''#rt2{position:absolute;inset:0;background:#f4f2ec;overflow:hidden;font-family:"InterX",sans-serif;color:#1c2230}#rt2:before{content:"";position:absolute;inset:0;background-image:radial-gradient(#cfcabb 3px,transparent 3.5px);background-size:54px 54px}
.hd{position:absolute;left:60px;top:172px;width:854px;display:flex;justify-content:space-between;align-items:center}.hd b{font-size:58px;font-weight:800;letter-spacing:-1px}.hd span{font-size:29px;font-weight:800;color:#fff;background:#d9601a;padding:10px 18px;border-radius:6px}.hs{position:absolute;left:60px;top:252px;font-size:36px;font-weight:600;color:#59627a}
#vp{position:absolute;left:0;top:320px;width:1080px;height:760px;overflow:hidden}#cam{position:absolute;left:0;top:0;width:1080px;height:760px;transform-origin:0 0}
.nd{position:absolute;width:384px;height:236px;background:#fffdf8;border:5px solid #1c2230;border-radius:18px;text-align:center;z-index:20;box-shadow:0 10px 0 rgba(28,34,48,.14)}.nd svg{height:112px;display:block;margin:12px auto 4px}.nd b{display:block;font-size:40px;line-height:1.05;font-weight:800}.nd em{display:block;font-style:normal;font-size:25px;font-weight:600;color:#59627a;margin-top:4px}
.qn{position:absolute;width:384px;height:236px;border:5px dashed #b9b3a2;border-radius:18px;z-index:5;display:flex;align-items:center;justify-content:center;font-size:130px;font-weight:800;color:#c9c3b2}
.tk{position:absolute;width:84px;height:68px;z-index:10;display:flex;align-items:center;justify-content:center;font-weight:800;opacity:0}.cash{background:#5c8f6b;color:#fff;border-radius:50%;width:76px;height:76px;font-size:44px}.sh{background:#fffdf8;border:5px solid #d9601a;color:#d9601a;border-radius:8px;font-size:21px}
.tgw{position:absolute;width:600px;text-align:center;z-index:40}.tg{display:inline-block;font-size:42px;font-weight:800;color:#c3271f;border:7px solid #c3271f;border-radius:10px;padding:8px 20px;background:rgba(255,253,248,.96);opacity:0;white-space:nowrap}
.pn{position:absolute;left:60px;top:1088px;width:854px;height:228px;background:#1c2230;color:#fff;border-radius:18px;text-align:center}.nm{font-size:104px;line-height:1;font-weight:800;letter-spacing:-3px;margin-top:38px;white-space:nowrap}.ns{font-size:36px;font-weight:600;color:#c9d1e2;margin-top:14px}
.dn{position:absolute;left:36px;top:8px;height:212px}.dl{position:absolute;left:290px;top:28px;text-align:left}.dl p{font-size:38px;font-weight:800;margin-bottom:12px}.dl i{display:inline-block;width:32px;height:32px;border-radius:6px;margin-right:16px;vertical-align:-4px}.dl small{font-size:26px;color:#aeb7cb}
.cp{position:absolute;left:60px;width:854px;top:1342px;text-align:center;font-size:41px;line-height:1.18;font-weight:800;text-wrap:balance}.ask{position:absolute;left:60px;width:854px;top:1342px;text-align:center;font-size:46px;font-weight:800;color:#fff;background:#d9601a;border-radius:12px;padding:20px 0}.dis{position:absolute;left:60px;width:854px;top:1458px;text-align:center;font-size:29px;font-weight:600;color:#4b5263}.sr{position:absolute;left:60px;top:1506px;font-size:25px;line-height:1.3;color:#757b88}'''
    H0=open(out+'/index.html').read(); head=H0[:H0.index('</style>')]; root=H0[H0.index('<body'):]
    rt=re.search(r'<div id="root"[^>]*>',root).group(0); rt=re.sub(r'data-duration="[\d.]+"',f'data-duration="{d}"',rt)
    au=f'<audio id="vo" class="clip" src="assets/vo.wav" data-start="{O}" data-duration="{d-O:.2f}" data-volume="1"></audio>'
    bod=f'<body>{rt}<div id="rt2" class="clip" data-start="0" data-duration="{d}" data-track-index="1"><div class="hd"><b>{J["head"]}</b><span>DEAL MAP</span></div><div class="hs">{J["sub"]}</div><div id="vp"><div id="cam"><svg width="1080" height="760" style="position:absolute;left:0;top:0">'+''.join(svg)+'</svg>'+''.join(h)+'</div></div>'+''.join(pn)+cp+f'<div id="ask" class="ask">{qt}</div><div id="dis" class="dis">This explains the deal. It is not a recommendation.</div><div class="sr">Source: {J["src"]}<br>THE DEAL DESK INDIA</div></div>{au}</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'+'\n'.join(tl)+'window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'
    open(out+'/index.html','w').write(head+css+'</style></head>'+bod)
    r=subprocess.run(['npx','-y','hyperframes','render','-o',f'/home/claude/ddgen/DM_{k}.mp4'],cwd=out,capture_output=True,text=True); print(r.returncode,d,(r.stdout+r.stderr)[-400:] if r.returncode else '')
for k in sys.argv[1:]: go(k)
