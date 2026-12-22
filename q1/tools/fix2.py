s=open('uh.txt').read()
R=[("But the foundations kept flooding, and then war came, and its steel was cut up for defences and bridges.","But then war came, its steel was cut up for defences and bridges, and the abandoned pit filled with water."),
("about eleven hundred artists, designers and sound engineers formed a secret unit.","about eleven hundred men, many of them artists, designers and sound engineers, formed a secret unit."),
("wrote Tetris in nineteen eighty-four on","wrote Tetris in the mid nineteen eighties on"),
("The one who worked out its height is hardly known.","The man often credited with finding its height is hardly known.")]
for a,b in R:
    print(s.count(a),a[:50]); assert s.count(a)==1; s=s.replace(a,b)
open('uh.txt','w').write(s)
