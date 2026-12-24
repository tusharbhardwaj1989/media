#!/bin/bash
# commit every finished UH Short, print the full hash and finished ids
cd /home/claude/media
for f in ../q1/done_U*; do n=$(basename $f|sed s/done_//); git add q1/v/UH_$n.mp4; done; git add q1/ids.json q1/ids_long.json q1/up.json
git commit -qm "UH batch"; git push 2>&1|tail -1; git rev-parse HEAD; ls ../q1/done_U* | xargs -n1 basename | sed s/done_// | sort -V | tr '\n' ' '
