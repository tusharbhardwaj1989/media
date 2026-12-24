cd /home/claude/q1
while ! grep -q ULDONE ul.log; do sleep 5; done
for v in UL2 UL3; do ffmpeg -v error -y -i lout/$v.mp4 -c:v libx264 -preset veryfast -crf 23 -c:a copy -movflags +faststart /tmp/$v.mp4 && mv /tmp/$v.mp4 /home/claude/media/q1/v/UH_$v.mp4 && echo ok $v; done > ulc.log 2>&1; echo ULC >> ulc.log
