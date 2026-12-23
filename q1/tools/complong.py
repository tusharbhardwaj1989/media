# python3 complong.py C1 [--still] : 16:9 compilation from finished Shorts' voices (vo/) + pictures (img/) and link voices (vol/C1_*.wav)
import sys,os,re,json,subprocess
sys.path.insert(0,'/home/claude/q1'); import uhauto; from num import conv
uhauto.T={}; [uhauto.T.update(json.load(open(f))) for f in('batch/uh_text.json','batch/dd_text.json','batch/long_text.json')]
UP=json.load(open('/home/claude/media/q1/up.json'))
O={'C1':'U55 U51 U07 U23 U57 U53 U65 U03','C2':'U44 U26 U30 U14 U54 U71 U80 U11','C3':'U04 U74 U12 U28 U18 U68 U62 U34 U50','C4':'U42 U58 U64 U69 U77 U32','C5':'U48 U60 U52 U59 U09 U73 U01','C6':'D38 D46 D37 D39 D53 D51 D50 D44'}
HEAD={'C1':('8 SECRETS','THE SOVIET UNION HID FOR DECADES'),'C2':('8 HISTORY FACTS','YOU LEARNED WRONG'),'C3':('9 STORIES','FROM INDIA\\NNOBODY TAUGHT YOU'),'C4':('6 TRICKS','THAT CHANGED WORLD WAR TWO'),'C5':('7 PEOPLE','WHO SAID NO'),'C6':('8 BIG DEALS','THAT WENT WRONG')}
W,H,F=1920,1080,30
tm=lambda s:f'{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}'
def chunks(tk,t,dur,mx):
    U=[];i=0
    for x,m in conv(tk): U.append((x,t[i]));i+=m
    ch=[];cur=[]
    for x,a in U:
        cur.append((x,a)); s=sum(len(q[0])+1 for q in cur)
        if s>=mx or re.search(r'[.?!]"?$',x) or (re.search(r'[,:;]$',x) and s>=mx*.55): ch.append(cur);cur=[]
    if cur: ch.append(cur)
    return [(c[0][1],ch[j+1][0][1] if j+1<len(ch) else dur,' '.join(q[0] for q in c)) for j,c in enumerate(ch)]
def ass(ev,dd):
    ac='&H002C8AE0' if dd else '&H002A3AD2'
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: N,Anton,230,{ac},{ac},&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,4,3,7,90,1030,50,1
Style: T,Anton,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,1,0,1,4,3,7,90,1030,330,1
Style: C,Inter,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,4,2,1,90,1030,90,1
Style: L,Inter,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,5,3,5,220,220,0,1
Style: B,Anton,190,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,2,0,1,6,4,8,100,100,150,1
Style: S,Anton,92,{ac},{ac},&H00000000,&H90000000,0,0,0,0,100,100,1,0,1,5,4,8,100,100,390,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+''.join(f"Dialogue: 0,{tm(a)},{tm(b)},{s},,0,0,0,,{x}\n" for a,b,s,x in ev)
def run(o,inp,fc,T,wav,wt):
    fc.append(f'[{len(inp)//2 if False else inp.count("-i")}:a]atrim=0:{wt},afade=t=out:st={max(0,wt-.06):.2f}:d=0.06,aresample=48000,adelay=200|200,apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo[a]')
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-i',wav,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','pcm_s16le',o],check=True)
def pic(k,i):
    if k[0]=='U': return f'img/{k}_{i}.jpg'
    f=f'cw/{k}_{i}.jpg'
    if not os.path.exists(f): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(4+6*i),'-i',f'/home/claude/ddgen/DD_{k}.mp4','-frames:v','1',f],check=True)
    return f
def link(o,wk,pk,dd,head=None):
    wav=f'vol/{wk}.wav'; tk,t,dur=uhauto.words(wk,wav); T=round((dur+.6)*F)/F; ev=[]
    if head: ev=[(0,T,'B',head[0]),(0,T,'S',head[1])]
    for a,b,x in chunks(tk,t,dur,46): ev.append((a+.2,max(b,a+.3)+.2,'L',(r'{\pos(960,820)}' if head else '')+x))
    if dd:
        ev=[(x,y,'C' if False else z,t.replace('{\\pos(960,820)}',r'{\pos(960,760)\fs76}') if head else r'{\fs84}'+t) if z=='L' else (x,y,z,t) for x,y,z,t in ev]
        open(o+'.ass','w').write(ass(ev,dd)); run(o+'.mkv',[],[f"color=c=0x141a26:s={W}x{H}:r={F}:d={T},drawgrid=w=80:h=80:t=2:c=white@0.04,format=yuv420p,ass={o}.ass[v]"],T,wav,dur); return T
    open(o+'.ass','w').write(ass(ev,dd)); n=len(pk); d=round(T*F/n); inp=[];fc=[]
    for j,p in enumerate(pk):
        dj=d if j<n-1 else round(T*F)-d*(n-1); inp+=['-i',p]
        fc.append(f"[{j}:v]scale=1920:-2,crop=1920:1080,boxblur=14:2,eq=brightness=-0.2,scale=2400:1350,zoompan=z='1+0.06*on/{dj}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={dj}:s={W}x{H}:fps={F},setsar=1[p{j}]")
    fc.append(''.join(f'[p{j}]' for j in range(n))+f'concat=n={n}:v=1:a=0,format=yuv420p,ass={o}.ass[v]'); run(o+'.mkv',inp,fc,T,wav,dur); return T
