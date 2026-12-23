# python3 ddlong.py DL1 [chapter] [--dry] : 16:9 Deal Desk long video from vol/<v>_<n>.wav + specs in dl/<v>.txt
# --dry: no voice needed, timings guessed from the text, writes a check sheet dlout/<v>_<n>.jpg instead of a video
import sys,os,re,json,subprocess,shutil,html
sys.path.insert(0,'/home/claude/uhb'); sys.path.insert(0,'/home/claude/q1')
import uhauto; from num import conv
uhauto.T=json.load(open('/home/claude/media/q1/long_text.json'))
esc=lambda s:html.escape(s.strip(),quote=False).replace('**','')
P={'letter':'<rect x="20" y="45" width="160" height="110" rx="8"/><path d="M20 55 L100 110 L180 55"/>',
'vault':'<rect x="25" y="25" width="150" height="150" rx="12"/><circle cx="100" cy="100" r="42"/><path d="M100 58V142M58 100H142"/><path d="M45 175v12M155 175v12"/>',
'building':'<rect x="45" y="25" width="110" height="155"/><path d="M70 55h15M115 55h15M70 85h15M115 85h15M70 115h15M115 115h15M90 180v-30h20v30"/>',
'people':'<circle cx="65" cy="65" r="24"/><path d="M25 160c0-70 80-70 80 0"/><circle cx="138" cy="72" r="20"/><path d="M118 118c30-22 58 2 58 42"/>',
'person':'<circle cx="100" cy="60" r="32"/><path d="M40 175c0-95 120-95 120 0"/>',
'lens':'<circle cx="85" cy="85" r="55"/><path d="M126 126L178 178"/>',
'gavel':'<rect x="60" y="35" width="50" height="80" rx="6" transform="rotate(-45 85 75)"/><path d="M103 92L165 155"/><path d="M30 178h90"/>',
'clock':'<circle cx="100" cy="100" r="75"/><path d="M100 52V100L135 122"/>',
'house':'<path d="M25 100L100 35L175 100"/><path d="M45 88V170H155V88"/><path d="M85 170v-42h30v42"/>',
'road':'<path d="M70 25L25 175M130 25L175 175"/><path d="M100 35v25M100 85v28M100 138v32"/>',
'tower':'<path d="M100 60L60 180M100 60L140 180M78 125h44M68 155h64"/><circle cx="100" cy="50" r="9"/><path d="M70 25c-14 14-14 36 0 50M130 25c14 14 14 36 0 50"/>',
'plane':'<path d="M20 105L180 40L135 170L95 120Z"/><path d="M95 120L180 40"/>',
'island':'<path d="M20 150c50-45 110-45 160 0"/><path d="M95 120c-4-35 0-55 12-75"/><path d="M107 45c-30-14-48 0-55 16M107 45c30-14 48 0 55 16M107 45c-6 14-24 20-24 40"/><path d="M15 172c20-10 35 10 55 0s35 10 55 0s35 10 55 0"/>',
'door':'<rect x="50" y="20" width="100" height="160"/><circle cx="130" cy="102" r="5"/>',
'opendoor':'<path d="M50 20H150V180H50Z"/><path d="M50 20L112 45V195L50 180"/><circle cx="98" cy="118" r="4"/>',
'chart':'<path d="M25 25V175H180"/><path d="M45 145L80 100L112 120L165 50"/><path d="M140 50h25v25"/>',
'fall':'<path d="M25 25V175H180"/><path d="M45 50L80 85L112 70L165 150"/><path d="M165 122v28h-28"/>',
'rupee':'<circle cx="100" cy="100" r="78"/><path d="M68 62h64M68 85h64M68 62c62 0 62 48 0 48L122 150"/>',
'scales':'<path d="M100 25V170M60 175h80M35 55H165"/><path d="M35 55L12 115h46ZM165 55L142 115h46Z"/>',
'shield':'<path d="M100 20L170 45V95c0 45-35 72-70 85c-35-13-70-40-70-85V45Z"/><path d="M68 98L92 122L135 75"/>',
'doc':'<path d="M50 20H125L155 50V180H50Z"/><path d="M125 20V50H155M70 80h65M70 105h65M70 130h40"/>',
'cards':'<path d="M55 175L100 95L145 175M100 95"/><path d="M30 175h140M72 95h56M100 25L72 95M100 25L128 95"/>',
'pump':'<path d="M40 175h120M70 175L100 80L130 175"/><path d="M40 95L165 60"/><path d="M165 60c18 10 14 32 0 36M40 95v55"/>',
'parliament':'<path d="M20 175h160M30 155h140M30 75h140L100 30Z"/><path d="M45 75v80M72 75v80M100 75v80M128 75v80M155 75v80"/>',
'lock':'<rect x="45" y="90" width="110" height="85" rx="8"/><path d="M68 90V62a32 32 0 0 1 64 0V90"/>',
'switch':'<rect x="25" y="65" width="150" height="70" rx="35"/><circle cx="60" cy="100" r="22"/>'}
CSS='''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><script src="assets/gsap.min.js"></script><style>
@font-face{font-family:"InterX";font-weight:800;src:url("assets/fonts/inter-latin-800-normal.woff2")}
@font-face{font-family:"InterX";font-weight:600;src:url("assets/fonts/inter-latin-600-normal.woff2")}
@font-face{font-family:"PlexX";font-weight:700;src:url("assets/fonts/ibm-plex-mono-latin-700-normal.woff2")}
:root{--ink:#1c2230;--mute:#5d6472;--blue:#2257a8;--or:#b9610b;--red:#b8322a;--green:#24785a;--card:#fffdf8}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden}
#root{position:relative;width:1920px;height:1080px;font-family:InterX,sans-serif;color:var(--ink);background-color:#f4f2ec;background-image:linear-gradient(#e7e3d8 2px,transparent 2px),linear-gradient(90deg,#e7e3d8 2px,transparent 2px);background-size:60px 60px}
.abs{position:absolute}.brand{left:80px;top:44px;font-weight:800;letter-spacing:.18em;font-size:26px}.brand b{color:var(--or)}
.chip{right:80px;top:40px;font-weight:600;font-size:26px;color:var(--mute)}
.ti{left:80px;top:104px;width:1760px;font-weight:800;font-size:66px;line-height:1.08;letter-spacing:-.01em}
.sc{left:80px;top:215px;width:1760px;height:650px;display:flex;flex-direction:column;justify-content:center;gap:44px}
.in{display:flex;flex-direction:column;align-items:center;gap:44px;transform-origin:center center}.row{display:flex;justify-content:center;align-items:center;gap:44px}
.card{background:var(--card);border:3px solid #d9d4c7;border-left:14px solid var(--ink);border-radius:12px;padding:26px 36px;min-width:300px;max-width:820px}
.card h4{font-size:28px;letter-spacing:.08em;color:var(--mute);font-weight:600;text-transform:uppercase}.card div{font-size:50px;font-weight:800;line-height:1.14;margin-top:8px}
.big,.card div,.ic p,.fb{text-wrap:balance}.big{font-weight:800;font-size:104px;line-height:1.06;text-align:center;letter-spacing:-.015em;max-width:1600px}
.num{text-align:center}.num .n{font-family:PlexX,monospace;font-weight:700;font-size:150px;line-height:1.05;white-space:nowrap}.num .l{font-weight:600;font-size:38px;color:var(--mute);margin-top:4px}
.stamp{border:9px solid var(--red);color:var(--red);font-weight:800;font-size:72px;letter-spacing:.04em;padding:14px 38px;background:rgba(255,253,248,.94);white-space:nowrap}
.ic{text-align:center;max-width:420px}.ic svg{width:210px;height:210px;fill:none;stroke:var(--ink);stroke-width:9;stroke-linecap:round;stroke-linejoin:round}.ic p{font-weight:600;font-size:38px;line-height:1.15;margin-top:12px}
.fb{background:var(--card);border:6px solid var(--ink);border-radius:16px;padding:26px 30px;font-weight:800;font-size:42px;line-height:1.15;text-align:center;max-width:400px}
.ar{font-weight:800;font-size:72px;color:var(--or)}
.pb{width:1500px}.pb .bx{position:relative;height:130px;border:5px solid var(--ink);background:#fff}.pb .f{position:absolute;top:0;bottom:0;transform-origin:left center}.pb .t{display:flex;justify-content:space-between;font-weight:600;font-size:38px;margin-top:14px}
.vb{width:1500px}.vb .r{margin-bottom:26px}.vb .l{font-weight:600;font-size:36px;margin-bottom:8px}.vb .w{display:flex;align-items:center;gap:22px}.vb .b{height:78px;border-radius:6px;transform-origin:left center}.vb .v{font-family:PlexX,monospace;font-weight:700;font-size:58px;white-space:nowrap}
.tl{display:flex;position:relative;width:1700px;justify-content:space-between}.tl .e{flex:1;text-align:center;padding:0 14px}.tl .y{font-family:PlexX,monospace;font-weight:700;font-size:54px;color:var(--or)}.tl .d{width:28px;height:28px;border-radius:50%;background:var(--ink);margin:14px auto}.tl .x{font-weight:600;font-size:34px;line-height:1.2}
.cap{left:210px;width:1500px;top:915px;text-align:center;font-weight:600;font-size:46px;line-height:1.2}.cap span{background:rgba(28,34,48,.94);color:#fff;border-radius:12px;padding:10px 26px;display:inline-block}
.src{left:80px;top:1026px;font-size:24px;color:var(--mute);font-weight:600}
.open{left:0;top:0;width:1920px;height:1080px;background:#141a26;color:#f4f2ec;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}.open .k{color:#e08a2c;font-weight:800;letter-spacing:.2em;font-size:34px}.open .t{font-weight:800;font-size:104px;line-height:1.08;margin-top:26px;max-width:1500px}
.red{color:var(--red)}.green{color:var(--green)}.blue{color:var(--blue)}.or{color:var(--or)}
</style></head>'''
SCF='/home/claude/q1/dl/scale.json'; SC=json.load(open(SCF)) if os.path.exists(SCF) else {}
def fmt(v,dec): return f'{float(v):,.{int(dec or 0)}f}'
def split(text): return re.split(r'(?<=[.?!:])\s+(?=[A-Z"])',text)
class B:
    def __init__(s): s.h=[];s.tw=[];s.n=0;s.vis=[]
    def id(s): s.n+=1; return f'e{s.n}'
    def pop(s,i,t,k='up'):
        fr={'up':'opacity:0,y:40','stamp':'opacity:0,scale:1.7,rotation:-4','card':'opacity:0,y:60'}[k]
        to={'up':'opacity:1,y:0,duration:.4,ease:"power3.out"','stamp':'opacity:1,scale:1,rotation:-4,duration:.35,ease:"power4.out"','card':'opacity:1,y:0,duration:.45,ease:"back.out(1.5)"'}[k]
        s.tw.append(f'tl.fromTo("#{i}",{{{fr}}},{{{to}}},{round(t,2)});')
    def bar(s,i,t,d=.9): s.tw.append(f'tl.fromTo("#{i}",{{scaleX:0}},{{scaleX:1,duration:{d},ease:"power2.inOut"}},{round(t,2)});')
    def el(s,e,at,room):
        """returns html"""
        ty,_,v=e.partition(':'); i=s.id(); col=''
        m=re.match(r'^(.*)#(red|green|blue|or)$',v,re.S)
        if m: v,col=m[1],m[2]
        if ty=='B' or ty=='Q':
            fs=112 if len(v)<=22 else 92 if len(v)<=44 else 74
            s.pop(i,at); return f'<div id="{i}" class="big {"or" if ty=="Q" else col}" style="font-size:{fs}px">{esc(v)}</div>'
        if ty=='S': s.pop(i,at,'stamp'); return f'<div id="{i}" class="stamp">{esc(v)}</div>'
        if ty=='C':
            h,_,x=v.partition('='); s.pop(i,at,'card'); return f'<div id="{i}" class="card" style="border-left-color:var(--{col or "ink"})"><h4>{esc(h)}</h4><div class="{col}">{esc(x)}</div></div>'
        if ty=='I':
            n,_,x=v.partition(':'); s.pop(i,at); return f'<div id="{i}" class="ic"><svg viewBox="0 0 200 200" style="{"stroke:var(--"+col+")" if col else ""}">{P[n]}</svg><p>{esc(x)}</p></div>'
        if ty=='N':
            fr,to,pre,suf,dec,lab=(v.split(':')+['']*6)[:6]; big=pre+fmt(to,dec)+suf; fs=min(170,int(1000/(0.61*len(big)))); s.pop(i,at); k=f'k{i}'
            s.tw.append(f'const {k}={{v:{fr}}};tl.fromTo({k},{{v:{fr}}},{{v:{to},duration:{round(min(1.4,room*.5),2)},ease:"power2.out",onUpdate:()=>{{document.getElementById("{i}n").textContent={json.dumps(pre)}+{k}.v.toLocaleString("en-IN",{{minimumFractionDigits:{dec or 0},maximumFractionDigits:{dec or 0}}})+{json.dumps(suf)}}}}},{round(at+.1,2)});')
            return f'<div id="{i}" class="num"><div id="{i}n" class="n {col or "red"}" style="font-size:{fs}px">{big}</div><div class="l">{esc(lab)}</div></div>'
        if ty=='F':
            ps=v.split('>'); st=min(1.1,room*.7/len(ps)); o='<div id="%s" class="row" style="gap:22px">'%i
            for q,x in enumerate(ps):
                if q: j=s.id(); s.pop(j,at+q*st-.15); o+=f'<div id="{j}" class="ar">→</div>'
                j=s.id(); s.pop(j,at+q*st,'card'); o+=f'<div id="{j}" class="fb" style="{"font-size:36px;max-width:330px;" if len(ps)>4 else ""}">{esc(x)}</div>'
            return o+'</div>'
        if ty=='T':
            ps=v.split('>'); st=min(1.2,room*.7/len(ps)); o=f'<div id="{i}" class="tl">'
            for q,x in enumerate(ps):
                y,_,z=x.partition('='); j=s.id(); s.pop(j,at+q*st); o+=f'<div id="{j}" class="e"><div class="y">{esc(y)}</div><div class="d"></div><div class="x">{esc(z)}</div></div>'
            return o+'</div>'
        if ty=='P':
            p,a,b=(re.split(r':(?! )',v,maxsplit=2)+[''])[:3]; p=float(p); s.bar(i+'a',at+.1); s.bar(i+'b',at+.8,.6); s.pop(i,at)
            return f'<div id="{i}" class="pb"><div class="bx"><div id="{i}a" class="f" style="left:0;width:{p}%;background:var(--{col or "red"})"></div><div id="{i}b" class="f" style="left:{p}%;width:{100-p}%;background:#aab0bb"></div></div><div class="t"><span>{esc(a)}</span><span>{esc(b)}</span></div></div>'
        if ty=='V':
            R=[r.split('=') for r in v.split(',,')]; mx=max(float(r[1]) for r in R); o=f'<div id="{i}" class="vb">'; s.pop(i,at)
            for q,(l,val,sh) in enumerate(R):
                j=s.id(); s.bar(j,at+.2+q*.5); o+=f'<div class="r"><div class="l">{esc(l)}</div><div class="w"><div id="{j}" class="b" style="width:{max(14,int(1080*float(val)/mx))}px;background:var(--{["blue","red","or","green"][q%4]})"></div><div class="v">{esc(sh)}</div></div></div>'
            return o+'</div>'
        raise SystemExit('bad element '+e)
