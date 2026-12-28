# python3 ddpaper.py D154 : Deal Desk Short with moving paper scenes behind the cards.
# plan: PLAN[id] = [(first scene, media), ...]; mp4 = clip, jpg = slow zoom. Needs /home/claude/ddgen/<id>/index.html (from ddrun.make)
import sys,re,subprocess,os,glob,json
F=30; WY=960; WH=960  # paper scene window
def find(n):
    for d in('clips_j','clips_b','clips_raw','paper'):
        g=glob.glob(f'{d}/{n}*'); 
        if g: return g[0]
    raise SystemExit('missing '+n)
PLAN=json.load(open('ddpaper.json'))
def go(k):
    g=f'/home/claude/ddgen/{k}'; h=open(g+'/index.html').read()
    h=re.sub(r'background-image: linear-gradient\(#e7e3d8[^;]*;','background-image: none;',h); 
    if '<!--up-->' not in h:
        h=re.sub(r'(<div id="e\d+" class="abs clip(?! disc)[^>]*?top:)(\d+)px',lambda m:m[1]+str(int(m[2])-110)+'px',h)
        h=re.sub(r'(<div id="e\d+" class="abs clip disc"[^>]*?top:)(\d+)px',r'\g<1>630px',h)
        h=re.sub(r'(<div id="c\d+" class="abs cap clip"[^>]*?top:)(\d+)px',r'\g<1>748px',h)
        h=h.replace('.brand { left: 120px; top: 300px','.brand { left: 120px; top: 190px').replace('width: 660px; top: 1202px','width: 660px; top: 912px')+'<!--up-->'
    open(g+'/index.html','w').write(h)
    key=f'/home/claude/ddgen/KEY_{k}.mp4'
    if not os.path.exists(key) or '-f' in sys.argv:
        r=subprocess.run(['npx','-y','hyperframes','render','-o',key],cwd=g,capture_output=True,text=True); print('render',r.returncode)
    st=[float(x) for x in re.findall(r'id="c\d+" class="abs cap clip"[^>]*data-start="([\d.]+)"',h)]
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',key],capture_output=True,text=True).stdout)
    P=PLAN[k]; T=[st[p[0]] for p in P]+[D]; inp=[];fc=[];tot=round(D*F);fr=0
    for n,(s,m,*o) in enumerate(P):
        oy=o[0] if o else 480
        f=find(m); e=tot if n==len(P)-1 else round(T[n+1]*F); d=e-fr; fr=e
        # only the lower window shows the scene; third plan value = top of the crop in the 1920 px high clip
        if f.endswith('.mp4'):
            cd=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)-0.05
            sl=min(2,max(1,(d/F)/cd)); inp+=['-i',f]; src=f"[{n}:v]setpts=(PTS-STARTPTS)*{sl:.4f},fps={F},scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=20,trim=end_frame={d},setpts=PTS-STARTPTS"
        else:
            inp+=['-i',f]; src=f"[{n}:v]scale=2160:3840:flags=bicubic,zoompan=z='1+0.07*on/{d}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={d}:s=1080x1920:fps={F}"
        # whole lower part of the clip is shown, so the Veo / Gemini mark in the bottom right corner stays visible
        fc.append(src+f",setsar=1,split[a{n}][b{n}];[a{n}]crop=1080:960:0:960,scale=270:240,gblur=sigma=14,scale=1080:960:flags=bicubic,format=yuv420p[t{n}];[b{n}]scale=676:1202:flags=lanczos,crop=676:924:0:278,pad=676:960:0:0,format=yuva420p[u{n}];movie=mask_side.png,format=gray,loop=-1:1:0,fps={F}[m{n}];[u{n}][m{n}]alphamerge=shortest=1[k{n}];[t{n}][k{n}]overlay=202:0:shortest=1,trim=end_frame={d},setpts=PTS-STARTPTS,format=yuv420p[s{n}]")
    N=len(P); inp+=['-i',key]
    fc.append(''.join(f'[s{n}]' for n in range(N))+f'concat=n={N}:v=1:a=0[bg]')
    fc.append(f"color=0xF3F1ED:s=1080x1920:r={F}:d={D}[base];movie=mask_top.png,format=gray,loop=-1:1:0,fps={F}[mt];[bg][mt]alphamerge=shortest=1[win];[base][win]overlay=0:{WY}:shortest=1,null[b2];[{N}:v]fps={F},colorkey=0xF3F1ED:0.012:0.015[fg];[b2][fg]overlay=shortest=1,format=yuv420p[v]")
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[v]','-map',f'{N}:a','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','copy','-movflags','+faststart',f'/home/claude/ddgen/PAPER_{k}.mp4'],check=True); print(k,'done',D)
for k in [a for a in sys.argv[1:] if a[0]!='-']: go(k)
