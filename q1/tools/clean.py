import os
U='/mnt/user-data/uploads/Downloads/'
C="""dd_astra.wav dd_dalmia.wav dd_hubtown.wav dd_ibc.wav dd_madhav.wav dd_navi.wav dd_nlc.wav dd_s_anjali.wav dd_s_sagar.wav dd_s_sat.wav dd_s_tata.wav dd2_atomberg.wav dd2_carlsberg.wav dd2_oyo.wav dd2_vesuvius.wav dd_shorts_23-27dec_part1.txt dd_shorts_23-27dec_part2.txt dd_shorts_26-27dec.txt dd_shorts_27dec.txt dd_shorts_batch1.txt dd_shorts_extra_17dec.txt dd_shorts_rev_18dec.txt ep6_archive.json ep6_tiles.json tata_ch1.wav tata_ch2.wav tata_ch3.wav tata_ch4.wav tata_ch5.wav tata_ch6.wav tata_ch7.wav uh_dl_test.txt uh_ep6_script_v2.txt uh_ep6_script_v3.txt uh_ep6_script_v4.txt uh_lenin_exile.wav uh_lenin_train_vo_v1.wav uh_lenin_train_vo_v2.wav uh_michael.wav uh_shorts_21-27dec_v2.txt uh_shorts_28dec.txt uh_shorts_3more_19dec.txt uh_shorts_extra_17dec.txt uh_shorts_final_19dec_v3.txt uh_shorts_final_19dec.txt uh_shorts_rev_18dec.txt uh3_tiles_a.json uh3_tiles_b.json uh4_tiles.json uh5_tiles_a.json uh5_tiles_b.json uhx_cabin.png uhx_church.png uhx_crowd.png uhx_hunter.png uhx_officer.png uhx_pen.png uhx_road.png uhx_throne.png vo_b2.json vo_b3.json vo_dd_test1.json""".split()
G=["December 12, 2026 - 10_39AM","December 12, 2026 - 9_58AM"]+["December 19, 2026 - "+x for x in "11_19AM 11_21AM 11_23AM 11_24AM 11_25AM 11_26AM 11_27AM 11_28AM 11_48AM 11_49AM 7_06PM 7_07PM 7_09PM 7_10PM 7_11PM 7_18PM 7_19PM 7_20PM 7_21PM 7_22PM 7_28PM 7_29PM".split()]+["December 20, 2026 - "+x for x in "10_16AM 10_17AM 10_18AM 10_19AM 10_20AM 10_21AM 10_22AM 10_23AM 11_18AM 11_19AM 11_20AM 11_21AM 11_22AM 11_32AM 11_33AM 11_54AM 11_55AM 12_05PM 12_32PM 12_42PM".split()]
C+=["Generated Audio "+g+".wav" for g in G]
miss=[f for f in C if not os.path.exists(U+f)]; have=[f for f in C if f not in miss]
print(len(C),'have copies',len(have),'%.0f MB'%(sum(os.path.getsize(U+f) for f in have)/1e6)); print('no copy here:',miss)
EXC={"Generated Audio December 19, 2026 - 11_48AM.wav","Generated Audio December 19, 2026 - 11_49AM.wav","Generated Audio December 19, 2026 - 7_22PM.wav"}
L=[f for f in C if f not in EXC]+["SunOrganon_Thumb_A.jpg","TataAPL_Thumb_A.jpg"]
R=r"C:\Users\Dinesh Kr. Bhardwaj\Downloads"+"\\"
P=[R+f for f in L]
F=r"D:\Downloads\Footnotes of History"+"\\"
P+=[F+"Ep2_1905_The_Dress_Rehearsal.mp4",F+"Ep3_The_Players_REVIEW_720p.mp4",F+r"Ep3_upload\Ep3_The_Players.mp4",F+r"Ep4_upload\Ep4_The_War_That_Broke_the_Tsar_v2.mp4"]
open('/tmp/clean_list.txt','w').write('\n'.join(P)); print(len(P))
