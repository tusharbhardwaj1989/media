# adds Q1b scripts (batch/q1b_all.json) to media q1/up.json and reels_q1.json, dates from 15 Feb 2027
import json,re,datetime as dt
KW={'U85':'Alexei Leonov first spacewalk 1965','U86':'India first general election 1951 ballot boxes','U87':'Reichstag flag photo watches edited','U88':'Dadabhai Naoroji British Parliament 1892','U89':'Hollow nickel case Rudolf Abel','U90':'Berlin Wall press conference mistake 1989','U91':'Nedelin catastrophe 1960 explained','U92':'Battle of Kohima tennis court 1944','U93':'Sergei Krikalev last Soviet citizen','U94':'Fake Paris First World War decoy','U95':'Leningrad Symphony premiere 1942','U96':'Choctaw gift Irish famine 1847','U97':'Order 227 not one step back 1942','U98':'Great Stink of London 1858','U99':'Gareth Jones Holodomor famine reporter','U100':'Dandi salt march 1930 explained','U101':'Moscow panic October 1941','U102':'Tichborne claimant Arthur Orton','U103':'Lyudmila Pavlichenko sniper America 1942','U104':'Noor Inayat Khan spy story','U105':'Soyuz 1 Vladimir Komarov truth','U106':'Kakori train robbery 1925','U107':'Samantha Smith letter Andropov 1982','U108':'Victor Lustig Eiffel Tower scam','U109':'Lysenko genetics banned Soviet Union','U110':'Haiti independence debt France','U111':'Novocherkassk shooting 1962','U112':'Vasa warship sinking 1628','U113':'Baltic Way human chain 1989','U114':'Tsutomu Yamaguchi both atomic bombs',
'D60':'Block deal vs bulk deal explained','D61':'Section 29A IBC explained','D62':'ROFR vs ROFO explained','D63':'Long stop date explained M&A','D64':'Binani Cement UltraTech insolvency explained','D65':'GMR Male airport arbitration explained','D66':'Bharti Airtel Zain Africa deal explained','D67':'No-shop clause explained','D68':'Hindalco Novelis acquisition explained','D69':'Escrow and holdback in M&A explained','D70':'Walmart Flipkart deal tax explained','D71':'Working capital peg explained','D72':'Diageo United Spirits open offer explained','D73':'Reverse merger explained India','D74':'Reliance demerger 2006 explained','D75':'Put option FEMA assured return explained','D76':'Holcim Adani ACC Ambuja deal explained','D77':'Offer for sale OFS explained','D78':'IL&FS crisis 2018 explained','D79':'Pre-pack insolvency India explained'}
try: KW.update(json.load(open('batch/kw_extra.json')))
except FileNotFoundError: pass
C=json.load(open('batch/q1b_all.json')); O=json.load(open('/home/claude/media/q1/up.json')); R=json.load(open('reels_q1.json')); L=R if isinstance(R,list) else None
assert L is not None or isinstance(R,dict)
flat=R if isinstance(R,list) else sum(R.values(),[])
have={r['id'] for r in flat}
S=lambda s:re.split(r'(?<=[.?!])\s+',s.replace(' This explains the deal. It is not a recommendation.',''))
def slot(k):
    n=int(k[1:])-(85 if k[0]=='U' else 60); a=dt.date(2027,2,15)+dt.timedelta(n//2); return a,(('1:30 PM','7:30 PM') if k[0]=='U' else ('12:30 PM','6:30 PM'))[n%2]
for k in sorted(C,key=lambda x:(x[0],int(x[1:]))):
    s=S(C[k]['text']); a,t=slot(k); kw=KW[k]
    if k[0]=='U':
        desc=f"{kw}.\n\n{s[0]} {s[1]}\n\n{s[-1]} Tell us in the comments.\n\n▶ Full stories: https://www.youtube.com/@UneasyHistoryDocs\n\nStylized visual recreations; AI-assisted visuals and narration.\n#shorts #history"
        cap=f"{kw}.\n\n{s[0]} {s[1]}\n\n💬 {s[-1]} Tell us in the comments.\n\n▶ Full stories on YouTube: youtube.com/@UneasyHistoryDocs (tap the link in our bio)\n\nNarration is an AI voice; visuals are AI-assisted recreations.\n\n#historyfacts #worldhistory #historyshorts #uneasyhistory"
    else:
        desc=f"{kw}.\n\n{s[0]} {s[1]}\n\n{s[-1]}\n\n💬 Which deal should we decode next? Tell us in the comments.\n▶ Visit the channel: https://www.youtube.com/@TheDealDeskIndia\n\nThis explains the deal. It is not a recommendation. Narration is an AI voice.\n#shorts #mergersandacquisitions #indianbusiness"
        cap=f"{kw}.\n\n{s[0]} {s[1]}\n\n{s[-1]}\n\n💬 Which deal should we decode next? Tell us in the comments.\n\n▶ Full story on YouTube: youtube.com/@TheDealDeskIndia (tap the link in our bio)\n\nNarration is an AI voice. This explains the deal. It is not a recommendation.\n\n#mergersandacquisitions #indianstockmarket #financeexplained #dealdesk"
    O[k]=dict(file=f"q1/v/{'UH' if k[0]=='U' else 'DD'}_{k}.mp4",title=C[k]['title'],desc=desc,alt=k[0]=='U',date=f"{a:%b} {a.day}, {a.year}",time=t)
    if k not in have:
        r=dict(id=k,date=a.isoformat(),time=dt.datetime.strptime(t,'%I:%M %p').strftime('%H:%M'),title=C[k]['title'],cover=C[k]['title'],caption=cap); flat.append(r)
if isinstance(R,list): json.dump(R,open('reels_q1.json','w'),ensure_ascii=False)
else: json.dump(flat,open('reels_q1.json','w'),ensure_ascii=False)
json.dump(O,open('/home/claude/media/q1/up.json','w'),ensure_ascii=False,indent=0); print(len(O),O['U114']['date'],O['D79']['date'])
