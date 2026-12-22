import sys,json,re,subprocess,os
from ddauto import make
SP={}
for f in sorted(x for x in os.listdir('.') if x.startswith('specs')):
    for b in open(f).read().split('\n@'):
        h,_,r=b.lstrip('@').partition('\n');k,src=h.split('|',1);SP[k]=(src,r)
T=json.load(open('batch/dd_text.json')); T['hfcl']=json.load(open('/home/claude/dd4/scripts.json'))['hfcl']
if __name__=='__main__':
    for k in sys.argv[1:]:
        wav='/home/claude/dd4/vo/hfcl.wav' if k=='hfcl' else f'/home/claude/q1/vo/{k}.wav'
        out=f'/home/claude/ddgen/{k}'; make(k,T[k],wav,SP[k][0],SP[k][1],out)
        r=subprocess.run(['npx','-y','hyperframes','render','-o',f'/home/claude/ddgen/DD_{k}.mp4'],cwd=out,capture_output=True,text=True)
        print(r.returncode,(r.stdout+r.stderr)[-200:] if r.returncode else 'rendered')
