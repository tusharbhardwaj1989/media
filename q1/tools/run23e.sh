cd /home/claude/q1
while ! grep -q FIXED DL1fix.log 2>/dev/null; do sleep 10; done
for c in C1 C3 C2 C4 C5; do python3 complong.py $c > $c.log 2>&1; done
echo CEDONE > ce.log
