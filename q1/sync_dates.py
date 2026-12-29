# after date moves: copy up.json dates into the Reel files (run in media/q1)
import json,datetime
up=json.load(open('up.json')); ids=json.load(open('ids.json')); inv={v:k for k,v in ids.items()}
f=lambda s: datetime.datetime.strptime(s,'%b %d, %Y').strftime('%Y-%m-%d')
R=json.load(open('reels_q1.json')); L=R if isinstance(R,list) else sum(R.values(),[]); n=0
for r in L:
    if r['id'] in up and r['date']!=f(up[r['id']]['date']): r['date']=f(up[r['id']]['date']); n+=1
json.dump(R,open('reels_q1.json','w'),ensure_ascii=False,indent=1); print('reels_q1',n)
for fn in('dd_reels.json','reels_batch1.json'):
    P='/home/claude/media/shorts/'+fn; J=json.load(open(P)); E=J if isinstance(J,list) else next(v for v in J.values() if isinstance(v,list)); c=[]
    for e in E:
        k=inv.get(e.get('youtube_short'))
        if k in up and e['date']!=f(up[k]['date']): c.append((k,e['date'],f(up[k]['date']))); e['date']=f(up[k]['date'])
    json.dump(J,open(P,'w'),ensure_ascii=False,indent=1); print(fn,c)
