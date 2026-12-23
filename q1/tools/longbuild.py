# python3 longbuild.py UL1 : 16:9 long history video from vol/<v>_<n>.wav + limg/<v>_<n>_<i>.jpg
import sys,os,re,json,subprocess
sys.path.insert(0,'/home/claude/uhb'); import uhbuild, uhauto
from num import conv
uhauto.T=json.load(open('batch/long_text.json'))
TT={'UL1':['Two Days Late','The Perfect Stranger','Two Words That Broke the Map','The City That Had to Go Somewhere','The Secret in the Drawer','The Fee He Would Not Take'],
'UL2':['The Word on the Wall','The Submarine That Could Not Hear','The Version He Told Himself','Five Missiles','The Letter That Went Missing','What Stopped It'],
'UL3':['The Most Famous Fake','The Man in the Bandage','The Prime Minister Leaves by Car','The Shot That Hit Nothing','The Walkout','Making the Memory']}
W,H,F=1920,1080,30
def chap(v,n):
    k=f'{v}_{n}'; wav=f'vol/{k}.wav'; tk,t,dur=uhauto.words(k,wav); O=0.35; tot=round((dur+0.9)*F); T=tot/F
    imgs=[];i=1
    while os.path.exists(f'limg/{k}_{i}.jpg'): imgs.append(f'limg/{k}_{i}.jpg'); i+=1
    U=[];i=0
    for x,m in conv(tk): U.append((x,t[i]));i+=m
    ch=[];cur=[]
    for x,a in U:
        cur.append((x,a)); s=sum(len(q[0])+1 for q in cur)
        if s>=34 or re.search(r'[.?!]$',x) or (re.search(r'[,:;]$',x) and s>=18): ch.append(cur);cur=[]
    if cur: ch.append(cur)
    A=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Inter,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,4,2,2,200,200,64,1
Style: H,Anton,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,1,0,1,5,3,7,80,80,70,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    if n>1: A+=f"Dialogue: 0,{uhbuild.t(0.2)},{uhbuild.t(4.2)},H,,0,0,0,,{{\\fad(250,350)}}{TT[v][n-1].upper()}\n"
    caps=[]
    for j,c in enumerate(ch):
        a=c[0][1]+O; b=(ch[j+1][0][1]+O) if j+1<len(ch) else dur+O
        A+=f"Dialogue: 0,{uhbuild.t(a)},{uhbuild.t(max(b,a+.3))},C,,0,0,0,,{' '.join(q[0] for q in c)}\n"; caps.append(a)
    os.makedirs('lout',exist_ok=True); open(f'lout/{k}.ass','w').write(A)
    ns=len(imgs)*2; ends=[c for c in caps[1:]]; cut=[0]
    for j in range(1,ns):
        g=T*j/ns; c=min(ends,key=lambda e:abs(e-g)); c=c if abs(c-g)<T/ns*.6 and c>cut[-1]+2 else max(g,cut[-1]+2); cut.append(c)
    fr=[round(c*F) for c in cut]+[tot]; inp=[];fc=[]
    for s in range(ns):
        d=fr[s+1]-fr[s]; im=imgs[s//2]; inp+=['-i',im]
        if s%2==0: z=f"1+0.07*on/{d}";x='iw/2-iw/zoom/2';y='ih/2-ih/zoom/2'
        else: z=f"1.32-0.06*on/{d}";x='iw-iw/zoom';y='ih-ih/zoom'
        fc.append(f"[{s}:v]scale=2880:1620:flags=bicubic,zoompan=z='{z}':x='{x}':y='{y}':d={d}:s={W}x{H}:fps={F},setsar=1[v{s}]")
    fc.append(''.join(f'[v{s}]' for s in range(ns))+f'concat=n={ns}:v=1:a=0,format=yuv420p,ass=lout/{k}.ass[v]')
    fc.append(f'[{ns}:a]aresample=48000,adelay=350|350,apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo[a]')
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-i',wav,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','pcm_s16le',f'lout/{k}.mkv'],check=True)
    print(k,round(T,1),len(imgs),'pics',flush=True); return T
def go(v,only=None):
    if only: chap(v,int(only)); return
    st=[];d=0
    for n in range(1,7): st.append(d); d+=chap(v,n)
    open(f'lout/{v}.txt','w').write(''.join(f"file '{v}_{n}.mkv'\n" for n in range(1,7)))
    # low quiet drone (original, synthesised) under the voice
    dr="aevalsrc='0.10*sin(2*PI*55*t)*(0.7+0.3*sin(2*PI*0.05*t))+0.06*sin(2*PI*82.4*t)*(0.6+0.4*sin(2*PI*0.07*t+1))+0.035*sin(2*PI*110.3*t)*(0.5+0.5*sin(2*PI*0.03*t+2))':s=48000:d=%d"%(d+2)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'lout/{v}.txt','-f','lavfi','-i',dr,'-filter_complex',f'[1:a]lowpass=f=300,volume=0.16,afade=t=in:d=3,afade=t=out:st={d-4}:d=4,aformat=channel_layouts=stereo[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'lout/{v}.mp4'],check=True)
    json.dump({'starts':st,'titles':TT[v],'total':d},open(f'lout/{v}.json','w')); print(v,round(d),'s',[f"{int(x//60)}:{int(x%60):02d} {y}" for x,y in zip(st,TT[v])])
if __name__=='__main__': go(*sys.argv[1:])
