# python3 uhauto.py U01 [U02 ...]: build Uneasy History Shorts from vo/<id>.wav + img/<id>_0..3.jpg, then add the outro
import sys,json,re,subprocess,difflib,os
sys.path.insert(0,'/home/claude/uhb'); import uhbuild
from num import conv
T=json.load(open('/home/claude/q1/batch/uh_text.json')); O=0.15; W,H,F=1080,1920,30
N=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
def words(k,wav):
    out=subprocess.run(['python3','/home/claude/dds/seg.py',wav],capture_output=True,text=True).stdout; A=[]
    for l in out.splitlines():
        m=re.match(r'\s*([\d.]+)-\s*([\d.]+)\s+(.*)',l)
        if m:
            a,b=float(m[1]),float(m[2]); ws=N(m[3]); L=[len(w)+2 for w in ws]; s=sum(L) or 1; c=0
            for w,n in zip(ws,L): A.append((w,a+(b-a)*c/s)); c+=n
    tk=T[k].split(); full=[];own=[]
    for i,t in enumerate(tk):
        for w in N(t): full.append(w);own.append(i)
    pos={}
    for x,y,n in difflib.SequenceMatcher(None,full,[w for w,_ in A],autojunk=False).get_matching_blocks():
        for j in range(n): pos.setdefault(own[x+j],A[y+j][1])
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav],capture_output=True,text=True).stdout)
    # fill gaps by interpolation
    ks=sorted(pos); t=[]
    for i in range(len(tk)):
        if i in pos: t.append(pos[i]);continue
        lo=max([q for q in ks if q<i],default=None); hi=min([q for q in ks if q>i],default=None)
        a,ia=(pos[lo],lo) if lo is not None else (0,0); b,ib=(pos[hi],hi) if hi is not None else (dur,len(tk))
        t.append(a+(b-a)*(i-ia)/max(1,ib-ia))
    for i in range(1,len(t)): t[i]=max(t[i],t[i-1]+0.02)
    return tk,t,dur
def go(k):
    wav=f'vo/{k}.wav'; tk,t,dur=words(k,wav); total=round(dur+O+0.45,2)
    U=[];i=0
    for x,n in conv(tk): U.append((x,t[i],i));i+=n
    chunks=[];cur=[]
    for x,a,i in U:
        cur.append((x,a))
        if len(cur)>=4 or re.search(r'[.?!:,]$',x) and (len(cur)>=2 or re.search(r'[.?!]$',x)) or sum(len(q[0])+1 for q in cur)>=20: chunks.append(cur);cur=[]
    if cur: chunks.append(cur)
    caps=[]
    for j,c in enumerate(chunks):
        a=c[0][1]+O; b=(chunks[j+1][0][1]+O) if j+1<len(chunks) else dur+O
        s=' '.join(q[0] for q in c); s=re.sub(r'[.,:;]+$','',s).upper().replace("’","'"); caps.append((round(a,2),round(max(b,a+0.25),2),s))
    starts=[t[i+1]+O for i,w in enumerate(tk[:-1]) if re.search(r'[.?!]$',w)]
    cut=[0]
    for q in(.25,.5,.75):
        c=min(starts,key=lambda e:abs(e-total*q)); cut.append(c if c>cut[-1]+2 else max(total*q,cut[-1]+2))
    cut.append(total); cs=[c[0] for c in caps]; shots=[]
    for i in range(4):
        a,b=cut[i],cut[i+1]; m=min([c for c in cs if a+1.5<c<b-1.5] or [(a+b)/2],key=lambda e:abs(e-(a+b)/2)); shots+=[(i,a,m,0),(i,m,b,1)]
    ass=open('/home/claude/uhb/uhbuild.py').read(); hd=ass[ass.index('[Script Info]'):ass.index('\n"""\n',ass.index('[Script Info]'))].replace('{W}','1080').replace('{H}','1920').replace("Anton,96,","Anton,120,")
    A=hd+'\n'
    for a,b,x in caps: A+=f"Dialogue: 0,{uhbuild.t(a)},{uhbuild.t(b)},C,,0,0,0,,{{\\fscx90\\fscy90\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    os.makedirs('uhout',exist_ok=True); out=f'uhout/{k}'; open(out+'.ass','w').write(A)
    inp=[];fc=[];fr=0;tot=round(total*F)
    for n,(i,a,b,z) in enumerate(shots):
        e=round(b*F) if n<7 else tot; d=e-fr; fr=e
        inp+=['-i',f'img/{k}_{i}.jpg']
        if z==0: zz=f"1+0.10*on/{d}";x='iw/2-iw/zoom/2';y='ih/2-ih/zoom/2'
        else: zz=f"1.34-0.08*on/{d}";x='iw-iw/zoom';y='ih-ih/zoom'
        fc.append(f"[{n}:v]scale=1620:2880:flags=bicubic,zoompan=z='{zz}':x='{x}':y='{y}':d={d}:s={W}x{H}:fps={F},setsar=1[v{n}]")
    fc.append(''.join(f'[v{n}]' for n in range(8))+f'concat=n=8:v=1:a=0,format=yuv420p,ass={out}.ass[v]')
    fc.append(f'[8:a]adelay=150|150,apad=whole_dur={total},atrim=0:{total},loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-i',wav,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out+'.mp4'],check=True)
    print(k,total,'s',len(caps),'caps')
if __name__=='__main__':
    for k in sys.argv[1:]: go(k)
