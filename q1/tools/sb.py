# python3 sb.py N1S voice_dir out.mp4 : vertical graphic Short, one scene per sentence (first sentence of N1S has two scenes)
import sys,re,json,subprocess,os,shutil
sys.path.insert(0,'/home/claude/uhb');import uhbuild,uhauto
from num import conv
from playwright.sync_api import sync_playwright
id,vd,out=sys.argv[1:4];wav=f'{vd}/{id}.wav';J=json.load(open('/home/claude/media/q1/long_new.json'));uhauto.T=J;O=.1;F=30
tk,t,dur=uhauto.words(id,wav);total=dur+O+.4
st=[0]+[t[i+1]+O-.06 for i,w in enumerate(tk[:-1]) if re.search(r'[.?!]$',w)]
if id=='N1S': st.insert(1,t[next(i for i,w in enumerate(tk) if w=='and')]+O)
assert len(st)==10,(len(st),st);st.append(total)
U=[];i=0
for x,n in conv(tk): U.append((x,t[i]));i+=n
ch=[];cur=[]
for x,a in U:
    cur.append((x,a))
    if len(cur)>=4 or re.search(r'[.?!:,]$',x) and (len(cur)>=2 or re.search(r'[.?!]$',x)) or sum(len(q[0])+1 for q in cur)>=20: ch.append(cur);cur=[]
if cur: ch.append(cur)
a=open('/home/claude/uhb/uhbuild.py').read();hd=a[a.index('[Script Info]'):a.index('\n"""\n',a.index('[Script Info]'))].replace('{W}','1080').replace('{H}','1920').replace('90,90,640,1','90,90,470,1')+'\n'
for j,c in enumerate(ch):
    x=c[0][1]+O;y=ch[j+1][0][1]+O if j+1<len(ch) else dur+O;s=re.sub(r'[.,:;]+$','',' '.join(q[0] for q in c)).upper()
    hd+=f"Dialogue: 0,{uhbuild.t(x)},{uhbuild.t(max(y,x+.25))},C,,0,0,0,,{{\\fscx90\\fscy90\\t(0,90,\\fscx100\\fscy100)}}{s}\n"
fd=f'sv/f_{id}';shutil.rmtree(fd,ignore_errors=True);os.makedirs(fd);open(f'sv/{id}.ass','w').write(hd)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file:///home/claude/q1/sv/p.html')
    for n in range(round(total*F)):
        T=n/F;k=max(i for i in range(10) if st[i]<=T+1e-6);g.evaluate('a=>draw(...a)',[id,k,T-st[k],st[k+1]-st[k]]);g.screenshot(path=f'{fd}/{n:05d}.jpg',type='jpeg',quality=92)
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(F),'-i',f'{fd}/%05d.jpg','-i',wav,'-filter_complex',f'[0:v]format=yuv420p,ass=sv/{id}.ass[v];[1:a]aresample=48000,adelay=100|100,apad=whole_dur={total},atrim=0:{total},loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'sv/{id}.mp4'],check=True)
shutil.rmtree(fd);subprocess.run(['python3','/home/claude/outro/add_outro.py',f'sv/{id}.mp4',out,'uh'],check=True);print(id,round(total,1),[round(x,1) for x in st])
