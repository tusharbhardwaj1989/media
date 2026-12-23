cd /home/claude/q1
while ! grep -q ALLDONE pipe.log; do sleep 10; done
S(){ python3 split.py wav/${1// /_}.wav vol batch/long_text.json $1; }
{ S "UL3_6 C1_open C1_U55 C1_U51 C1_U07 C1_U23"; S "C1_U57 C1_U53 C1_U65 C1_close C2_open C2_U44 C2_U26 C2_U30 C2_U14 C2_U54 C2_U71 C2_U80 C2_close C3_open C3_U04 C3_U74 C3_U12"; S "C3_U28 C3_U18 C3_U68 C3_U62 C3_U34 C3_close C4_open C4_U42 C4_U58 C4_U64 C4_U69 C4_U77 C4_close C5_open C5_U48 C5_U60 C5_U52 C5_U59"; S "C5_U09 C5_U73 C5_close"; } > csplit.log 2>&1
for c in C1 C2 C3 C4 C5; do python3 complong.py $c > $c.log 2>&1; done
echo CDONE >> csplit.log
