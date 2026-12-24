#!/bin/bash
# uhsheet.sh id... -> cs/uh.jpg, 7 frames per Short
cd /home/claude/q1; rm -f cs/r_*.jpg; i=0
for u in "$@"; do f=/home/claude/media/q1/v/UH_$u.mp4; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); echo $u $D
for k in 0 1 2 3 4 5 6; do t=$(python3 -c "print(0.4+($D-1)*$k/6)"); ffmpeg -v error -y -ss $t -i $f -frames:v 1 -vf scale=150:-1 cs/r_$(printf %03d $i).jpg; i=$((i+1)); done; done
ffmpeg -v error -y -framerate 1 -i cs/r_%03d.jpg -vf tile=14x$(( (i+13)/14 )) -frames:v 1 cs/uh.jpg
