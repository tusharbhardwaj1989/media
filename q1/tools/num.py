import re
U={w:i for i,w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
T={w:20+10*i for i,w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split())}
O={'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,'eleventh':11,'twelfth':12,'thirteenth':13,'fourteenth':14,'nineteenth':19,'twentieth':20,'thirtieth':30}
def two(w):
    w=w.lower()
    if w in U: return U[w]
    if w in T: return T[w]
    if '-' in w:
        a,b=w.split('-',1)
        if a in T and b in U and U[b]<10: return T[a]+U[b]
def conv(words):
    """words: list of tokens (punctuation attached). returns list of (text, n_tokens_used)"""
    out=[];i=0;N=len(words)
    st=lambda w:re.sub(r'^[^\w]+|[^\w]+$','',w)
    pre=lambda w:re.match(r'^[^\w]*',w)[0]; suf=lambda w:re.search(r'[^\w]*$',w)[0]
    while i<N:
        w=st(words[i]);v=two(w);clean=lambda k:suf(words[k])==''
        # years
        if v is not None and 10<=v<=20 and i+1<N and clean(i):
            w2=st(words[i+1]).lower();v2=two(w2)
            if w2=='oh' and i+2<N and two(st(words[i+2])) is not None: out.append((pre(words[i])+f"{v}0{two(st(words[i+2]))}"+suf(words[i+2]),3));i+=3;continue
            if v2 is not None and v2>=10: out.append((pre(words[i])+f"{v}{v2:02d}"+suf(words[i+1]),2));i+=2;continue
            if w2=='hundred' and v!=20 and v!=10 and (i+2>=N or st(words[i+2]).lower()!='and'): 
                out.append((f"{v*100:,}"+suf(words[i+1]),2));i+=2;continue
        # cardinal groups with hundred/thousand
        if v is not None or (w.lower()=='a' and i+1<N and st(words[i+1]).lower() in('hundred','thousand')):
            tot=0;cur=1 if v is None else v;j=i+1;big=False;last=i
            while j<N and clean(j-1):
                x=st(words[j]).lower()
                if x=='hundred': cur*=100;big=True;last=j
                elif x=='thousand': tot+=cur*1000;cur=0;big=True;last=j
                elif x=='and' and big and j+1<N and two(st(words[j+1])) is not None and cur%100==0: j+=1;cur+=two(st(words[j]));last=j
                elif two(x) is not None and big and cur%100==0: cur+=two(x);last=j
                else: break
                j+=1
            tot+=cur
            nx=st(words[last+1]).lower() if last+1<N and suf(words[last])=='' else ''
            yr=big and (2001<=tot<=2030 or (v is not None and 17<=v<=19 and 1700<tot<=1999)) and nx not in('crore','lakh','rupees','people','miles','shares','years','soldiers','men','dollars','tonnes','kilometres','a')
            if big: out.append((pre(words[i])+(str(tot) if yr else f"{tot:,}")+suf(words[last]),last-i+1));i=last+1;continue
            if v is not None and i+2<N and st(words[i+1])=='point' and two(st(words[i+2])) is not None: out.append((f"{v}.{two(st(words[i+2]))}"+suf(words[i+2]),3));i+=3;continue
            if v is not None and v>10: out.append((pre(words[i])+str(v)+suf(words[i]),1));i+=1;continue
        lo=w.lower()
        if '-' in lo and lo.split('-')[0] in T and lo.split('-')[1] in O:
            n=T[lo.split('-')[0]]+O[lo.split('-')[1]];out.append((f"{n}{ {1:'st',2:'nd',3:'rd'}.get(n%10,'th')}"+suf(words[i]),1));i+=1;continue
        if lo in O and O[lo]>10: out.append((f"{O[lo]}th"+suf(words[i]),1));i+=1;continue
        out.append((words[i],1));i+=1
    assert sum(n for _,n in out)==N
    return out
if __name__=='__main__':
    import json
    s=set()
    for f in('batch/uh_text.json',):
        for k,t in json.load(open(f)).items():
            W=t.split();i=0
            for x,n in conv(W):
                if ' '.join(W[i:i+n])!=x: s.add((' '.join(W[i:i+n]),x))
                i+=n
    print(len(s));print(' | '.join(f'{a} > {b}' for a,b in sorted(s)))
