import sys,json,re,subprocess,difflib,os
sys.path.insert(0,'/home/claude/ddgen'); from gen import C
O=0.15
N=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
def sent_times(text,wav):
    o=subprocess.run(['python3','/home/claude/dds/seg.py',wav],capture_output=True,text=True).stdout
    W=[]
    for l in o.splitlines():
        m=re.match(r'\s*([\d.]+)-\s*([\d.]+)\s+(.*)',l)
        if not m: continue
        a,b=float(m[1]),float(m[2]);ws=N(m[3])
        for i,w in enumerate(ws): W.append((w,a+(b-a)*i/max(1,len(ws))))
    S=re.split(r'(?<=[.?!:])\s+(?=[A-Z])',text)
    full=[];st=[]
    for s in S: st.append(len(full));full+=N(s)
    pos={}
    for x,y,n in difflib.SequenceMatcher(None,full,[w for w,_ in W],autojunk=False).get_matching_blocks():
        for j in range(n): pos[x+j]=y+j
    T=[]
    for b in st:
        k=next((x for x in range(b,min(b+10,len(full))) if x in pos),None)
        t=W[pos[k]][1]-0.28*(k-b) if k is not None else (T[-1]+2 if T else 0)
        T.append(max(0,t if T else 0))
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav],capture_output=True,text=True).stdout)
    return S,T,dur
def fit(txt,base,width,cw=0.56):
    longest=max(len(x) for x in txt.split()) if txt else 1
    return base
def make(key,text,wav,src,spec,out):
    S,TT,dur=sent_times(text,wav); d=round(dur+O+0.5,2); c=C('dd-'+key.lower(),d,'Source: '+src)
    t=lambda i:round(TT[i]+O,2) if i<len(TT) else d
    disc=next(i for i,s in enumerate(S) if s.startswith('This explains the deal'))
    scenes=[]
    for l in spec.strip().split('\n'):
        a,cap,els=[x.strip() for x in l.split('|',2)]
        scenes.append((int(a),cap,[e.strip() for e in els.split(';;')]))
    for n,(i,cap,els) in enumerate(scenes):
        t0=0 if n==0 else t(i); t1=t(scenes[n+1][0]) if n+1<len(scenes) else d
        L=round(t1-t0,2); y=390; k=len(els); nc=sum(e[:2]=='C:' for e in els); cp=nc>=3 or (nc==2 and any(e[:2]=='N:' for e in els))
        for j,e in enumerate(els):
            at=round(t0+min(j*0.9,max(0,L-1.2)*j/max(1,k)),2); D=round(t1-at,2); ty,_,v=e.partition(':')
            if ty=='B':
                fs=92 if len(v)<=16 else 80 if len(v)<=34 else 66
                x=c.el(at,D,v,'h1',f'top:{y}px;font-size:{fs}px'); c.pop(x,at) if n or j else c.pop(x,0,'punch'); lines=-(-len(v)*fs*0.52//780); y+=int(lines*fs*1.12)+50
            elif ty=='N':
                fr,to,pre,suf,dec=(v.split(':')+['','','','0'])[:5]; dec=int(dec or 0); big=pre+format(float(to),f',.{dec}f')+suf
                fs=min(170,int(800/(0.61*len(big)))); x=c.el(at,D,big,'mono',f'left:110px;top:{y}px;font-size:{fs}px;white-space:nowrap;font-weight:700;color:var(--red)')
                c.count(x,at+0.1,float(fr),float(to),f'"{pre}"+X.toLocaleString("en-IN",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suf}"',min(1.2,D*0.5)); y+=int(fs*1.2)+20
            elif ty=='C':
                h,_,val=v.partition('=')
                if cp:
                    x=c.el(at,D,f'<h4 style="font-size:24px">{h}</h4><div class="v" style="font-size:40px">{val}</div>','card',f'top:{y}px;padding:12px 30px'); c.pop(x,at,'card'); y+=85+49*(-(-len(val)//27)); continue
                fs=52 if len(val)<=26 else 44
                x=c.el(at,D,f'<h4>{h}</h4><div class="v" style="font-size:{fs}px">{val}</div>','card',f'top:{y}px'); c.pop(x,at,'card'); nl=-(-len(val)//(20 if fs==52 else 23)); y+=95+int(nl*fs*1.22)+35
            elif ty=='S':
                fs=min(56,int(760/(0.62*len(v)))); x=c.el(at,D,v,'stamp',f'left:100px;top:{y+20}px;font-size:{fs}px'); c.pop(x,at,'stamp'); y+=150
            elif ty=='P':
                p,la,lb=(re.split(r':(?! )',v,maxsplit=2)+[''])[:3]; p=float(p)
                c.el(at,D,la,'lbl',f'top:{y}px;font-size:34px'); 
                a=c.el(at,D,f'<div id="p{n}{j}a" class="barfill" style="width:{p}%;background:var(--red)"></div><div id="p{n}{j}b" class="barfill" style="left:{p}%;width:{100-p}%;background:var(--mute)"></div>','barbox',f'top:{y+55}px'); c.bar(f'p{n}{j}a',at+0.1,0,1,0.8); c.bar(f'p{n}{j}b',at+0.8,0,1,0.5)
                if lb: c.el(at,D,lb,'lbl',f'top:{y+190}px;font-size:34px')
                y+=270
            elif ty=='V':
                rows=[r.split('=') for r in v.split(',,')]; mx=max(float(r[1]) for r in rows)
                for q,(lab,val,show) in enumerate(rows):
                    c.el(at,D,lab,'rowlbl',f'top:{y}px;font-size:36px'); w=max(20,int(700*float(val)/mx)); col='var(--red)' if q==0 else 'var(--tata)'
                    b=c.el(at,D,'','rowbar',f'top:{y+52}px;width:{w}px;background:{col}'); c.bar(b,round(at+0.1+q*0.4,2),0,1,0.8)
                    (w<=26.4*len(show)+50 and 140+w+26.4*len(show)>1040) and print('  WIDE BAR',key,show); x=c.el(round(at+0.5+q*0.4,2),round(D-0.5-q*0.4,2),show,'rowval',f'left:140px;top:{y+58}px;color:#fff' if w>26.4*len(show)+50 else f'left:{140+w}px;top:{y+58}px'); y+=150
        if len(cap)>36: print('  LONG CAP',key,cap)
        c.cap(t0,t1 if n+1<len(scenes) else round(d-0.3,2),cap)
        if y>1010: print('  OVERFLOW',key,'scene',n,y)
    e=c.el(t(disc),round(d-t(disc),2),'This explains the deal. It is not a recommendation.','disc','top:930px'); c.pop(e,t(disc))
    c.write(out,wav); print(key,d,'s',len(scenes),'scenes'); return d
