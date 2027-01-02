import sys,os,glob,subprocess
from playwright.sync_api import sync_playwright
M='/home/claude/media';SRC={k:f'{M}/q1/v/DD_{k}.mp4' for k in('D49','D16','D39','D03','D02','hfcl','D40','D37')};SRC['itchm']=glob.glob(f'{M}/**/DD_Short_itchm_o.mp4',recursive=True)[0]
NEW={k:f'/home/claude/ddgen/{k}_o.mp4' for k in('D158','D160','D161','D162','D163','D164','D166','D159','D165','D167')};SRC.update(NEW)
keys=[a for a in sys.argv[1:] if a!='-p'] or list(SRC);prev='-p' in sys.argv
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920});g.set_content('<style>*{margin:0}</style><body></body>');g.add_script_tag(path='open.js');g.add_script_tag(path='open2.js');D=g.evaluate('DUR')
    for k in keys:
        d=D[k];os.makedirs(f'f/{k}',exist_ok=True);N=round(d*30)
        if prev:
            for i,t in enumerate([0,.5,1,1.5,2,2.5,d-.05]): g.evaluate('([k,t])=>draw(k,t)',[k,t]);g.screenshot(path=f'f/{k}/p{i}.jpg',type='jpeg',quality=85)
            subprocess.run(f'montage f/{k}/p?.jpg -tile 7x1 -geometry 300x533+3+3 pv_{k}.jpg',shell=True,check=True);continue
        for i in range(N): g.evaluate('([k,t])=>draw(k,t)',[k,i/30]);g.screenshot(path=f'f/{k}/{i:04d}.jpg',type='jpeg',quality=93)
        DU=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',SRC[k]],capture_output=True,text=True).stdout.split()[0]);END=round(DU-5.740000+0.04,2)
        out=f'{M}/q1/v3/DD_{k}_open.mp4';os.makedirs(f'{M}/q1/v3',exist_ok=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',SRC[k],'-framerate','30','-i',f'f/{k}/%04d.jpg','-filter_complex',f"[0:v]split[x][z];[z]{'crop=972:1728:0:120' if k in NEW else 'crop=900:1600:74:0'},scale=1080:1920:flags=lanczos[z1];[x][z1]overlay=0:0:enable='lt(t,{END})'[w];[1:v]format=yuv420p,tpad=stop_mode=clone:stop_duration=0.3[o];[w][o]overlay=x='if(lt(t,{d-.2}),0,-1080*pow((t-{d-.2})/0.25,2))':y=0:eof_action=pass:enable='lt(t,{d+.05})'[v]",'-map','[v]','-map','0:a','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],check=True)
        subprocess.run(f'rm -f f/{k}/[0-9]*.jpg',shell=True);print(k,out,flush=True)
