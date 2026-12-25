cd /home/claude/q1
for n in $(seq 104 137); do k=D$n
 while [ ! -f vo/$k.json ] ; do sleep 5; done
 [ -f done_$k ] && continue
 python3 ddrun.py $k && (cd /home/claude/outro && python3 add_outro.py /home/claude/ddgen/DD_$k.mp4 /home/claude/media/q1/v/DD_$k.mp4 dd) && touch done_$k
done
echo DDONE