def story(o,k,num,dd):
    wav=f'vo/{k}.wav'; tk,t,dur=uhauto.words(k,wav); txt=uhauto.T[k]; S=re.split(r'(?<=[.?!])\s+(?=[A-Z])',txt)
    e=next(i for i,s in enumerate(S) if s.startswith('This explains the deal')) if dd else len(S)
    keep=S[:e-1]; assert S[e-1].endswith('?'),(k,S[e-1]); n=sum(len(s.split()) for s in keep); end=t[n]-.08; tk,t=tk[:n],t[:n]
    T=round((end+.75)*F)/F; ttl=UP[k]['title'].upper(); ev=[(0,T,'N',str(num)),(0,T,'T',ttl)]
    for a,b,x in chunks(tk,t,end,40): ev.append((a+.2,min(T,max(b,a+.3)+.2),'C',x))
    open(o+'.ass','w').write(ass(ev,dd)); inp=[];fc=[]; tot=round(T*F)
    if dd:
        inp=['-i',f'/home/claude/ddgen/DD_{k}.mp4']; fc=[f"color=c=0x141a26:s={W}x{H}:r={F}:d={T}[bg];[0:v]crop=900:1013:90:270,scale=960:1080,setsar=1,trim=0:{end-.05:.2f},tpad=stop_mode=clone:stop_duration=5,trim=0:{T},setpts=PTS-STARTPTS[c];[bg][c]overlay=960:0,format=yuv420p,ass={o}.ass[v]"]
    else:
        st=[t[i+1] for i,w in enumerate(tk[:-1]) if re.search(r'[.?!]$',w)]; cut=[0]
        for q in(.25,.5,.75):
            c=min(st,key=lambda z:abs(z-T*q)); cut.append(c if c>cut[-1]+2 else max(T*q,cut[-1]+2))
        fr=[round(c*F) for c in cut]+[tot]
        for i in range(4):
            d=fr[i+1]-fr[i]; inp+=['-i',f'img/{k}_{i}.jpg']; z=f"1+0.09*on/{d}" if i%2==0 else f"1.11-0.09*on/{d}"
            fc.append(f"[{i}:v]split[a{i}][b{i}];[a{i}]scale=960:-2,crop=960:1080,boxblur=16:2,eq=brightness=-0.32,setsar=1,loop=loop={d-1}:size=1,setpts=N/{F}/TB,fps={F}[l{i}];[b{i}]scale=1440:2560:flags=bicubic,crop=1440:1620:0:360,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={d}:s=960x1080:fps={F},setsar=1[r{i}];[l{i}][r{i}]hstack[s{i}]")
        fc.append(''.join(f'[s{i}]' for i in range(4))+f'concat=n=4:v=1:a=0,format=yuv420p,ass={o}.ass[v]')
    run(o+'.mkv',inp,fc,T,wav,end); return T
def go(c):
    os.makedirs('cw',exist_ok=True); os.makedirs('cout',exist_ok=True); L=O[c].split(); dd=c=='C6'; seg=[];st=[];d=0
    def add(o,T):
        nonlocal d; seg.append(o+'.mkv'); d+=T
    o=f'cw/{c}_open'; add(o,link(o,f'{c}_open',[pic(k,1) for k in L[:4]],dd,HEAD[c]))
    for i,k in enumerate(L):
        st.append(d); o=f'cw/{c}_{k}'; add(o,story(o,k,i+1,dd))
        if i<len(L)-1: o=f'cw/{c}_{k}_l'; add(o,link(o,f'{c}_{k}',[pic(L[i+1],0)],dd))
    o=f'cw/{c}_close'; add(o,link(o,f'{c}_close',[pic(L[-1],3 if not dd else 2),pic(L[0],2)],dd))
    open(f'cw/{c}.txt','w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in seg))
    dr="aevalsrc='0.10*sin(2*PI*55*t)*(0.7+0.3*sin(2*PI*0.05*t))+0.06*sin(2*PI*82.4*t)*(0.6+0.4*sin(2*PI*0.07*t+1))+0.035*sin(2*PI*110.3*t)*(0.5+0.5*sin(2*PI*0.03*t+2))':s=48000:d=%d"%(d+2)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'cw/{c}.txt','-f','lavfi','-i',dr,'-filter_complex',f'[1:a]lowpass=f=300,volume=0.16,afade=t=in:d=3,afade=t=out:st={d-4:.1f}:d=4,aformat=channel_layouts=stereo[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'cout/{c}.mp4'],check=True)
    json.dump({'starts':st,'titles':[UP[k]['title'] for k in L],'total':d},open(f'cout/{c}.json','w')); print(c,round(d),'s',[f"{int(x//60)}:{int(x%60):02d}" for x in st],flush=True)
if __name__=='__main__': go(sys.argv[1])
