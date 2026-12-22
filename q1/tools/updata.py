# writes media/q1/up.json: upload data for every Q1 Short (title, description, file, date, time, altered)
import json,re,datetime as dt
from build import parse
from cal import uh,dd
D={}
for a,b,c in uh:
    for k,t in((b,'1:30 PM'),(c,'7:30 PM')):
        if k and k[1:].isdigit(): D[k]=(a,t)
for a,b,c in dd:
    for k,t in((b,'12:30 PM'),(c,'6:30 PM')):
        if k and k[1:].isdigit(): D[k]=(a,t)
O={}
S=lambda s:re.split(r'(?<=[.?!])\s+',s)
for f,ch in(('uh.txt','UH'),('dd.txt','DD')):
    for d in parse(f):
        if d['id'] not in D: continue
        s=S(d['script']); a,t=D[d['id']]; kw=d['kw'].rstrip('.')
        if ch=='UH': desc=f"{kw}.\n\n{s[0]} {s[1]}\n\n{s[-1]} Tell us in the comments.\n\n▶ Full stories: https://www.youtube.com/@UneasyHistoryDocs\n\nStylized visual recreations; AI-assisted visuals and narration.\n#shorts #history"
        else: desc=f"{kw}.\n\n{s[0]} {s[1]}\n\n{s[-1]}\n\n💬 Which deal should we decode next? Tell us in the comments.\n▶ Visit the channel: https://www.youtube.com/@TheDealDeskIndia\n\nThis explains the deal. It is not a recommendation. Narration is an AI voice.\n#shorts #mergersandacquisitions #indianbusiness"
        O[d['id']]=dict(file=f"q1/v/{ch}_{d['id']}.mp4",title=d['title'],desc=desc,alt=ch=='UH',date=f"{a:%b} {a.day}, {a.year}",time=t)
json.dump(O,open('/home/claude/media/q1/up.json','w'),ensure_ascii=False,indent=0)
print(len(O),O['D40']);print(max(len(o['title']) for o in O.values()))
