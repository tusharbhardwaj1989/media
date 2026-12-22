import re,datetime as dt
from cal import uh,dd
w={k:r[0] for r in uh+dd for k in r[1:] if k and k[1:].isdigit()}
sug={'C1':(1,20),'C2':(1,27),'C3':(1,26),'C4':(2,3),'C5':(2,11),'C6':(2,11)}
for c,b in re.findall(r'## (C\d)[^\n]*\nOrder: ([^\n]*)',open('COMP.md').read()):
    ks=b.split(', ');s=dt.date(2027,*sug[c]);assert all(w[k]<s for k in ks),(c,[k for k in ks if w[k]>=s])
D={}
for a,b,c in uh: D[b]=f"{a:%a %d %b}, 1:30 pm"; D[c]=f"{a:%a %d %b}, 7:30 pm"
t=open('UH_Scripts.md').read()
t,n=re.subn(r'(## (U\d\d) [^\n]*\n\*)[^·]*( · )',lambda m:m[1]+D[m[2]]+m[3],t);assert n==84
open('UH_Scripts.md','w').write(t)
cal=open('Calendar.md').read()
i=cal.index('| Date | 1:30 pm');j=cal.index('\n\n## The Deal Desk India')
cal=cal[:i]+open('cal_uh.md').read()+cal[j:]
cal=cal.replace('26 Jan INA trial (Republic Day)','25 Jan INA trial (eve of Republic Day)')
if '### Weekly long compilations' in cal:
    k=cal.index('### Weekly long compilations')
    cal=cal[:k]+"### Long videos and compilations\n\nSee claude/Holiday_Sprint_Plan.md for dates and claude/scripts/Compilations_Q1.md for the narration.\n"
open('Calendar.md','w').write(cal)
print('ok')
