# splits every new UH recording, builds the Shorts that have images, adds the outro
for f in wav/U*.wav; do b=$(basename $f .wav); last=${b##*_}; [ $b != U07_U04_U26_U05 ] && ! grep -q "^SPLIT $b" uhsplit.log 2>/dev/null && { python3 split.py $f vo batch/uh_text.json ${b//_/ } >> uhsplit.log 2>&1; echo "SPLIT $b" >> uhsplit.log; }
 for k in ${b//_/ }; do [ -f img/${k}_3.jpg ] && [ ! -f /home/claude/media/q1/v/UH_$k.mp4 ] && { python3 uhauto.py $k && (cd /home/claude/outro && python3 add_outro.py /home/claude/q1/uhout/$k.mp4 /home/claude/media/q1/v/UH_$k.mp4 uh); }; done; done; echo PIPEDONE
