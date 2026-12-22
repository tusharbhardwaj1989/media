import datetime as dt
from build import parse
U={d['id']:d for d in parse('uh.txt')};D={d['id']:d for d in parse('dd.txt')}
day=lambda m,x:dt.date(2026 if m==12 else 2027,m,x)
# UH
pinU={day(1,26):'U22',day(1,25):'U62',day(1,27):'U09',day(1,31):'U13',day(2,4):'U15'}
R=[k for k,v in U.items() if v['series']=='Russia' and k not in pinU.values()]
W=[k for k,v in U.items() if v['series']!='Russia' and k not in pinU.values()]
def merge(first,rest,seed):
    # themed Shorts go early enough for their compilation, spread between other stories
    out=list(seed); a=[k for k in first if k not in out]; b=[k for k in rest if k not in out and k not in a]
    while a or b:
        out+=a[:2];a=a[2:];out+=b[:1];b=b[1:]
    return out
W=merge(['U04','U74','U26','U12','U30','U18','U14','U28','U44','U34','U68','U50','U80','U54','U42','U58','U64','U32'],W,['U02','U06','U04','U26','U74','U80'])
R=merge(['U03','U07','U55','U23','U51','U11','U57','U53','U65','U71','U69','U77'],R,['U01'])
uh=[];x=day(1,4)
for i in range(42):
    p=pinU.get(x)
    a=p if p and U[p]['series']=='Russia' else R.pop(0)
    b=p if p and U[p]['series']!='Russia' else W.pop(0)
    uh.append((x,a,b) if i%2==0 else (x,b,a)); x+=dt.timedelta(1)
assert not R and not W,(R,W)
# DD
first=['D40','D01','D42','D13','D38','D18','D55','D25','D49','D16','D39','D03']
dd=[(day(12,24),None,'D41')]
x=day(12,29)
for i in range(6): dd.append((x,first[2*i],first[2*i+1])); x+=dt.timedelta(1)
pinD={day(1,7):'D44',day(1,8):'D45',day(1,20):'D35',day(1,22):'D46',day(1,31):'D43',day(2,1):'D32',day(2,2):'D53'}
used=set(first)|{'D41'}|set(pinD.values())
T=[k for k,v in D.items() if v['series']=='Terms' and k not in used]
F=[k for k,v in D.items() if v['series']=='Famous' and k not in used]
pat=[('I','T'),('F','N'),('T','N'),('F','T'),('N','T'),('T','F'),('N','V')]
name={'I':"This week's IPOs (written that weekend from the RHPs)",'N':'News deal (picked that week)','V':'Viewer request or news deal'}
x=day(1,4)
for i in range(42):
    a,b=pat[x.weekday()];o=[]
    p=pinD.get(x)
    for s in(a,b):
        if s=='T': o.append(T.pop(0) if T else 'N')
        elif s=='F': o.append(F.pop(0) if F else 'N')
        else:o.append(s)
    if p:
        j=[k for k,s in enumerate((a,b)) if s in('F','T')]
        j=j[0] if j else 1
        old=o[j]
        if old in D: (F if D[old]['series']=='Famous' else T).insert(0,old)
        o[j]=p
    dd.append((x,o[0],o[1])); x+=dt.timedelta(1)
left=T+F
# leftovers into N slots
for i,(dx,a,b) in enumerate(dd):
    if left and b=='V': dd[i]=(dx,a,left.pop(0))
i=len(dd)-1
while left and i>=0:
    dx,a,b=dd[i]
    if a=='N': dd[i]=(dx,left.pop(),b)
    i-=1
assert not left
allD=[k for r in dd for k in r[1:] if k in D];assert len(allD)==len(set(allD))==len(D),(len(allD),len(D))
allU=[k for r in uh for k in r[1:]];assert len(set(allU))==84
if __name__=='__main__':
    f=lambda k,X:'—' if k is None else (f"{k} {X[k]['title']}" if k in X else name[k])
    L=['| Date | 1:30 pm | 7:30 pm |','|---|---|---|']+[f"| {a:%a %d %b} | {f(b,U)} | {f(c,U)} |" for a,b,c in uh]
    M=['| Date | 12:30 pm | 6:30 pm |','|---|---|---|']+[f"| {a:%a %d %b} | {f(b,D)} | {f(c,D)} |" for a,b,c in dd]
    open('cal_uh.md','w').write('\n'.join(L));open('cal_dd.md','w').write('\n'.join(M))
    print('\n'.join(M));print(sum(k in('N','V','I') for r in dd for k in r[1:]),'open')
