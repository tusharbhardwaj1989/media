# python3 n1build.py [voice dir] : Cuba long video from <dir>/N1_<n>.wav + n1pic cards; a file dl4pic/over/<card>.jpg replaces a card
import sys,os,re,json,subprocess
sys.path.insert(0,'/home/claude/uhb'); import uhbuild, uhauto
from num import conv
VO=sys.argv[1] if len(sys.argv)>1 else 'vol'; ONLY=[int(x) for x in sys.argv[2:]] or range(1,7)
J=json.load(open('/home/claude/media/q1/long_new.json')); uhauto.T=J; K=json.load(open('dl4pic/cards.json')); F=30; O=0.35
TT=['The Page Nobody Expected','Buy Long, Sell Short','The Man With the Votes','Six Weeks','The Second Chance','What Was Left']
os.makedirs('lout',exist_ok=True)
def chap(n):
    k=f'DL4_{n}'; wav=f'{VO}/{k}.wav'
    if os.environ.get('REDO') and str(n) not in os.environ['REDO'].split(',') and os.path.exists(f'lout/{k}.mkv'): return round(float(subprocess.run(['ffprobe','-v','error','-show_entries','stream=duration:format=duration','-of','csv=p=0',f'lout/{k}.mkv'],capture_output=True,text=True).stdout.split()[-1])*F)/F
    tk,t,dur=uhauto.words(k,wav); tot=round((dur+0.7)*F); T=tot/F
    txt=J[k]; C=[c for c in K if c['ch']==n]; cut=[]
    for c in C:
        p=max(txt.find(c['s']) if c['s'] not in('@start','No.') else c['pos'],0); cut.append(0 if not cut else round((t[len(txt[:p].split())]+O-0.08)*F))
    for i in range(1,len(cut)): cut[i]=max(cut[i],cut[i-1]+18)
    cut.append(tot); U=[];i=0
    for x,m in conv(tk): U.append((x,t[i]));i+=m
    ch=[];cur=[]
    for x,a in U:
        cur.append((x,a)); s=sum(len(q[0])+1 for q in cur)
        if s>=34 or re.search(r'[.?!]$',x) or (re.search(r'[,:;]$',x) and s>=18): ch.append(cur);cur=[]
    if cur: ch.append(cur)
    A="[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: C,Inter,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,4,2,2,200,200,70,1\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    for j,c in enumerate(ch):
        a=c[0][1]+O; b=(ch[j+1][0][1]+O) if j+1<len(ch) else dur+O
        A+=f"Dialogue: 0,{uhbuild.t(a)},{uhbuild.t(max(b,a+.3))},C,,0,0,0,,{' '.join(q[0] for q in c)}\n"
    open(f'lout/{k}.ass','w').write(A); parts=[]
    for i,c in enumerate(C):
        d=cut[i+1]-cut[i]; im=f"dl4pic/over/{c['name']}.jpg"; real=os.path.exists(im); im=im if real else f"dl4pic/out/{c['name']}.jpg"; o=f"lout/{c['name']}.mkv"; z=f"1+{0.09 if real else 0.03}*on/{d}"
        if c.get('clip'):
            subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate',str(F),'-i',im,'-stream_loop','-1','-i',f"dl4pic/cl/{c['clip']}.mp4",'-filter_complex',f"[1:v]trim=start=0.6,setpts=PTS-STARTPTS,fps={F},scale=607:1080,crop=607:900:0:90[c];[0:v][c]overlay=1313:0,format=yuv420p[v]",'-map','[v]','-an','-frames:v',str(d),'-r',str(F),'-c:v','libx264','-preset','veryfast','-crf','18',o],check=True); parts.append(o); continue
        subprocess.run(['ffmpeg','-v','error','-y','-i',im,'-vf',f"scale=3840:2160:force_original_aspect_ratio=increase:flags=bicubic,crop=3840:2160,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={d}:s=1920x1080:fps={F},format=yuv420p",'-frames:v',str(d),'-c:v','libx264','-preset','ultrafast','-crf','12',o],check=True); parts.append(o)
    open(f'lout/{k}.txt','w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'lout/{k}.txt','-i',wav,'-filter_complex',f'[0:v]ass=lout/{k}.ass[v];[1:a]aresample=48000,adelay=350|350,apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo[a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','pcm_s16le',f'lout/{k}.mkv'],check=True)
    for p in parts: os.remove(p)
    print(k,round(T,1),len(C),'cards, longest',round(max(b-a for a,b in zip(cut,cut[1:]))/F,1),'s',flush=True); return T
st=[];d=0
for n in ONLY: st.append(d); d+=chap(n)
open('lout/DL4.txt','w').write(''.join(f"file 'DL4_{n}.mkv'\n" for n in ONLY))
dr="aevalsrc='0.10*sin(2*PI*55*t)*(0.7+0.3*sin(2*PI*0.05*t))+0.06*sin(2*PI*82.4*t)*(0.6+0.4*sin(2*PI*0.07*t+1))+0.035*sin(2*PI*110.3*t)*(0.5+0.5*sin(2*PI*0.03*t+2))':s=48000:d=%d"%(d+2)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','lout/DL4.txt','-f','lavfi','-i',dr,'-filter_complex',f'[1:a]lowpass=f=300,volume=0.16,afade=t=in:d=3,afade=t=out:st={d-4}:d=4,aformat=channel_layouts=stereo[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','lout/DL4.mp4'],check=True)
print('\n'.join(f"{int(x//60)}:{int(x%60):02d} {TT[n-1]}" for x,n in zip(st,ONLY)))
