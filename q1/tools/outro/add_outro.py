import sys,subprocess
# usage: add_outro.py in.mp4 out.mp4 uh|dd
i,o,k=sys.argv[1:4]
import os
clip=f'/home/claude/outro/clip_{k}.mp4'
if not os.path.exists(clip):
    card=f'/home/claude/outro/card_{k}.png'; vo=f'/home/claude/outro/{k}.wav'
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',vo],capture_output=True,text=True).stdout)+0.6
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t',f'{d:.2f}','-i',card,'-i',vo,'-filter_complex',
     f'[0:v]scale=1080:1920,fps=30,format=yuv420p,fade=in:0:8[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur=0.6[a]',
     '-map','[v]','-map','[a]','-t',f'{d:.2f}','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-ar','48000',clip+'.tmp.mp4'],check=True)
    os.rename(clip+'.tmp.mp4',clip)
subprocess.run(['ffmpeg','-v','error','-y','-i',i,'-i',clip,'-filter_complex',
 '[0:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[v0];[1:v]setsar=1[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[1:a]aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-movflags','+faststart',o+'.part.mp4'],check=True)
os.rename(o+'.part.mp4',o)
print('ok',o)
