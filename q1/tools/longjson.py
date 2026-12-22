import re,json
T={}
for f,ch in(('LONG_UH.md','uh'),('LONG_DD.md','dd')):
    s=open(f).read()
    for v in re.split(r'(?m)^# (?=[UD]L\d )',s)[1:]:
        k=v[:3]
        for m in re.finditer(r'(?ms)^## (\d)\. [^\n]*\n(.*?)(?=^## |^\*\*(?:Checks|Sources)|\Z)',v):
            body=re.sub(r'(?m)^\*(?:VISUAL|ON SCREEN)[^\n]*$','',m[2]); body=re.sub(r'(?m)^---$','',body)
            body=' '.join(x.strip() for x in body.split('\n') if x.strip()).replace('*','')
            T[f'{k}_{m[1]}']=body
s=open('COMP.md').read()
for v in re.split(r'(?m)^## (?=C\d )',s)[1:]:
    k=v[:2]
    for m in re.finditer(r'- (?:\*\*(Open|Close):\*\*|After (U\d\d):) "([^\n]*)"',v): T[f"{k}_{m[1].lower() if m[1] else m[2]}"]=m[3]
json.dump(T,open('batch/long_text.json','w'),ensure_ascii=False)
def pack(ks,cap=330):
    B=[];c=[];n=0
    for k in ks:
        w=len(T[k].split())
        if c and n+w>cap: B.append(c);c=[];n=0
        c.append(k);n+=w
    return B+[c]
uh=[k for k in T if k[0] in'UC' and k[:2]!='C6'];dd=[k for k in T if k[0]=='D' or k[:2]=='C6']
json.dump({'uh':pack(uh),'dd':pack(dd)},open('batch/long.json','w'))
print(len(T),{k:len(v.split()) for k,v in T.items() if k[1]=='L'},len(pack(uh)),len(pack(dd)))
for k,v in T.items():
    if re.search(r'\d|₹|%|\$|\[|\(',v): print(k,re.findall(r'.{15}[\d₹%$\[(].{10}',v)[:4])
