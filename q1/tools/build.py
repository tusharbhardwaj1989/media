import re,json,collections
def parse(fn):
    out=[]
    for blk in re.split(r'\n(?=[UD]\d\d\|)',open(fn).read().strip()):
        L=blk.split('\n');h=L[0].split('|')
        d=dict(id=h[0],series=h[1],title='|'.join(h[2:-1]),kw=h[-1],script=L[1].strip())
        for l in L[2:]:
            if l[:2] in('I:','V:','C:','F:'): d[l[0]]=l[2:].strip()
        out.append(d)
    return out
BAN=['just ','testament','tapestry','pivotal','game-changer','unprecedented','delve','landscape','realm','seamless','robust',"it's not","isn't about",'more than just','incredible','buckle','dive in']
def lint(d,cap):
    e=[];s=d['script'];n=len(s.split())
    if n>cap or n<62:e.append(f'words {n}')
    if len(d['title'])>65:e.append(f"title {len(d['title'])}")
    if re.match(r'In (nineteen|eighteen|two thousand|twenty|seventeen|sixteen)',s):e.append('opens with year')
    if not s.endswith('?'):e.append('no closing question')
    if not re.search(r'\b[Bb]ut\b|\b[Yy]et\b|\b[Ss]o\b|because',s):e.append('no but/so')
    if re.search(r'\d',s):e.append('digits')
    if d.get('I') and len(d['I'].split('|'))!=4:e.append('images!=4')
    for b in BAN[1:]:
        if b in s.lower():e.append('ban '+b)
    return e
if __name__=='__main__':
    U=parse('uh.txt');D=parse('dd.txt')
    for X,c in((U,96),(D,92)):
        ws=[len(d['script'].split()) for d in X];print(len(X),'words min/avg/max',min(ws),sum(ws)//len(ws),max(ws))
        assert len({d['title'] for d in X})==len(X)
        for d in X:
            e=lint(d,c)
            if e:print(d['id'],d['title'][:40],e)
    print(collections.Counter(d['series'] for d in U+D))
