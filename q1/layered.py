# python3 layered.py U73 : full-screen layered Short. Spec layered.json: shots [t, src, {crop:[x,y,w] fractions, zoom, px, py, shake, flash, label, card, tint}]; t = sentence number or [sentence, extra s]
import sys,json,cv2,numpy as np,subprocess,os,random
import layer
from ddauto import sent_times
O=.15; W,H,F=1080,1920,30
FONT='/usr/share/fonts/truetype/anton/Anton-Regular.ttf'
if not os.path.exists(FONT): FONT=subprocess.run("fc-list | grep -i anton | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip()
def fit(im,crop):
    h,w=im.shape[:2]
    if crop: x,y,cw=crop; ww=cw*w; hh=ww*H/W; x0=int(x*w); y0=int(y*h); im=im[y0:y0+int(min(hh,h-y0)),x0:x0+int(ww)]
    h,w=im.shape[:2]; s=max(W/w,H/h); im=cv2.resize(im,(round(w*s+.5),round(h*s+.5)),interpolation=cv2.INTER_CUBIC); y0=(im.shape[0]-H)//2; x0=(im.shape[1]-W)//2; return im[y0:y0+H,x0:x0+W].copy()
def shot(src,o,sec,out):
    im=cv2.imread(src); card=o.get('card'); g=random.Random(5)
    if card:
        bg=cv2.GaussianBlur(fit(im,None),(0,0),28); bg=(bg*.45).astype('uint8'); w=1040; h=round(im.shape[0]*w/im.shape[1]); ph=cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC); ph=cv2.copyMakeBorder(ph,12,12,12,12,cv2.BORDER_CONSTANT,value=(236,246,250)); y=o.get('y',560)-h//2+100; fr=bg.copy(); x0=(W-ph.shape[1])//2; 
        x0=max(0,x0); ph=ph[:,:W]; fr[y:y+ph.shape[0],x0:x0+ph.shape[1]]=ph; im=fr; d=np.full((H,W),.15,np.float32); d[y:y+ph.shape[0],x0:x0+ph.shape[1]]=.8
    else:
        c=o.get('crop'); assert not c or (c[0]<.80 and c[0]+c[2]>.88 and c[1]<.88 and c[1]+c[2]>.95),('crop loses the AI mark',c); im=fit(im,c); d=cv2.resize(layer.depth(im),(W,H),interpolation=cv2.INTER_CUBIC); d=cv2.ximgproc.guidedFilter(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255,d,24,1e-3); d=cv2.dilate(d,np.ones((9,9),np.uint8)); d=np.clip(cv2.GaussianBlur(d,(0,0),7),0,1)
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); cx,cy=W*o.get('cx',.5 if card else .82),H*o.get('cy',.45 if card else .9); n=round(sec*F); z,px,py=o.get('zoom',.10),o.get('px',.05),o.get('py',0); sk=o.get('shake',[]); rev=o.get('rev')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(n):
        u=i/max(1,n-1); u=1-u if rev else u; e=u*.75+.25*(u*u*(3-2*u)); jx=jy=0; fl=0
        for s in sk:
            q=i/F-s
            if 0<=q<.7: am=26*np.exp(-q*5); jx+=am*np.sin(q*70); jy+=am*np.cos(q*83); fl=max(fl,.55*np.exp(-q*9))
        a=1.04+z*e*(.25+d); sx=px*W*(e-.5)*(d-.35)*2+jx; sy=py*H*(e-.5)*(d-.35)*2+jy
        f=cv2.remap(im,((X-cx)/a+cx+sx).astype(np.float32),((Y-cy)/a+cy+sy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        if fl: f=cv2.addWeighted(f,1-fl,np.full_like(f,245),fl,0)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
def go(k):
    J=json.load(open('layered.json'))[k]; T=json.load(open('batch/uh_text.json'))[k]; wav=f'vo/{k}.wav'; S,TT,dur=sent_times(T,wav); D=round(dur+O+.45,2)
    t=lambda i: round(t(i[0])+i[1],2) if isinstance(i,list) else (0 if i==0 else round(TT[i]+O,2))
    tm=[t(s[0]) for s in J]+[D]; os.makedirs(f'lay/{k}',exist_ok=True); L=[]; dt=[]
    for i,(a,b,s) in enumerate(zip(tm,tm[1:],J)):
        out=f'lay/{k}/{i}.mp4'; src,o=s[1],s[2]; n=round(b*F)-round(a*F)
        if src.endswith('.mp4'):
            sp=o.get('slow',1); subprocess.run(['ffmpeg','-v','error','-y','-ss',str(o.get('ss',0)),'-i',src,'-an','-vf',f'setpts={sp}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={F}','-frames:v',str(n),'-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',out],check=True)
        else: shot(src,o,n/F,out)
        L.append(f"file '{os.path.abspath(out)}'\n"); lb=o.get('label','AI ILLUSTRATION' if not src.endswith('.mp4') else 'AI ANIMATION'); dt.append(f"drawtext=fontfile={FONT}:text='{lb}':fontsize=30:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=12:x=60:y=150:enable='between(t,{a},{b-.02})'")
        for j,g in enumerate(o.get('big',[])): dt.append(f"drawtext=fontfile={FONT}:text='{g[0]}':fontsize={g[1]}:fontcolor={g[3] if len(g)>3 else 'white'}:borderw=9:bordercolor=black:x=60:y={g[2]}:enable='between(t,{a+(g[4] if len(g)>4 else .15)},{b-.02})'")
    open(f'lay/{k}/l.txt','w').writelines(L); ass=next(f'{x}/{k}.ass' for x in('uhvid','uhout') if os.path.exists(f'{x}/{k}.ass'))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'lay/{k}/l.txt','-i',wav,'-filter_complex',f"[0:v]eq=contrast=1.05:saturation=1.06,vignette=PI/5,{','.join(dt)},ass={ass}[v];[1:a]adelay=150|150,apad=whole_dur={D},atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=11[a]",'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-ar','48000','-t',str(D),'-movflags','+faststart',f'/home/claude/ddgen/LY_{k}.mp4'],check=True); print(k,D,len(J),'shots')
for k in sys.argv[1:]: go(k)
