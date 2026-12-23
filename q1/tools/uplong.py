# adds long videos to media q1/up.json once built (chapters from the builder's json), copies mp4 to media q1/v
import json,os,shutil
U="▶ More stories: https://www.youtube.com/@UneasyHistoryDocs\n\nStylized visual recreations; AI-assisted visuals and narration.\n#history #documentary"
D="💬 Which deal should we decode next? Tell us in the comments.\n▶ Visit the channel: https://www.youtube.com/@TheDealDeskIndia\n\nThis explains the deal. It is not a recommendation. Narration is an AI voice.\n#mergersandacquisitions #indianbusiness"
L={
'DL1':('DD','dlout','Satyam: The ₹5,040 Crore That Never Existed','Satyam scam explained: how it was found, who bought it, and what changed.\n\nIn January 2009 the chairman of Satyam told his own board that ₹5,040 crore in the bank did not exist. This is the story of the strange deal that gave it away, how you fake cash, and the hundred days that saved the company.','Sources: chairman\'s letter of 7 January 2009; Satyam board release, 13 April 2009; SEBI orders of July 2014 and November 2023; SAT order, May 2017; special court judgment, April 2015.','Jan 7, 2027'),
'DL2':('DD','dlout','Open Offers Explained: Someone Just Bought 25% of Your Company','Open offer explained: SEBI takeover code, the 25% trigger, the 26% rule, the price and your choices.\n\nA buyer you have never heard of wants your shares, at a fixed price, for ten working days. Here is why that happens, who sets the price, and what you are really being asked.','Sources: SEBI (Substantial Acquisition of Shares and Takeovers) Regulations, 2011, as amended to 2026; NDTV filings, August 2022.','Jan 21, 2027'),
'DL3':('DD','dlout','Vodafone, Cairn and the Tax That Went Back in Time','Retrospective tax explained: the Vodafone case, the Cairn case, and how India ended it.\n\nA French court froze Indian government flats in Paris over a tax bill. It started with one share in a company on a Caribbean island.','Sources: Supreme Court, Vodafone International Holdings, 20 January 2012; Finance Act, 2012; arbitral awards of September and December 2020; Taxation Laws (Amendment) Act, 2021; company announcements.','Feb 4, 2027'),
'C6':('DD','cout','8 Big Indian Deals That Went Wrong','Failed Indian deals explained: Vedanta, Zee and Sony, Ranbaxy, Adani\'s cancelled offer, Jet Airways, Satyam and more.\n\nEight deals that were announced with a smile, and the one thing each of them teaches.','Sources: company filings, SEBI orders and court judgments named in each story.','Feb 11, 2027'),
'C1':('UH','cout','8 Secrets the Soviet Union Hid for Decades','Soviet secrets explained: the N1 Moon rocket, the Kyshtym disaster, Laika, Sverdlovsk, Baikonur and the bugged embassy.\n\nEight things Moscow hid, and how each one got out.','','Jan 20, 2027'),
'C2':('UH','cout','8 History Facts You Learned Wrong','History myths explained: Viking helmets, Marie Antoinette, Napoleon\'s height, Einstein and maths, Tulip Mania and more.\n\nEight things that were taught as facts, and where the stories really came from.','','Jan 27, 2027'),
'C3':('UH','cout',"9 Stories From India's Past Nobody Taught You",'Indian history stories: the great hedge, Tipu\'s tiger, the Koh-i-Noor, the Bhawal prince, the Komagata Maru, the INA trials and more.\n\nNine true stories that rarely make it into a classroom.','','Jan 26, 2027'),
'C4':('UH','cout','6 Tricks That Changed World War Two','WW2 deception explained: the Ghost Army, Operation Mincemeat, Agent Garbo, Richard Sorge and more.\n\nSix stories of tricks, lies and one warning that was ignored.','','Feb 3, 2027'),
'C5':('UH','cout','7 People Who Said No','People who refused orders: Frances Kelsey, Ignaz Semmelweis, Vince Coleman, Vasily Arkhipov, Stanislav Petrov and more.\n\nTwo of them may be the reason you are alive.','','Feb 11, 2027')}
P='/home/claude/media/q1/'; O=json.load(open(P+'up.json'))
for k,(ch,dr,t,intro,src,date) in L.items():
    f=f'{dr}/{k}.mp4'
    if not os.path.exists(f) or not os.path.exists(f'{dr}/{k}.json'): print('not built',k); continue
    if k=='DL1' and 'FIXED' not in open('DL1fix.log').read(): print('DL1 waiting for fix'); continue
    j=json.load(open(f'{dr}/{k}.json')); st=[0]+j['starts'] if k[0]=='C' else j['starts']; ti=['Intro']+j['titles'] if k[0]=='C' else j['titles']
    chap='\n'.join(f"{int(s//60)}:{int(s%60):02d} {x}" for s,x in zip(st,ti))
    desc=f"{intro}\n\n{chap}\n\n"+(src+'\n\n' if src else '')+(D if ch=='DD' else U)
    out=f'{ch}_{k}.mp4'; shutil.copy(f,P+'v/'+out)
    O[k]=dict(file='q1/v/'+out,title=t,desc=desc,alt=ch=='UH',date=date,time='8:30 PM'); print(k,len(desc),round(j['total']),'s')
json.dump(O,open(P+'up.json','w'),ensure_ascii=False,indent=0)
