import re,ddauto,os,io,contextlib,shutil,sys
def st(text,wav):
    S=re.split(r'(?<=[.?!:])\s+(?=[A-Z])',text);t=0;T=[]
    for s in S:T.append(t);t+=max(1.2,len(s.split())/2.9)
    return S,T,t
ddauto.sent_times=st
import ddrun
n=0
for k in ddrun.T:
    if k=='hfcl':continue
    b=io.StringIO()
    a=re.split(r'(?<=[.?!:])\s+(?=[A-Z])',ddrun.T[k]); c=re.split(r'(?<=[.?!])\s+',ddrun.T[k])
    if a!=c: print(k,'SPLIT DIFFERS',len(a),len(c))
    try:
        with contextlib.redirect_stdout(b): ddauto.make(k,ddrun.T[k],'/home/claude/dd4/vo/hfcl.wav',*ddrun.SP[k],f'/tmp/dry/{k}');n+=1
    except Exception as e: print(k,'ERR',repr(e))
    for l in b.getvalue().split('\n'):
        if 'OVER' in l or 'LONG' in l: print(l)
print(n,'ok')