def load(v):
    D={};n=0;src=''
    for l in open(f'/home/claude/q1/dl/{v}.txt'):
        l=l.rstrip('\n')
        if l.startswith('@'): a=l[1:].split('|'); n=int(a[0]); D[n]={'t':a[1],'src':a[2],'sc':[]}
        elif l.strip() and not l.startswith('#'):
            a,t,e=[x.strip() for x in l.split('|',2)]; D[n]['sc'].append((int(a),t,e))
    return D
def chap(v,n,D,dry=False):
    k=f'{v}_{n}'; text=uhauto.T[k]; S=split(text); PRE=0.3 if n==1 else 2.0
    if dry:
        tk=text.split(); c=0;t=[]
        for x in tk: t.append(c*0.0655); c+=len(x)+1
        dur=c*0.0655
    else: tk,t,dur=uhauto.words(k,f'/home/claude/q1/vol/{k}.wav')
    idx=0;ST=[]
    for s in S: ST.append(t[idx]+PRE); idx+=len(s.split())
    assert idx==len(tk),k
    tot=round(dur+PRE+.8,2); b=B(); sc=D[n]['sc']; mids=[]
    for q,(a,ti,els) in enumerate(sc):
        t0=ST[a]-.1 if q or n>1 else 0; t0=PRE-.25 if (q==0 and n>1) else t0; t1=ST[sc[q+1][0]]-.1 if q+1<len(sc) else tot; L=t1-t0; rows=[r.split(';;') for r in els.split('//')]; ne=sum(map(len,rows)); j=0; h=''
        for r in rows:
            h+='<div class="row">'
            for e in r:
                e=e.strip(); m=re.match(r'^@(\d+) ?(.*)$',e,re.S)
                if m: at=ST[int(m[1])]-.05; e=m[2]; assert t0-.2<=at<t1,(k,ti,e)
                else: at=t0+.05+min(j*1.0,max(0,L-1.4)*j/ne)
                h+=b.el(e,at,t1-at); j+=1
            h+='</div>'
        i=b.id(); b.h.append(f'<div id="{i}" class="abs ti clip" data-start="{t0:.2f}" data-duration="{L:.2f}" data-track-index="2">{esc(ti)}</div>'); b.pop(i,t0+.01)
        b.h.append(f'<div class="abs sc clip" id="s{q}" data-start="{t0:.2f}" data-duration="{L:.2f}" data-track-index="1"><div class="in" style="transform:scale({SC.get(k+":"+str(q),1)})">{h}</div></div>'); mids.append(round(t1-.12,2))
        if not 1.5<L<15: print('  scene length',k,q,ti,round(L,1))
    # captions
    U=[];i=0
    for x,m in conv(tk): U.append((x,t[i]));i+=m
    ch=[];cur=[]
    for x,a in U:
        cur.append((x,a)); s=sum(len(z[0])+1 for z in cur)
        if s>=44 or re.search(r'[.?!]"?$',x) or (re.search(r'[,:;]$',x) and s>=24): ch.append(cur);cur=[]
    if cur: ch.append(cur)
    for j,c in enumerate(ch):
        a=c[0][1]+PRE; e=ch[j+1][0][1]+PRE if j+1<len(ch) else dur+PRE+.2
        b.h.append(f'<div id="c{j}" class="abs cap clip" data-start="{a:.2f}" data-duration="{max(.2,e-a):.2f}" data-track-index="6"><span>{esc(" ".join(z[0] for z in c))}</span></div>')
    if n>1: b.h.append(f'<div id="op" class="abs open clip" data-start="0" data-duration="{PRE-.25:.2f}" data-track-index="9"><div class="k">PART {n}</div><div class="t" id="opt">{esc(D[n]["t"])}</div></div>'); b.tw.append('tl.fromTo("#opt",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},.05);')
    if 'This explains the deal.' in S:
        a=ST[S.index('This explains the deal.')]
        b.h.append(f'<div id="dis" class="abs src clip" style="left:auto;right:80px" data-start="{a:.2f}" data-duration="{tot-a:.2f}" data-track-index="8">This explains the deal. It is not a recommendation.</div>')
    out=f'/home/claude/q1/dlw/{k}'; os.makedirs(out,exist_ok=True)
    if not os.path.exists(out+'/assets'): shutil.copytree('/home/claude/hfp/tata-short/assets',out+'/assets')
    for f in ['hyperframes.json','package.json']: shutil.copy('/home/claude/hfp/tata-short/'+f,out)
    json.dump({"id":k.lower().replace('_','-'),"name":k,"createdAt":"2026-12-23T07:00:00Z"},open(out+'/meta.json','w'))
    au=''
    if not dry:
        shutil.copy(f'/home/claude/q1/vol/{k}.wav',out+'/assets/vo.wav'); au=f'<audio id="vo" class="clip" src="assets/vo.wav" data-start="{PRE}" data-duration="{dur:.2f}" data-volume="1"></audio>'
    nl='\n'
    open(out+'/index.html','w').write(CSS+f'''<body><div id="root" data-composition-id="main" data-start="0" data-duration="{tot}" data-width="1920" data-height="1080">
<div id="br" class="abs brand clip" data-start="0" data-duration="{tot}" data-track-index="0">THE DEAL <b>DESK</b> INDIA</div><div id="chp" class="abs chip clip" data-start="0" data-duration="{tot}" data-track-index="7">{esc(D[n]["t"])}</div>
{nl.join(b.h)}
<div id="srcl" class="abs src clip" data-start="0" data-duration="{tot}" data-track-index="5">Source: {esc(D[n]["src"])}</div>{au}</div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{nl.join(b.tw)}
window.__timelines["main"]=tl;tl.seek(0);</script></body></html>''')
    if dry: sheet(k,out,mids,tot)
    else:
        os.makedirs('/home/claude/q1/dlout',exist_ok=True)
        r=subprocess.run(['npx','-y','hyperframes','render','-o',f'/home/claude/q1/dlout/{k}.mp4'],cwd=out,capture_output=True,text=True); print(k,tot,'s',r.returncode,(r.stdout+r.stderr)[-300:] if r.returncode else 'ok',flush=True)
    return tot
