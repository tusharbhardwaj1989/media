import json,re
from cal import uh,dd,U,D
COV="""U01 He ignored 5 nuclear missiles
U02 Australia vs emus. Emus won.
U03 The spy gift with no battery
U04 The British grew a wall of thorns
U05 The revolution got drunk
U06 He split India in 5 weeks
U07 Gagarin's secret landing
U08 A war that lasted 38 minutes
U09 They starved beside the food
U10 A flood of beer killed 8
U11 This famous photo was staged
U12 Mysore rockets went to London
U13 The country that lost 13 days
U14 Einstein never failed maths
U15 Stalin erased him from the photo
U16 They couldn't stop dancing
U17 Who really exposed Chernobyl?
U18 The prince who came back
U19 A teenager beat the Red Army
U20 The dead pope on trial
U21 Pepsi and 17 Soviet submarines
U22 The mutiny that shook the Raj
U23 The truth about Laika
U24 The girls who glowed
U25 1,389 dead for a free mug
U26 She never said it
U27 He stole the USSR's secret jet
U28 A 10-year-old signed it away
U29 The Night Witches
U30 Napoleon wasn't short
U31 Cathedral. Pool. Cathedral.
U32 He fought WW2 until 1974
U33 The count that got people shot
U34 He fled with his dogs
U35 The record was staged
U36 A marathon that took 54 years
U37 Banned songs on X-rays
U38 The volcano that made a monster
U39 Too scared to save Stalin
U40 Indian soldiers in a palace
U41 The speech nobody was meant to hear
U42 An army made of rubber
U43 He made the game. He got nothing.
U44 Vikings had no horns
U45 They cancelled Sunday
U46 He waited 21 years
U47 America fed Lenin's Russia
U48 She said no to a pill
U49 Lenin's brain: 30,000 slices
U50 £1 million, frozen for 71 years
U51 The disaster before Chernobyl
U52 He went back to warn a train
U53 A spaceport with a fake name
U54 Tulip mania was mostly a myth
U55 The Moon rocket they hid
U56 Who really measured Everest?
U57 They blamed the meat
U58 The dead man who fooled Hitler
U59 Forced to refuse a Nobel
U60 Punished for clean hands
U61 Alaska: 2 cents an acre
U62 The trial that backfired
U63 When TV played Swan Lake
U64 Medals from both sides
U65 The embassy full of bugs
U66 They farmed the rats
U67 The deadly crowd at Stalin's funeral
U68 376 people turned away
U69 The spy Stalin ignored
U70 The day the war stopped
U71 The hero they invented
U72 Guns out. Rubber in.
U73 The man who said no
U74 The tiger that eats a soldier
U75 The lost army with the Tsar's gold
U76 They queued to see nothing
U77 They moved 1,500 factories
U78 A war that lasted 36 hours
U79 Ships in a desert
U80 Napoleon vs rabbits
U81 The flight behind your GPS
U82 Why Bengal's boats were destroyed
U83 The USSR ended with a borrowed pen
U84 He won by car
D01 25%: the line you can't cross quietly
D02 Why 26%?
D03 The 5% a year rule
D04 Who sets the offer price?
D05 London deal. Indian offer.
D06 You set the price
D07 One price. One shot.
D08 Delisted. Now what?
D09 Who decides the swap ratio?
D10 A merger that starts last year
D11 Selling a business in one lump
D12 The price that never moves
D13 ₹100 Cr deal. ₹70 Cr paid.
D14 Paid only if you're right
D15 3 words that kill a deal
D16 Forced to sell
D17 Don't get left behind
D18 Sold for ₹60 Cr. Founders get ₹0.
D19 One clause. Double the shares.
D20 Pay 25% now. Decide later.
D21 Shares you can't apply for
D22 Who buys before the IPO?
D23 The IPO's safety net
D24 Why price bands have limits
D25 13 lots or 1? Same chance.
D26 The lender holds the keys
D27 ₹100 of shares for ₹50?
D28 The vote he can't cast
D29 Two tests to pass a merger
D30 The ₹2,000 Cr tripwire
D31 Approved the moment you file
D32 Buyback tax: changed again
D33 The 15% queue for small holders
D34 Don't let it lapse
D35 The ₹11,000 Cr tax fight
D36 They froze India's Paris flats
D37 The secret inside Ranbaxy
D38 9 crore shares short
D39 Free shares to say sorry
D40 ₹18,000 Cr. Only ₹2,700 Cr cash.
D41 Why he bought India's cheapest airline
D42 Ford paid the buyer?
D43 Won by 5 pence
D44 The deal that exposed a fraud
D45 Who buys fake accounts?
D46 The $10 Bn merger that died
D47 The ₹202 Cr fine that vanished
D48 ₹45,000 Cr valued at ₹1
D49 ₹8,415 Cr wiped out. Then not.
D50 "Undo everything"
D51 Rescued. Never flew.
D52 The child swallowed the parent
D53 Sold out. Then cancelled.
D54 A loan that took over a channel
D55 They refused more money
D56 One line exposed Sahara
D57 Why only 3.5% of LIC?
D58 18% owner, shown the door
D59 Companies can buy quietly again"""
C={l.split(' ',1)[0]:l.split(' ',1)[1] for l in COV.split('\n')}
assert set(C)==set(U)|set(D)
TAG={'Russia':'#russianhistory #sovietunion #historyshorts #uneasyhistory','World':'#worldhistory #historyfacts #historyshorts #uneasyhistory','India':'#indianhistory #historyofindia #historyshorts #uneasyhistory','Terms':'#mergersandacquisitions #indianstockmarket #financeexplained #dealdesk','Famous':'#mergersandacquisitions #indianbusiness #corporateindia #dealdesk'}
def sents(s):return re.split(r'(?<=[.?!])\s+',s)
def mk(k,d,date,time):
    s=sents(d['script']);q=s[-1]
    lead=' '.join(s[:2])
    if len(lead.split())<14: lead=' '.join(s[:3])
    kw=d['kw'][0].upper()+d['kw'][1:]
    if k[0]=='U':
        end="▶ Full stories on YouTube: youtube.com/@UneasyHistoryDocs (tap the link in our bio)\n\nNarration is an AI voice; visuals are AI-assisted recreations."
        cap=f"{kw}\n\n{lead}\n\n{q} Tell us below.\n\n{end}\n\n{TAG[d['series']]}"
    else:
        end="💬 Which deal should we decode next? Tell us in the comments.\n\n▶ Full story on YouTube: youtube.com/@TheDealDeskIndia (tap the link in our bio)\n\nNarration is an AI voice. This explains the deal. It is not a recommendation."
        cap=f"{kw}\n\n{lead}\n\n{q}\n\n{end}\n\n{TAG[d['series']]}"
    return dict(id=k,date=str(date),time=time,title=d['title'],cover=C[k],caption=cap)
out=[]
for rows,X,ts in((uh,U,('13:30','19:30')),(dd,D,('12:30','18:30'))):
    for dt,a,b in rows:
        for k,t in((a,ts[0]),(b,ts[1])):
            if k in X: out.append(mk(k,X[k],dt,t))
assert len(out)==143
json.dump(out,open('reels_q1.json','w'),ensure_ascii=False,indent=1)
print(max(len(c) for c in C.values()),max(len(r['caption']) for r in out));print(out[0]['caption']);print('---');print([r for r in out if r['id']=='D25'][0]['caption'])
top="""# Reels pack: covers and captions for the 143 Q1 Shorts

Written 22 Dec 2026. Every Short also goes out as an Instagram Reel. The cover line goes on the first frame (large, readable in one second). Captions are ready to paste; the daily Reels task will read them once each video file exists. AI label ON for every Reel.

"""
open('REELS.md','w').write(top+'\n'.join(f"## {r['id']} · {r['date']} {r['time']}\n**Cover:** {r['cover']}\n\n{r['caption']}\n" for r in out))
