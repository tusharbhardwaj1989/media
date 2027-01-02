# real film over parts of a finished history Short, captions redrawn there. python3 filmover.py : U07 with the 1961 newsreel
import sys,re,subprocess
sys.path.insert(0,'/home/claude/uhb');import uhbuild,uhauto
from num import conv
k='U07';O=.15;SRC='/home/claude/media/q1/v2/UH_U07.mp4';FILM='arch/gagarin.ogv';OUT='/home/claude/media/q1/v3/UH_U07_film.mp4';LAB='REAL FILM · MOSCOW, APRIL 1961'
tk,t,dur=uhauto.words(k,f'vo/{k}.wav');w=lambda s,n=0:[t[i]+O for i,x in enumerate(tk) if x==s][n]
# [start, end, film second, centre x (0-1), top y, height (fraction of the frame)]
S=[[0,w('on'),35.0,.46,.10,.84],[w('and'),w('The',1),9.6,.43,.02,.94],[w('The',1),w('had'),14.9,.50,.02,.94],[w('had'),w('In'),20.0,.27,.02,.94],[w('Officials'),w('So',1),40.6,.55,.10,.84],[w('So',1),w('The',2),57.5,.50,.02,.94],[w('The',2),w('Harmless'),65.6,.62,.02,.94]]
U=[];i=0
for x,n in conv(tk): U.append((x,t[i]));i+=n
ch=[];cur=[]
for x,a in U:
    cur.append((x,a))
    if len(cur)>=4 or re.search(r'[.?!:,]$',x) and (len(cur)>=2 or re.search(r'[.?!]$',x)) or sum(len(q[0])+1 for q in cur)>=20: ch.append(cur);cur=[]
if cur: ch.append(cur)
a=open('/home/claude/uhb/uhbuild.py').read();hd=a[a.index('[Script Info]'):a.index('\n"""\n',a.index('[Script Info]'))].replace('{W}','1080').replace('{H}','1920')+'\n'
for j,c in enumerate(ch):
    x=c[0][1]+O;y=ch[j+1][0][1]+O if j+1<len(ch) else dur+O;s=re.sub(r'[.,:;]+$','',' '.join(q[0] for q in c)).upper();y=max(y,x+.25)
    for b,e in [(r[0],r[1]) for r in S]:
        p,q=max(x,b),min(y,e)
        if q-p>.03: hd+=f"Dialogue: 0,{uhbuild.t(p)},{uhbuild.t(q)},C,,0,0,0,,{s}\n"
open('arch/u07.ass','w').write(hd)
inp=['-i',SRC];fc=[];last='0:v'
for n,(b,e,f,cx,ty,hh) in enumerate(S):
    d=e-b;inp+=['-ss',f'{f}','-t',f'{d+.3:.2f}','-i',FILM];W=720;H=480;ch_=round(H*hh);cw=round(ch_*9/16);x=min(max(round(cx*W-cw/2),0),W-cw)
    tag=f"drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf:text='{LAB}':fontsize=34:fontcolor=black:box=1:boxcolor=0xF5B82E:boxborderw=14:x=60:y=230,setpts=PTS-STARTPTS+{b:.3f}/TB,format=yuv420p[f{n}]"
    if n<2: fc.append(f"[{n+1}:v]fps=30,crop={cw}:{ch_}:{x}:{round(ty*H)},hqdn3d=3:2:4:3,scale=1188:2112:flags=lanczos,crop=1080:1920:54+30*sin(t/3):96,unsharp=5:5:.5,eq=contrast=1.06,{tag}")
    else:
        sw=round(ch_*1.0);x=min(max(round(cx*W-sw/2),10),W-10-sw)
        fc.append(f"[{n+1}:v]fps=30,split[p{n}][q{n}];[p{n}]crop={sw}:{ch_}:{x}:{round(ty*H)},hqdn3d=2:1:3:3,scale=1134:1134:flags=lanczos,crop=1080:1080:27+20*sin(t/2):27,unsharp=5:5:.4[pp{n}];[q{n}]crop=240:426:240:20,scale=135:240,gblur=sigma=8,scale=1080:1920,eq=brightness=-.25[qq{n}];[qq{n}][pp{n}]overlay=0:170,{tag}")
    fc.append(f"[{last}][f{n}]overlay=eof_action=pass:enable='between(t,{b:.3f},{e-.02:.3f})'[o{n}]");last=f'o{n}'
fc.append(f"[{last}]ass=arch/u07.ass[v]")
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[v]','-map','0:a','-c:v','libx264','-preset','medium','-crf','20','-c:a','copy','-movflags','+faststart',OUT],check=True);print([[round(q,2) for q in r] for r in S])