def sheet(k,out,mids,tot):
    from playwright.sync_api import sync_playwright
    os.makedirs('/home/claude/q1/dlout',exist_ok=True); fs=[]
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); pg=br.new_page(viewport={'width':1920,'height':1080}); pg.goto('file://'+out+'/index.html'); pg.wait_for_timeout(500)
        pg.evaluate('document.fonts.ready.then(()=>1)')
        R=pg.evaluate('''()=>[...document.querySelectorAll('.sc')].map(s=>{const i=s.querySelector('.in');i.style.width='max-content';i.style.maxWidth='1760px';const w=i.offsetWidth,h=i.offsetHeight;i.style.width='';i.style.maxWidth='';const z=Math.max(.8,Math.min(1.4,1700/w,630/h));i.style.transform='scale('+z.toFixed(2)+')';return +z.toFixed(2)})''')
        for q,z in enumerate(R): SC[f'{k}:{q}']=z
        json.dump(SC,open(SCF,'w'))
        for q,m in enumerate(mids):
            bad=pg.evaluate('''(m)=>{window.__timelines.main.seek(m,false);document.querySelectorAll('.clip').forEach(e=>{if(e.tagName=='AUDIO')return;const a=+e.dataset.start,d=+e.dataset.duration;e.style.visibility=(m>=a&&m<a+d)?'visible':'hidden'});
 const o=[];document.querySelectorAll('.sc').forEach(s=>{if(s.style.visibility!='visible')return;s.querySelectorAll('.in>.row>*').forEach(e=>{const r=e.getBoundingClientRect();if(r.left<60||r.right>1860||r.top<200||r.bottom>890)o.push(e.textContent.slice(0,40)+' '+[r.left,r.right,r.top,r.bottom].map(Math.round))})});
 document.querySelectorAll('.ti').forEach(e=>{if(e.style.visibility=='visible'&&e.getBoundingClientRect().height>80)o.push('TITLE 2 lines: '+e.textContent)});
 document.querySelectorAll('.cap').forEach(e=>{if(e.style.visibility=='visible'&&e.getBoundingClientRect().bottom>1020)o.push('CAP low '+e.textContent)});return o}''',m)
            for x in bad: print('  LAYOUT',k,q,x)
            f=f'/tmp/{k}_{q}.jpg'; pg.screenshot(path=f,type='jpeg',quality=80); fs.append(f)
        br.close()
    subprocess.run(['montage',*fs,'-resize','640x360','-tile','3x','-geometry','+6+6',f'/home/claude/q1/dlout/{k}.jpg'],check=True); print(k,round(tot),'s',len(fs),'scenes')
def go(v,only=None,dry=False):
    D=load(v); ns=[int(only)] if only else range(1,7); st=[];d=0
    for n in ns: st.append(d); d+=chap(v,n,D,dry)
    if only or dry: return
    o='/home/claude/q1/dlout'; open(f'{o}/{v}.txt','w').write(''.join(f"file '{v}_{n}.mp4'\n" for n in range(1,7)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{o}/{v}.txt','-stream_loop','-1','-i','/home/claude/ddgen/bed35.wav','-filter_complex','[1:a]volume=0.16[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'{o}/{v}.mp4'],check=True)
    json.dump({'starts':st,'titles':[D[n]['t'] for n in range(1,7)],'total':d},open(f'{o}/{v}.json','w')); print(v,round(d),'s')
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='--dry']; go(a[0],a[1] if len(a)>1 else None,'--dry' in sys.argv)
