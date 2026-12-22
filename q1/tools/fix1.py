import re
s=open('uh.txt').read()
R=[("Then a British radio operator overheard the ambassador's own voice on the air.","Then British and American radio monitors overheard embassy conversations on the air."),
("Then the original watchtower was edited out.","Then the director's own watchtower was edited out."),
("For centuries Russia had used an old calendar that ran thirteen days behind most of Europe.","Russia still used an old calendar, which by then ran thirteen days behind most of Europe."),
("A nineteen-year-old with about fifty hours","An eighteen-year-old with about fifty hours"),
("A cola company once bought seventeen submarines.","A cola company once did a deal for seventeen submarines."),
("Why Pepsi Got a Soviet War Fleet","Pepsi, Vodka and 17 Soviet Submarines"),
("The jet went home to Moscow in crates.","The jet went home to the Soviet Union in crates."),
("The Photo of the Winter Palace Storming Is Fake","The Winter Palace Storming Photo Was Staged")]
for a,b in R:
    print(s.count(a),a[:50]); s=s.replace(a,b)
open('uh.txt','w').write(s)
