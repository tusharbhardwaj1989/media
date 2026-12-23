cd /home/claude/q1
for n in $(seq 94 101); do python3 ddrun.py D$n && (cd /home/claude/outro && python3 add_outro.py /home/claude/ddgen/DD_D$n.mp4 /home/claude/media/q1/v/DD_D$n.mp4 dd); done > h.log 2>&1
echo HDONE >> h.log
