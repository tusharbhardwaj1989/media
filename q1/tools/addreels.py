# merges every uploaded Q1 Short (ids.json) into the two Reel queue files
import json
ids=json.load(open('ids.json')); R=json.load(open('reels_q1.json')); R=R if isinstance(R,list) else sum(R.values(),[]); R={r['id']:r for r in R}
P='/home/claude/media/shorts/'
for fn,ch in(('dd_reels.json','D'),('reels_batch1.json','U')):
    J=json.load(open(P+fn)); L=J if isinstance(J,list) else next(v for v in J.values() if isinstance(v,list)); have={e.get('youtube_short') for e in L}; n=0
    for k,v in ids.items():
        if k[0]!=ch: continue
        if v in have: continue
        r=R[k]; L.append(dict(date=r['date'],video_url=f"https://tusharbhardwaj1989.github.io/media/q1/v/{'UH' if ch=='U' else 'DD'}_{k}.mp4",youtube_short=v,caption=r['caption'])); n+=1
    if ch=='U':
        for e in L:
            if e.get('video_url','').endswith('UH_S01_petrograd.mp4') and not e['youtube_short']: e['youtube_short']='X45v8lxopqU'; print('petrograd id set')
    json.dump(J,open(P+fn,'w'),ensure_ascii=False,indent=1); print(fn,'added',n,'total',len(L))
