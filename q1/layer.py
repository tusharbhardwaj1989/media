# layered 2.5D move from one still: python3 layer.py img.jpg out.mp4 seconds [zoom 0.10] [panx 0.05] [pany 0]
# free MiDaS-small depth model (MIT); near parts move more than far parts, so a flat picture gains depth
import sys,cv2,numpy as np,subprocess,onnxruntime as ort
S=None
def depth(im):
    global S
    S=S or ort.InferenceSession('/home/claude/q1/dl/midas/model-small.onnx',providers=['CPUExecutionProvider'])
    x=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2RGB),(256,256),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; x=(x-[.485,.456,.406])/[.229,.224,.225]
    d=S.run(None,{S.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze(); d=(d-np.percentile(d,2))/(np.percentile(d,98)-np.percentile(d,2)); return np.clip(d,0,1).astype(np.float32)
def render(img,out,sec,zoom=.10,px=.05,py=0.,W=1080,H=1920,fps=30):
    im=cv2.imread(img); h,w=im.shape[:2]; s=max(W/w,H/h); im=cv2.resize(im,(round(w*s),round(h*s)),interpolation=cv2.INTER_CUBIC); y0=(im.shape[0]-H)//2; x0=(im.shape[1]-W)//2; im=im[y0:y0+H,x0:x0+W].copy()
    d=cv2.resize(depth(im),(W,H),interpolation=cv2.INTER_CUBIC); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; d=cv2.ximgproc.guidedFilter(g,d,24,1e-3) if hasattr(cv2,'ximgproc') else d
    d=cv2.dilate(d,np.ones((9,9),np.uint8)); d=np.clip(cv2.GaussianBlur(d,(0,0),7),0,1)
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); cx,cy=W/2,H*.45; n=round(sec*fps)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(n):
        u=i/max(1,n-1); e=u*.75+.25*(u*u*(3-2*u)); a=1.03+zoom*e*(.25+d); sx=px*W*(e-.5)*(d-.35)*2; sy=py*H*(e-.5)*(d-.35)*2
        mx=(X-cx)/a+cx+sx; my=(Y-cy)/a+cy+sy; p.stdin.write(cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__': a=sys.argv; render(a[1],a[2],float(a[3]),*[float(v) for v in a[4:]])
