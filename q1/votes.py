import json,re
def L(p):
    J=json.load(open(p)); return J,(J if isinstance(J,list) else next(v for v in J.values() if isinstance(v,list)))
UH={'2026-12-31|Vj8vFHAj-gM':('Tribute','Betrayal of what he wanted'),'2026-12-31|smgHYf845hA':('Clever branding','A lie that stuck'),
'dCp_m3TGwTE':('Heroes','A lost cause'),'AgS8fkzHdvU':('Traitor','True believer'),'nFoN1DWZRWc':('Visionary','Madman'),'vBTRso0EIwQ':('Too late to matter','It could have changed history'),
'NJ4O5B49zQg':('Brilliant design','Careless hosts'),'4LTj-2vUIHU':('Yes, school taught me this','No, never heard of it'),'yNgavOqHoPU':('Freedom','Just chaos'),'Ev71yE_6I4U':('They would have told the world later','They would have hidden it for years'),
'ozdejDABVWI':('Honest mistake','Propaganda'),'KI2dtCWefuY':('True prince','Perfect fraud'),'AO9D4rap30E':('Comforting myth','Harmful one'),'-15IfOEyu_A':('Clever trade','Desperate'),'hyQZXAG1SSg':('Mass stress','Something in the bread'),
'amfeCL3hNfM':('Bravest unit of the war','Brave, but not the bravest'),'mkvhSgq8BbQ':('Ignorance','A cover-up'),'jQ-g-uBBqig':('I could have done it','No chance'),'FNtY08iFrbs':('True story','A good joke'),'_7mI8G5pvdU':('Honest at last','Years too late')}
OPEN={'PRejRLp4dAk':'Justice, or revenge?','GacGDWrZHbE':'Smart retreat, or panic?','_qXNtyMzdj0':'Unlucky, or unfit to rule?','OJsuZ5IOzYE':'Ruthless, or simply practical?'}
DD={'NoVehSYp3jY':('Right call','A costly one'),'thejOpcLUqw':('Fair lottery','Pure luck'),'mKToLXaNIDY':('Generous fix','Proof the price was wrong'),'inLrOU3Helw':('Smart patience','A loophole'),'erd1WvfowxU':('Bigger scale is worth it','Public holders lose their voice'),
'YZXFkuaX6IM':('Investors won','The deal just got simpler'),'2gWmJW9tL0I':('Perfect timing','A great salesman'),'vN1gORo94kE':('Harsh lesson','Simply the law'),'rReOCQKFIMk':('I would invest without one','Never without one'),'pgyVjGNScoc':('Justice','A costly lesson'),'ioHHXGV1Xc8':('Long game','Expensive lesson')}
TAG={'oPLd75CqoVo':'#enterprisevalue #valuation #dealdesk','cK-LHuekrqk':'#vedanta #delisting #dealdesk','fNI-dZ3zj10':'#liquidationpreference #startupindia #dealdesk'}
UH={k.split('|')[-1]:v for k,v in UH.items()}
def vote(c,ab):
    v=f'A: {ab[0]}\nB: {ab[1]}\nComment A or B 👇'
    ps=c.split('\n\n'); q=[i for i,p in enumerate(ps) if '?' in p and not p.startswith('💬') and i>0]
    f=next(i for i,p in enumerate(ps) if p.startswith('▶'))
    # the closing question paragraph is the last short one with "?" before the link
    q=[i for i in q if i<f and len(ps[i])<120]
    if q: ps[q[-1]]=v
    else: ps.insert(next((i for i,p in enumerate(ps) if p.startswith('💬')),f),v)
    return '\n\n'.join(ps)
n=0
for p,M in (('shorts/reels_batch1.json',UH),('shorts/dd_reels.json',DD)):
    J,E=L(p)
    for e in E:
        k=e.get('youtube_short'); c=e['caption']; o=c
        if e['date']<'2026-12-30' or e['date']>'2027-01-31': continue
        if k in M and 'Comment A or B' not in c: c=vote(c,M[k])
        if k in OPEN and OPEN[k] not in c:
            ps=c.split('\n\n'); ps.insert(next(i for i,x in enumerate(ps) if x.startswith('▶')),OPEN[k]+' Tell us below.'); c='\n\n'.join(ps)
        if 'Comment A or B' in c: c=c.replace('💬 Which deal should we decode next? Tell us in the comments.','And tell us which deal to decode next.')
        if k in TAG: c=re.sub(r'(#\w+\s*)+$',TAG[k],c)
        if c!=o: e['caption']=c; n+=1
    json.dump(J,open(p,'w'),ensure_ascii=False,indent=1)
    bad=[(e['date'],e['youtube_short']) for e in E if '2027-01-01'<=e['date']<='2027-01-31' and (int(e['date'][-2:])%2==1)!=('Comment A or B' in e['caption'])]; print(p,'mismatch',bad)
    for e in E:
        if e['date'] in('2026-12-30','2026-12-31','2027-01-05'): print('---',e['date'],e['youtube_short']); print(e['caption'])
print(n)
