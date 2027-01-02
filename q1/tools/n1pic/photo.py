# photo.py <json of photos>: photo cards into over/
import json,sys,base64,os
from playwright.sync_api import sync_playwright
J=json.load(open(sys.argv[1]));os.makedirs('over',exist_ok=True)
CH=['','The strike','The drones','Two words in the UN Charter','The Congress that arrives today','Who speaks for Cuba?','The money and the boats','The clause','Who backs whom','Six things to watch']
# card: (name part, title html, tag, object-position)
M={'N1_1_02':('8859376','Four jets.','FILE PHOTO · F-35A, US Air Force','50% 40%'),
'N1_1_10':('ISS036','One strike.<br>Six stories.','REAL PHOTO · Havana from space, NASA','50% 50%'),
'N1_2_05':('ISS-42','Florida: <u>ships and bases</u>','REAL PHOTO · Florida and Key West, NASA','50% 50%'),
'N1_2_06':('8859376','That is the<br>military case.','FILE PHOTO · F-35A, US Air Force','50% 40%'),
'N1_2_19':('GBU39','A warning shot?<br><u>Or another front?</u>','FILE PHOTO · F-35 and small bombs, not this strike','50% 50%'),
'N1_3_07':('Sunset over UN','Can you<br>hit first?','REAL PHOTO · UN building, New York','50% 50%'),
'N1_3_19':('headquarters 3','It can judge.<br><u>It cannot stop anybody.</u>','REAL PHOTO · UN headquarters, New York','50% 40%'),
'N1_3_20':('Capitol Dome in Early','One place can.<br><u>Washington</u>','REAL PHOTO · Architect of the Capitol','50% 35%'),
'N1_4_07':('West Front March','Would it work?','REAL PHOTO · US Capitol, 2014','50% 40%'),
'N1_5_03':('Revolution Square','Havana: no talks<br>under pressure','REAL PHOTO · Revolution Square, Library of Congress','50% 50%'),
'N1_6_14':('Florida Straits','What does America<br>want from Cuba?','SATELLITE · the Florida Straits, NASA','50% 50%'),
'N1_7_03':('USS Maine entering','<u>1898</u><br>Spain is defeated.','REAL PHOTO · USS Maine in Havana, January 1898','50% 55%'),
'N1_7_06':('Muelle Luz','The troops<br>came back.','REAL PHOTO · Havana harbour, early 1900s','50% 50%'),
'N1_7_10':('Cuban missiles','Real photographs.<br><u>Real missiles.</u>','REAL PHOTO · Cuba, October 1962, US government','50% 50%'),
'N1_7_11':('U-2 photo','His generals<br>wanted to bomb.','REAL PHOTO · from a U-2 spy plane, October 1962','50% 50%'),
'N1_7_16':('USS Barry','The missiles<br>went home.','REAL PHOTO · US Navy and a Soviet freighter, 1962','50% 50%'),
'N1_8_03':('Guanabara','The threat: <u>any country<br>that sends oil</u>','FILE PHOTO · an oil tanker, US Navy','50% 50%')}
css='''*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;overflow:hidden;background:#101418}img{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover}.g{position:absolute;inset:0;background:linear-gradient(90deg,#0a0f14e0 0,#0a0f1499 45%,#0a0f1410 75%),linear-gradient(0deg,#0a0f14cc 0,#0a0f1400 35%)}.hd{position:absolute;left:80px;top:54px;font:600 34px Inter;letter-spacing:.06em;color:#f1eadb;background:#101418e6;padding:12px 22px;border-left:10px solid #e2402f}.tg{position:absolute;right:80px;top:60px;font:600 28px Inter;color:#14181d;background:#f5b82e;padding:10px 18px}.t{position:absolute;left:110px;top:470px;transform:translateY(-50%);font:400 130px/1.2 Anton;color:#f1eadb;text-shadow:0 4px 24px #000}.t u{text-decoration:none;color:#ff5a47}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1920,'height':1080})
    for n,(k,t,tag,pos) in M.items():
        q=[x for x in J if k in x]
        if not q: print('missing',n,k);continue
        g.set_content(f'<meta charset=utf8><style>{css}</style><img src="data:image/jpeg;base64,{J[q[0]]["b"]}" style="object-position:{pos}"><div class=g></div><div class=hd>{CH[int(n.split("_")[1])].upper()}</div><div class=tg>{tag}</div><div class=t>{t}</div>');g.wait_for_timeout(120);g.screenshot(path=f'over/{n}.jpg',type='jpeg',quality=92)
