cd /home/claude/q1
for v in UL1 UL2 UL3; do python3 longbuild.py $v; done > ul.log 2>&1; echo ULDONE >> ul.log
