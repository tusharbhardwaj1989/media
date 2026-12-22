s=open('uh.txt').read()
R=[("Swan Lake and solemn music had filled the screens when leaders died.","Solemn music and serious films had filled the screens when leaders died."),
("On D-Day he told Berlin that Normandy was a trick","Three days after D-Day, he told Berlin that Normandy was a trick"),
("The French offered money for every dead rat in Hanoi.","The French offered money for every rat tail in Hanoi."),
("So officials paid for each tail handed in. Thousands arrived every day.","So officials put a price on tails, and thousands arrived every day."),
("His own pen would not work properly. So he took one from the American TV chief sitting nearby. He read for about ten minutes. Then, that evening,","There were papers to sign, but his own pen would not work. So he borrowed one from the American TV chief in the room. His farewell speech lasted about ten minutes. That evening,")]
for a,b in R: assert s.count(a)==1,a; s=s.replace(a,b)
open('uh.txt','w').write(s)
