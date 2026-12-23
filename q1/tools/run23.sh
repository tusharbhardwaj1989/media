cd /home/claude/q1
for p in "DL1_1 DL1_2" DL1_3 DL1_4 DL1_5 "DL1_6 DL2_1" DL2_2 DL2_3 DL2_4 DL2_5 "DL2_6 DL3_1" "DL3_2 DL3_3" DL3_4 DL3_5 "DL3_6 C6_open C6_close"; do
 python3 split.py wav/${p// /_}.wav vol batch/long_text.json $p; done > dlsplit.log 2>&1; echo SPLITDONE >> dlsplit.log
bash pipe.sh > pipe.log 2>&1
for v in DL1 DL2 DL3; do python3 ddlong.py $v --dry > /dev/null 2>&1; python3 ddlong.py $v > $v.log 2>&1; done
echo ALLDONE >> pipe.log
