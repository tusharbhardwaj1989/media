# python3 collage.py U19 : history collage with a self-drawing route. Spec in collage.json. Times: sentence number or [sentence, extra s]
import sys,json,math,random,re,subprocess,shutil,os
import numpy as np
from PIL import Image,ImageFilter,ImageOps,ImageDraw
from ddauto import sent_times
O=0.15; F0='/home/claude/q1/dl/map/package/'
USSR={'Russia','Estonia','Latvia','Lithuania','Belarus','Ukraine','Moldova','Georgia','Armenia','Azerbaijan','Kazakhstan','Turkmenistan','Uzbekistan','Kyrgyzstan','Tajikistan'}
def paper(path,w,h,c,seed=1):
    r=np.random.default_rng(seed); n=r.normal(0,1,(h//2,w//2)); a=np.array(Image.fromarray((n*20+128).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)).resize((w,h),2)).astype(float)-128
    b=np.array(Image.fromarray((r.normal(0,1,(h//40,w//40))*40+128).clip(0,255).astype('uint8')).resize((w,h),3)).astype(float)-128
    Image.fromarray((np.array(c)[None,None,:]+a[...,None]*.55+b[...,None]*.10).clip(0,255).astype('uint8')).save(path,quality=92)
def torn(src,out,w,seed):
    # whole picture kept (AI mark included), warm black and white, halftone dots, torn white edge
    im=Image.open(src).convert('RGB'); h=round(w*im.height/im.width); im=im.resize((w,h),1); g=ImageOps.autocontrast(ImageOps.grayscale(im),cutoff=1); a=np.array(g).astype(float)
    yy,xx=np.mgrid[0:h,0:w]; p=5; u=(xx+yy)/1.414; v=(xx-yy)/1.414; dot=(np.cos(2*math.pi*u/p)+np.cos(2*math.pi*v/p))*13; a=(a+dot).clip(0,255)/255
    rgb=np.stack([28+a*(250-28),24+a*(240-24),30+a*(222-30)],-1); B=26; W,H=w+2*B,h+2*B; r=random.Random(seed)
    def edge(b,amp):
        pts=[]
        def jit(n): 
            v=0;o=[]
            for _ in range(n): v=v*.7+r.uniform(-amp,amp)*.6; o.append(v)
            return o
        n=60; t=jit(n);ri=jit(n);bo=jit(n);l=jit(n)
        pts+=[(b+(W-2*b)*i/n,b+t[i]) for i in range(n)]; pts+=[(W-b+ri[i],b+(H-2*b)*i/n) for i in range(n)]; pts+=[(W-b-(W-2*b)*i/n,H-b+bo[i]) for i in range(n)]; pts+=[(b+l[i],H-b-(H-2*b)*i/n) for i in range(n)]; return pts
    m1=Image.new('L',(W,H),0); ImageDraw.Draw(m1).polygon(edge(12,8),fill=255); m2=Image.new('L',(W,H),0); ImageDraw.Draw(m2).polygon(edge(B+4,3),fill=255)
    base=Image.new('RGB',(W,H),(250,246,236)); ph=Image.new('RGB',(W,H)); ph.paste(Image.fromarray(rgb.astype('uint8')),(B,B)); base.paste(ph,(0,0),m2); base.putalpha(m1); base.save(out); return W,H
def film(shots,out,w,seed):
    fr=[f'dl/arch/film/{k}_{i:02d}.jpg' for k,a,b,st in shots for i in [a+int(q/st) for q in range(round((b-a)*st))]]; h=round(w*.75); C=6; R=-(-len(fr)//C); S=Image.new('RGB',(w*C,h*R))
    for i,f in enumerate(fr):
        g=ImageOps.autocontrast(ImageOps.grayscale(Image.open(f)),cutoff=(1,.6)); a=np.array(g.resize((w,h),1)).astype(float)/255; a=a**.82
        S.paste(Image.fromarray(np.stack([26+a*(250-26),23+a*(241-23),28+a*(224-28)],-1).astype('uint8')),((i%C)*w,(i//C)*h))
    S.save(out+'.jpg',quality=86); B=26; W,H=w+2*B,h+2*B; r=random.Random(seed); m=Image.new('L',(W,H),255); d=ImageDraw.Draw(m); fr1=Image.new('RGBA',(W,H),(250,246,236,255)); hole=Image.new('L',(W,H),255); pts=[]
    def jit(n):
        v=0;o=[]
        for _ in range(n): v=v*.7+r.uniform(-1,1)*.6; o.append(v)
        return o
    n=60; e=[jit(n) for _ in range(8)]
    ring=lambda b,k,q:[(b+(W-2*b)*i/n,b+e[q][i]*k) for i in range(n)]+[(W-b+e[q+1][i]*k,b+(H-2*b)*i/n) for i in range(n)]+[(W-b-(W-2*b)*i/n,H-b+e[q+2][i]*k) for i in range(n)]+[(b+e[q+3][i]*k,H-b-(H-2*b)*i/n) for i in range(n)]
    A=Image.new('L',(W,H),0); ImageDraw.Draw(A).polygon(ring(12,8,0),fill=255); ImageDraw.Draw(A).polygon(ring(B+4,3,4),fill=0); fr1.putalpha(A); fr1.save(out+'.png'); return W,H,len(fr),C
def topo(lon0,lat1,k,res='50m'):
    T=json.load(open(F0+f'countries-{res}.json')); sx,sy=T['transform']['scale'];tx,ty=T['transform']['translate']; R=k*180/math.pi; my=lambda la:R*math.log(math.tan(math.pi/4+math.radians(max(-80,min(84,la)))/2)); Y1=my(lat1)
    P=lambda lo,la:((lo-lon0)*k,Y1-my(la)); A=[]
    for a in T['arcs']:
        x=y=0;o=[]
        for dx,dy in a: x+=dx;y+=dy;o.append(P(x*sx+tx,y*sy+ty))
        A.append(o)
    G=[]
    for g in T['objects']['countries']['geometries']:
        ps=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']] if g['type']=='Polygon' else []; d=''
        for po in ps:
            for ring in po:
                pt=[]
                for i in ring: s=A[i] if i>=0 else A[~i][::-1]; pt+=s[1:] if pt else s
                if max(q[0] for q in pt)<-200 or min(q[0] for q in pt)>2700 or max(q[1] for q in pt)<-200 or min(q[1] for q in pt)>3000: continue
                pt=[(max(-900,min(3400,x)),max(-900,min(3700,y))) for x,y in pt]; q=[pt[0]]
                for z in pt[1:]:
                    if abs(z[0]-q[-1][0])+abs(z[1]-q[-1][1])>1.2: q.append(z)
                d+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q)+'Z'
        if d: G.append((g['properties']['name'],d))
    return P,G
PLANE='<g transform="scale(.62)"><path d="M0-62c9 0 12 14 12 28v8l66 14v18l-66 2-5 44 24 10v12l-31-4-31 4V74l24-10-5-44-66-2V0l66-14v-20c0-14 3-28 12-28z" fill="#fffdf6" stroke="#fffdf6" stroke-width="16" stroke-linejoin="round"/><path d="M0-62c9 0 12 14 12 28v8l66 14v18l-66 2-5 44 24 10v12l-31-4-31 4V74l24-10-5-44-66-2V0l66-14v-20c0-14 3-28 12-28z" fill="#1f1b1c"/><path d="M-70 4L70 4" stroke="#c9281e" stroke-width="7"/></g>'
ICON={'plane':PLANE,'truck':'<g transform="scale(.8)"><g stroke="#fffdf6" stroke-width="16" stroke-linejoin="round" fill="#fffdf6"><rect x="-30" y="-62" width="60" height="42"/><rect x="-36" y="-14" width="72" height="84"/></g><rect x="-30" y="-62" width="60" height="42" fill="#1f1b1c"/><rect x="-22" y="-46" width="44" height="12" fill="#b9c4c2"/><rect x="-36" y="-14" width="72" height="84" fill="#c9281e"/><path d="M-36 14h72M-36 42h72" stroke="#1f1b1c" stroke-width="5"/></g>'}
def go(k):
    J=json.load(open('collage.json'))[k]; T=json.load(open('batch/uh_text.json'))[k]; wav=f'/home/claude/q1/vo/{k}.wav'; S,TT,dur=sent_times(T,wav); d=round(dur+O+.45,2)
    def t(i): return round(t(i[0])+i[1],2) if isinstance(i,list) else (0 if i==0 else round(TT[i]+O,2))
    out=f'/home/claude/ddgen/CO_{k}'; shutil.rmtree(out,ignore_errors=True); shutil.copytree('/home/claude/ddgen/D156',out); shutil.copy('/usr/share/fonts/truetype/anton/Anton-Regular.ttf' if os.path.exists('/usr/share/fonts/truetype/anton/Anton-Regular.ttf') else ANT,out+'/assets/anton.ttf')
    paper(out+'/assets/paper.jpg',1080,1920,(232,224,206)); P,G=topo(J['lon0'],J['lat1'],J.get('k',60),J.get('res','50m')); tl=[];h=[]
    red=set(J.get('red',[])) or USSR
    land=''.join(f'<path d="{x}" fill="{"#e2c3ac" if n in red else "#f3ead6"}" stroke="{"#e2c3ac" if n in red else "#b9ab90"}" stroke-width="{1.5 if n in red else 2}"/>' for n,x in G)
    rp=[P(lo,la) for lo,la in J['route']]; cp=[rp[0]]+rp+[rp[-1]]; sm=[]
    for i in range(1,len(cp)-2):
        a0,a1,a2,a3=cp[i-1:i+3]
        for q in range(14): u=q/14; sm.append(tuple(.5*(2*a1[c]+(a2[c]-a0[c])*u+(2*a0[c]-5*a1[c]+4*a2[c]-a3[c])*u*u+(3*a1[c]-a0[c]-3*a2[c]+a3[c])*u**3) for c in(0,1)))
    rp=sm+[rp[-1]]; seg=[math.dist(a,b) for a,b in zip(rp,rp[1:])]; tot=sum(seg); cum=[0]
    for s in seg: cum.append(cum[-1]+s)
    def at(f):
        L=f*tot
        for i,s in enumerate(seg):
            if L<=cum[i+1]+1e-6: q=(L-cum[i])/s; a,b=rp[i],rp[i+1]; return a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))+90
        return *rp[-1],0
    # flight: list of [time, fraction]; 12 steps a second for the stop-motion feel
    fl=[(t(a),f) for a,f in J['fly']]; js=[]
    for (a,f),(b,g) in zip(fl,fl[1:]):
        n=max(1,round((b-a)*12))
        for i in range(n):
            fr=f+(g-f)*i/n; x,y,an=at(fr); js.append([round(a+i/12,3),round(fr,4),round(x,1),round(y,1),round(an+(1.5 if i%2 else -1.5),1)])
    x,y,an=at(fl[-1][1]); js.append([fl[-1][0],fl[-1][1],round(x,1),round(y,1),round(an,1)])
    tl.append('for(const f of '+json.dumps(js,separators=(',',':'))+'){tl.set("#rt",{strokeDashoffset:Math.round(1000*(1-f[1]))},f[0]);tl.set("#pl",{attr:{transform:`translate(${f[2]} ${f[3]}) rotate(${f[4]})`}},f[0]);}')
    pl=''
    for lo,la,n,dx,dy in J['places']:
        x,y=P(lo,la); pl+=f'<circle cx="{x}" cy="{y}" r="9" fill="#c9281e" stroke="#fffdf6" stroke-width="4"/><text x="{x+dx}" y="{y+dy}" font-size="34" fill="#1f1b1c" stroke="#fffdf6" stroke-width="7" paint-order="stroke">{n}</text>'
    for lo,la,n,sz in J['lands']: x,y=P(lo,la); pl+=f'<text x="{x}" y="{y}" font-size="{sz}" fill="#8f5f4c" text-anchor="middle" letter-spacing="6" opacity=".75">{n}</text>'
    grid=''.join(f'<path d="M{P(l,J['lat1'])[0]} -900V3700" stroke="#8f8066" stroke-width="1.5" opacity=".35"/>' for l in np.arange(J['lon0']-4,J['lon0']+44,120/J.get('k',60)))+''.join(f'<path d="M-900 {P(J['lon0'],l)[1]}H3500" stroke="#8f8066" stroke-width="1.5" opacity=".35"/>' for l in np.arange(J['lat1']-30,J['lat1']+8,60/J.get('k',60)))
    pts='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in rp)
    ring=''
    if 'ring' in J: x,y=P(*J['ring']['at']); ring=''.join(f'<circle class="rg" cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#c9281e" stroke-width="5" stroke-dasharray="14 12" opacity="0"/>' for r in(90,170,250)); a=t(J['ring']['t']); tl.append(f'tl.fromTo(".rg",{{opacity:0}},{{opacity:.8,duration:.1,stagger:.18}},{a});tl.to(".rg",{{opacity:.25,duration:.12,stagger:.12,repeat:9,yoyo:true}},{a+.7});')
    def cam(c): 
        x,y=P(c[1],c[2]); z=c[3]; return f'{{x:{540-x*z:.0f},y:{c[4]-y*z:.0f},scale:{z}}}'
    C=J['cam']; tl.append(f'tl.set("#mp",{cam(C[0])},0);')
    for c in C[1:]: tl.append(f'tl.to("#mp",{cam(c)[:-1]},duration:{c[5]},ease:"power2.inOut"}},{t(c[0])});')
    for i,p in enumerate(J.get('photos',[])):
        W,H=torn(p['src'] if 'src' in p else f'img/{k}_{p["img"]}.jpg',f'{out}/assets/p{i}.png',p['w'],i+3); a=t(p['t']); e=t(p['end']); r=p.get('rot',-3); fx={'left':(-1100,0),'right':(1100,0),'up':(0,2100)}[p.get('from','right')]
        h.append(f'<div id="ph{i}" class="ph" style="left:{p["x"]}px;top:{p["y"]}px;width:{W}px;height:{H}px"><img src="assets/p{i}.png"><i class="tp"></i><b class="cr" style="{"bottom:auto;top:44px" if "img" in p else ""}">{p.get("cr","AI ILLUSTRATION" if "img" in p else "REAL PHOTO")}</b></div>')
        tl.append(f'tl.set("#ph{i}",{{rotation:{r}}},0);' if a==0 else f'tl.fromTo("#ph{i}",{{x:{fx[0]},y:{fx[1]},rotation:{r+14},opacity:1}},{{x:0,y:0,rotation:{r},duration:.42,ease:"steps(5)"}},{a});')
        q=a+.5; s=1
        while q<e-.1: tl.append(f'tl.set("#ph{i}",{{rotation:{r+.45*s}}},{q:.2f});'); s=-s; q+=.25
        ox={'left':-1200,'right':1200,'down':0}[p.get('to','left')]; tl.append(f'tl.to("#ph{i}",{{x:{ox},y:{1900 if ox==0 else 60},rotation:{r-16},duration:.34,ease:"steps(4)"}},{e-.05:.2f});tl.set("#ph{i}",{{opacity:0}},{e+.32:.2f});')
    for i,x in enumerate(J['tags']):
        a=t(x['t']); e=t(x['end']); st=x.get('style','num'); r=x.get('rot',-4)
        h.append(f'<div id="tg{i}" class="tx {st}" style="left:{x["x"]}px;top:{x["y"]}px;font-size:{x.get("size",130)}px">{x["txt"]}</div>')
        tl.append((f'tl.set("#tg{i}",{{rotation:{r},opacity:1}},0);' if a==0 else f'tl.fromTo("#tg{i}",{{opacity:0,scale:{1.9 if st=="stamp" else .3},rotation:{r-10}}},{{opacity:1,scale:1,rotation:{r},duration:.25,ease:"steps(3)"}},{a});')+f'tl.set("#tg{i}",{{opacity:0}},{e});')
    for i,p in enumerate(J.get('films',[])):
        a=t(p['t']); e=t(p['end']); W,H,N,C=film(p['shots'],f'{out}/assets/f{i}',p['w'],i+11); w,hh=p['w'],round(p['w']*.75); rr=p.get('rot',-2)
        h.append(f'<div id="fl{i}" class="ph" style="left:{p["x"]}px;top:{p["y"]}px;width:{W}px;height:{H}px"><div id="fs{i}" style="position:absolute;left:26px;top:26px;width:{w}px;height:{hh}px;background:url(assets/f{i}.jpg) 0 0 no-repeat"></div><img src="assets/f{i}.png" style="position:absolute;left:0;top:0"><i class="tp"></i><b class="cr">{p.get("cr","REAL FILM")}</b></div>')
        nn=min(N,round((e-a)*12)+1); print('film',i,'needs',round((e-a)*12),'has',N); fj=[[round(a+q/12,3),-(q%C)*w,-(q//C)*hh] for q in range(nn)]; tl.append('for(const f of '+json.dumps(fj,separators=(',',':'))+f'){{tl.set("#fs{i}",{{backgroundPosition:f[1]+"px "+f[2]+"px"}},f[0]);}}')
        tl.append(f'tl.set("#fl{i}",{{rotation:{rr}}},0);' if a==0 else f'tl.fromTo("#fl{i}",{{opacity:0,scale:1.18,rotation:{rr+6}}},{{opacity:1,scale:1,rotation:{rr},duration:.25,ease:"steps(3)"}},{a});')
        tl.append(f'tl.set("#fl{i}",{{opacity:0}},{e});')
    lk=''.join(f'<path d="M'+'L'.join('%.1f %.1f'%P(*q) for q in L['pts'])+f'Z" fill="#b9c4c2" stroke="#8fa09e" stroke-width="2"/>' for L in J.get('lakes',[]))
    css='''@font-face{font-family:Anton;src:url(assets/anton.ttf)}#rt2{position:absolute;inset:0;overflow:hidden;background:#b9c4c2;font-family:Anton,sans-serif}#mp{position:absolute;left:0;top:0;width:2600px;height:2900px;transform-origin:0 0}#mp svg{overflow:visible}
#tex{position:absolute;inset:0;background:url(assets/paper.jpg);mix-blend-mode:multiply;opacity:.85}.ph{position:absolute;filter:drop-shadow(0 16px 14px rgba(20,10,5,.5))}.ph img{width:100%;height:100%;display:block}.tp{position:absolute;left:50%;top:-6px;width:170px;height:46px;margin-left:-85px;background:rgba(226,205,140,.82);transform:rotate(-3deg)}
.cr{position:absolute;left:44px;bottom:40px;font-weight:400;font-size:30px;color:#fffdf6;background:#1f1b1c;padding:4px 14px 7px}.tx{z-index:9;position:absolute;line-height:1.02;white-space:nowrap}.num{background:#fffdf6;color:#1f1b1c;padding:14px 30px 18px;box-shadow:0 10px 0 rgba(30,20,15,.28);clip-path:polygon(0 4%,12% 0,31% 5%,55% 1%,78% 5%,100% 0,99% 48%,100% 96%,80% 100%,58% 95%,33% 100%,14% 96%,1% 100%,0 55%)}.num b,.red b{color:#c9281e;font-weight:400}.red{background:#c9281e;color:#fffdf6;padding:12px 28px 16px;clip-path:polygon(0 0,100% 5%,98% 100%,2% 95%)}.stamp{color:#c9281e;border:12px solid #c9281e;padding:10px 26px 14px;border-radius:10px;background:rgba(255,253,246,.93)}'''
    H0=open(out+'/index.html').read(); head=H0[:H0.index('</style>')]; root=H0[H0.index('<body'):]; rt=re.sub(r'data-duration="[\d.]+"',f'data-duration="{d}"',re.search(r'<div id="root"[^>]*>',root).group(0))
    bod=f'<body>{rt}<div id="rt2" class="clip" data-start="0" data-duration="{d}" data-track-index="1"><div id="mp"><svg width="2600" height="2900" viewBox="0 0 2600 2900" font-family="Anton">{land}{lk}{grid}{ring}<path id="rt" d="{pts}" fill="none" stroke="#c9281e" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000"/>{pl}<g id="pl">{ICON.get(J.get('icon','plane'))}</g></svg></div><div id="tex"></div>'+''.join(h)+'</div></div><script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});'+'\n'.join(tl)+f'tl.set({{}},{{}},{d});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'
    open(out+'/index.html','w').write(head+css+'</style></head>'+bod)
    r=subprocess.run(['npx','-y','hyperframes','render','-o',f'/home/claude/ddgen/CO_{k}_raw.mp4'],cwd=out,capture_output=True,text=True); print(r.returncode,d,(r.stdout+r.stderr)[-500:] if r.returncode else '')
    ass=f'uhvid/{k}.ass' if os.path.exists(f'uhvid/{k}.ass') else f'uhout/{k}.ass'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/claude/ddgen/CO_{k}_raw.mp4','-i',wav,'-filter_complex',f'[0:v]ass={ass}[v];[1:a]adelay=150|150,apad=whole_dur={d},atrim=0:{d},loudnorm=I=-14:TP=-1.5:LRA=11[a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-ar','48000','-t',str(d),'-movflags','+faststart',f'/home/claude/ddgen/CO_{k}.mp4'],check=True)
ANT=subprocess.run("fc-list | grep -i anton | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip()
if __name__=='__main__':
    for k in sys.argv[1:]: go(k)
