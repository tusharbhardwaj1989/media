cd /home/claude/q1
while ! grep -q EDONE esplit.log 2>/dev/null; do sleep 10; done
for n in 1 3 5; do python3 ddlong.py DL1 $n; done > DL1fix.log 2>&1
python3 - >> DL1fix.log 2>&1 <<'P'
import subprocess
o='/home/claude/q1/dlout'; v='DL1'
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{o}/{v}.txt','-stream_loop','-1','-i','/home/claude/ddgen/bed35.wav','-filter_complex','[1:a]volume=0.16[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'{o}/{v}.mp4'],check=True); print('FIXED')
P
