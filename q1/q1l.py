import json,datetime
E=" This explains the deal. It is not a recommendation."
S={
"D156":("Tata Steel Tore Up Half the APL Apollo Deal in Eight Days","Tata Steel announced a giant deal, then tore up half of it eight days later. The plan ran both ways. APL Apollo would buy Tata Steel's tube business and a coated steel company, for up to twenty-eight thousand crore rupees. And Tata Steel would buy the promoter's stake in APL Apollo. But investors worried about the debt, and about who was getting the better price. So on the first of December, Tata Steel cancelled both sales. It also cut the stake it buys from the promoter, from about twenty-six per cent to about sixteen. But one thing did not move. The offer to ordinary shareholders stayed at about two thousand three hundred rupees a share. So did investors win, or did the deal just get simpler?","Tata Steel APL Apollo deal explained","#aplapollo #tatasteel #dealdesk #openoffer #indianbusiness",("2027-01-13","12:30")),
"D157":("Sagar Owns 75% of Andhra Cements. It Still Needs a Yes","Sagar Cements owns three quarters of Andhra Cements, and it still can't simply swallow it. It wants to merge the two, because Andhra already sells its cement under Sagar's brand. No cash changes hands. For every ninety-eight Andhra shares, holders would get twenty-nine Sagar shares. And Sagar's own seventy-five per cent would be cancelled. But here is the catch. With that many votes, Sagar would win almost any count. So the rules add a second count, of public shareholders only. If their no votes beat their yes votes, the merger stops. The votes are due on the twenty-first and twenty-second of January. Fair protection, or too much power for a few?","Andhra Cements Sagar Cements merger explained","#sagarcements #andhracements #dealdesk #merger #indianbusiness",("2027-01-20","12:30")),
}
SP="""
@D156|SEBI draft letter of offer, 8 Dec 2026
0|EIGHT DAYS LATER|B:Announced. Then half torn up
1|A TWO-WAY DEAL|B:The plan ran both ways
2|APL APOLLO BUYS|C:TUBES AND COATED STEEL=Up to ₹28,000 crore
3|TATA STEEL BUYS|C:PROMOTER'S STAKE=About 26%
4|INVESTORS WORRY|C:WORRY 1=The debt;;C:WORRY 2=The price
5|BOTH SALES CANCELLED|S:CANCELLED
6|A SMALLER STAKE|C:BEFORE=26.38%;;C:AFTER=16.47%
7|ONE THING STAYED|B:One thing did not move
8|THE PUBLIC OFFER|C:OPEN OFFER, PER SHARE=₹2,301.40
9|WIN, OR SIMPLER?|B:Did investors win?
@D157|Sagar Cements notice to BSE, 16 Dec 2026
0|75% IS NOT ENOUGH|P:75:Sagar, 75%:Public
1|SAME BRAND ALREADY|C:ANDHRA SELLS UNDER=Sagar's brand
2|NO CASH|S:NO CASH
3|PAID IN SHARES|C:ANDHRA SHARES=98;;C:BECOME SAGAR SHARES=29
4|SAGAR'S OWN SHARES|C:SAGAR'S 75%=Cancelled
5|THE CATCH|B:But here is the catch
6|SAGAR WOULD WIN|B:It would win almost any count
7|A SECOND COUNT|C:ONLY FOR=Public shareholders
8|NO BEATS YES?|S:MERGER STOPS
9|THE VOTES|C:MEETINGS=21 and 22 January 2027
10|FAIR, OR TOO MUCH?|B:Fair protection, or too much power?
"""
if __name__=='__main__':
    open('specs14.txt','w').write(SP.strip('\n').lstrip('@'))
    D=json.load(open('batch/dd_text.json')); U=json.load(open('/home/claude/media/q1/up.json')); R=json.load(open('/home/claude/media/q1/reels_q1.json')); R=[r for r in R if r['id'] not in S]
    for k,(t,x,kw,tags,(d,h)) in S.items():
        D[k]=x+E; print(k,len(x.split()),len(t)); s=x.split('. '); hook='. '.join(s[:2])+'.'; q=x.replace('? ','?|').replace('. ','.|').split('|')[-1]; dt=datetime.datetime.fromisoformat(d+'T'+h)
        U[k]=dict(file=f'q1/v/DD_{k}.mp4',title=t,desc=f"{kw}.\n\n{hook}\n\n{q}\n\n💬 Which deal should we decode next? Tell us in the comments.\n▶ Visit the channel: https://www.youtube.com/@TheDealDeskIndia\n\nThis explains the deal. It is not a recommendation. Narration is an AI voice.\n#shorts {' '.join(tags.split()[:3])}",alt=False,date=dt.strftime('%b %-d, %Y'),time=dt.strftime('%-I:%M %p'))
        R.append(dict(id=k,date=d,time=h,title=t,cover=t,caption=f"{kw}.\n\n{hook}\n\n{q}\n\n💬 Which deal should we decode next? Tell us in the comments.\n\n▶ Full story on YouTube: youtube.com/@TheDealDeskIndia (tap the link in our bio)\n\nNarration is an AI voice. This explains the deal. It is not a recommendation.\n\n{tags}"))
    json.dump(D,open('batch/dd_text.json','w'),ensure_ascii=False); json.dump(U,open('/home/claude/media/q1/up.json','w'),ensure_ascii=False,indent=1)
    json.dump(R,open('/home/claude/media/q1/reels_q1.json','w'),ensure_ascii=False,indent=1); json.dump(R,open('reels_q1.json','w'),ensure_ascii=False)
    print(json.dumps({k:D[k] for k in S}))
