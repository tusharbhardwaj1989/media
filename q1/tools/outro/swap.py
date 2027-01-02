# swap.py file uh|dd : cut the old ending off and add the new one
import sys,subprocess,os,io
from PIL import Image,ImageChops,ImageStat
f,k=sys.argv[1:3];D=lambda x:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',x],capture_output=True,text=True).stdout)
def fr(t): return Image.open(io.BytesIO(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf','scale=270:480','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout)).convert('L')
card=Image.open(f'/home/claude/outro/old/card_{k}.png').convert('L').resize((270,480))
same=lambda t:ImageStat.Stat(ImageChops.difference(fr(t),card)).mean[0]<3
d=D(f);c=D(f'/home/claude/outro/old/clip_{k}.mp4')
if not same(d-.5): print('NO OLD ENDING',f,d);sys.exit(1)
t=d-.5
while same(t-.1): t-=.1
# fade-in of the old card lasts 8 frames
cut=min(t-.25,d-c+.05)
assert abs(cut-(d-c))<.6,(f,cut,d-c)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f,'-t',f'{d-c:.3f}','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','192k','/tmp/body.mp4'],check=True)
subprocess.run(['python3','/home/claude/outro/add_outro.py','/tmp/body.mp4',f,k],check=True,stdout=subprocess.DEVNULL);print('ok',os.path.basename(f),round(d,1),'->',round(D(f),1),flush=True)
