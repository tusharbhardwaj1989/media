# python3 next_moves.py 10 : print the next moves with texts. python3 next_moves.py done ID ID ... : mark them done and update up.json
import json,sys,datetime
A=json.load(open('move_all.json')); up=json.load(open('up.json'))
if sys.argv[1]=='done':
    for a in A:
        if a['id'] in sys.argv[2:]:
            if not a['publish_at']: continue
            d=datetime.datetime.fromisoformat(a['publish_at']); up[a['id']]['date']=d.strftime('%b ')+str(d.day)+d.strftime(', %Y'); up[a['id']]['time']=str(int(d.strftime('%I')))+d.strftime(':%M %p')
    A=[a for a in A if a['id'] not in sys.argv[2:]]
    json.dump(A,open('move_all.json','w'),indent=0); json.dump(up,open('up.json','w'),ensure_ascii=False,indent=0); print(len(A),'left'); import runpy; runpy.run_path('sync_dates.py')
else:
    for a in A[:int(sys.argv[1])]: print('=====',a['acc'],a['yt'],a['id'],a['publish_at'] if a['move'] else 'NO DATE CHANGE','|',up[a['id']]['title']); print(up[a['id']]['desc'])
