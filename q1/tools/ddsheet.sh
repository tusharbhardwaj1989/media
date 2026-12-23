# ddsheet.sh D60 D61 ... -> cs/dd.jpg : last frame of each scene for a quick look
cd /home/claude/q1; rm -f cs/dd_*.jpg; for k in "$@"; do python3 - $k <<'P'
import re,sys,subprocess
k=sys.argv[1]; h=open(f'/home/claude/ddgen/{k}/index.html').read()
E=[(float(a)+float(b)) for a,b in re.findall(r'id="c\d+" class="abs cap clip"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"',h)]
for i,e in enumerate(E): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{max(0,e-0.15):.2f}','-i',f'/home/claude/media/q1/v/DD_{k}.mp4','-frames:v','1','-vf','crop=960:1160:60:260,scale=230:-1',f'cs/dd_{k}_{i:02d}.jpg'])
subprocess.run(f'convert cs/dd_{k}_*.jpg +append cs/ddr_{k}.jpg',shell=True)
P
done; montage $(for k in "$@"; do echo cs/ddr_$k.jpg; done) -tile 1x -gravity west -geometry +0+6 cs/dd.jpg
