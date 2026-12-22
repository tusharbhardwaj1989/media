import sys,json,subprocess,re,difflib,os
# split.py wav out_dir text.json ID ID ... : cut one recording into its scripts and check every word
sys.argv, a = sys.argv, sys.argv[1:]
wav,out,tj,ids=a[0],a[1],a[2],a[3:]
T=json.load(open(tj))
o=subprocess.run(['python3','/home/claude/dds/seg.py',wav],capture_output=True,text=True).stdout
S=[]
for l in o.splitlines():
    m=re.match(r'\s*([\d.]+)-\s*([\d.]+)\s+(.*)',l)
    if m:S.append((float(m[1]),float(m[2]),m[3]))
N=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
asr=[];
for i,(b,e,t) in enumerate(S):
    for w in N(t): asr.append((w,i))
full=[];bd=[]
for k in ids: bd.append(len(full)); full+=N(T[k])
sm=difflib.SequenceMatcher(None,full,[w for w,_ in asr],autojunk=False)
pos={}
for x,y,n in sm.get_matching_blocks():
    for j in range(n): pos[x+j]=y+j
cuts=[0.0]
sd=subprocess.run(['ffmpeg','-hide_banner','-i',wav,'-af','silencedetect=n=-35dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
SL=list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)',sd)],[float(x) for x in re.findall(r'silence_end: ([\d.]+)',sd)]))
def snap(e):
    c=[(b-a-0.35*abs((a+b)/2-e),(a+b)/2) for a,b in SL if abs((a+b)/2-e)<1.6]
    return max(c)[1] if c else e
for b in bd[1:]:
    j=next(pos[x] for x in range(b,b+12) if x in pos); si=asr[j][1]; 
    q=0
    while j-q-1>=0 and asr[j-q-1][1]==si: q+=1
    n=sum(1 for w,i in asr if i==si); cuts.append(snap(S[si][0]+(S[si][1]-S[si][0])*q/max(1,n)))
cuts.append(None)
for n,k in enumerate(ids):
    st,en=cuts[n],cuts[n+1]
    cmd=['ffmpeg','-v','error','-y','-i',wav,'-ss',f'{max(0,st-0.03):.2f}']+(['-to',f'{en-0.03:.2f}'] if en else [])
    f=f'{out}/{k}.wav'
    subprocess.run(cmd+['-af','silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse',f],check=True)
    o2=subprocess.run(['python3','/home/claude/dds/seg.py',f],capture_output=True,text=True).stdout
    S2=[(float(m[1]),float(m[2]),m[3]) for m in (re.match(r'\s*([\d.]+)-\s*([\d.]+)\s+(.*)',l) for l in o2.splitlines()) if m]
    ex=N(T[k]); got=[w for x in S2 for w in N(x[2])]
    m=difflib.SequenceMatcher(None,ex,got,autojunk=False)
    d=[(' '.join(ex[a:b]),' '.join(got[c:e])) for t,a,b,c,e in m.get_opcodes() if t!='equal']
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    json.dump(S2,open(f'{out}/{k}.json','w'))
    print(k,f'{dur:.1f}s ratio {m.ratio():.2f}',d,flush=True)
