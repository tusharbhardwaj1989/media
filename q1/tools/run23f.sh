cd /home/claude/q1
for a in "D66 D67 D68" "D69 D70 D71" "D72 D73 D74" "D75 D76 D77" "D78 D79" "D80 D81 D82" "D83 D84 D85" "D86 D87 D88" "D89 D90 D91" "D92 D93"; do python3 split.py wav/${a// /_}.wav vo batch/dd_text.json $a; done > gsplit.log 2>&1
for n in $(seq 66 93); do python3 ddrun.py D$n && (cd /home/claude/outro && python3 add_outro.py /home/claude/ddgen/DD_D$n.mp4 /home/claude/media/q1/v/DD_D$n.mp4 dd); done > g.log 2>&1
echo GDONE >> g.log
