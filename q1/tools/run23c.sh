cd /home/claude/q1
while ! grep -q CDONE csplit.log 2>/dev/null; do sleep 10; done
python3 split.py wav/C6_D38_C6_D46_C6_D37_C6_D39_C6_D53_C6_D51_C6_D50.wav vol batch/long_text.json C6_D38 C6_D46 C6_D37 C6_D39 C6_D53 C6_D51 C6_D50 > c6split.log 2>&1
for a in "D60 D61 D62" "D63 D64 D65"; do python3 split.py wav/${a// /_}.wav vo batch/dd_text.json $a; done > esplit.log 2>&1
for a in "U85 U86 U87" "U88 U89 U90" "U91 U92 U93" "U94 U95 U96"; do python3 split.py wav/${a// /_}.wav vo batch/uh_text.json $a; echo "SPLIT ${a// /_}" >> uhsplit.log; done >> esplit.log 2>&1
python3 ddrun.py D60 D61 D62 D63 D64 D65 > d6.log 2>&1
for k in D60 D61 D62 D63 D64 D65; do (cd /home/claude/outro && python3 add_outro.py /home/claude/ddgen/DD_$k.mp4 /home/claude/media/q1/v/DD_$k.mp4 dd); done >> d6.log 2>&1
python3 complong.py C6 > C6.log 2>&1
echo EDONE >> esplit.log
