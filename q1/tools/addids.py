import json,glob,collections
ids={}
s="""D104 HRrhJjmgO-Y D105 aX4juykvAYY D106 O-YWBjgg1Pk D107 5hkz8kP3XsQ D108 6OtYpr0Hlo0 D109 PqO5Y_J_cr8 D110 05n2oIbY7gU D111 -HVGGT62quM D112 2T2T6JI_-bE D113 IkIhWvqaRjk D114 NF-RK1cdVqY D115 5kiTFOH3C8s D116 2gWmJW9tL0I D117 KYDen8tVfSs D118 0WyUqPFJSLs D119 yinSRnGp1Uk D120 2FZQMSMp-_I D121 dN4iHPuTnqg D122 EGvTPsuEsVQ D123 1MolMZtYzjc D124 JifQB8G1Lrs D125 GWrxKctI3_Y D126 fwjqWmpg6F4 D127 ROSLrID0DMM D128 7DY95M2FEds D129 i7LXGUVJ6nI D130 emUPnTY4TfM D131 4vfRYOmA7jk D132 60M4NaJG2Nw D133 Z8a7jXNj9Vw D134 2FL5rRGvzWE D135 jxkGECnw4-w D136 l5MaJrjYQII D137 2uD_QMsJCf4""".split()
new=dict(zip(s[::2],s[1::2])); assert len(new)==34
Y=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_01EKwsrLMGvLumEckqy6f9qQ-99b63f50.txt')[0]))['data']
T={y['video']:y for y in Y}; U=json.load(open('/home/claude/media/q1/up.json'))
bad=[k for k,v in new.items() if v not in T or T[v]['video_title'].strip()!=U[k]['title'].strip()]
print('mismatch',bad,[(U[k]['title'],T.get(new[k])) for k in bad])
c=collections.Counter(y['video_title'] for y in Y); print('dups',[t for t,n in c.items() if n>1])
known=set(json.load(open('ids.json')).values())|set(new.values())
print('unknown private',[(y['video'],y['video_title']) for y in Y if y['privacy_status']=='private' and y['video'] not in known])
if not bad:
    for f in('ids.json','/home/claude/media/q1/ids.json'):
        J=json.load(open(f)); J.update(new); json.dump(J,open(f,'w')); print(f,len(J))
