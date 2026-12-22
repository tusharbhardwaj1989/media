s=open('LONG_UH.md').read()
R=[("Radcliffe left India the day after his line was published.","Radcliffe left India within days of finishing his work."),
("he is the second man in twenty-one years to sit in a position like this. There will be a third.","another officer had faced a moment like this twenty-one years before. And there will be another."),
("He was not jailed, but he was not thanked,","He was not jailed, but he got no medal for it,"),
("For the first time that we know of, a Russian president was handed the case used to authorise a nuclear strike. Boris Yeltsin said so himself the next day.","The next day Boris Yeltsin said he had used the case that authorises a nuclear strike for the first time. Some experts doubt it was ever really activated."),
("It was a blocked ladder.","It may have been a blocked ladder."),
("A dark square, a crowd of soldiers running, a palace ahead of them.","A wide square, a crowd of soldiers running, a palace ahead of them."),
("It was taken three years later, at a theatre show.","It was taken three years later, for a theatre show."),
("Only one important building is not.","But the building that matters most is not."),
("He drove off with a car borrowed from the American embassy,","He drove off with a car from the American embassy,"),
("Someone took a photograph. A few details","Around that show, someone took a photograph. A few details"),
]
for a,b in R:
    n=s.count(a); print(n,a[:50]); s=s.replace(a,b)
open('LONG_UH.md','w').write(s)
