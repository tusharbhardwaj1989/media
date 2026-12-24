cd /home/claude/q1
python3 split.py wav/D102_D103.wav vo batch/dd_text.json D102 D103 > isplit.log 2>&1
for f in wav/U139_*.wav wav/U14*_*.wav wav/U15*_*.wav wav/U160_*.wav; do b=$(basename $f .wav); [ -f vo/${b##*_}.json ] && continue; python3 split.py $f vo batch/uh_text.json ${b//_/ } >> isplit.log 2>&1; done
echo ISPLIT >> isplit.log
for n in 102 103; do python3 ddrun.py D$n && (cd /home/claude/outro && python3 add_outro.py /home/claude/ddgen/DD_D$n.mp4 /home/claude/media/q1/v/DD_D$n.mp4 dd); done > i.log 2>&1
for n in $(seq 85 162); do k=U$n; [ -f img/${k}_3.jpg ] && [ -f vo/$k.json ] && [ ! -f done_$k ] && { python3 uhauto.py $k && (cd /home/claude/outro && python3 add_outro.py /home/claude/q1/uhout/$k.mp4 /home/claude/media/q1/v/UH_$k.mp4 uh) && touch done_$k; }; done > u.log 2>&1
echo UDONE >> u.log
