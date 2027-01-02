const dcash=(x,y,w,c=G,rot=0)=>`<g transform="translate(${x} ${y}) rotate(${rot})">${rect(-w/2,-w*.25,w,w*.5,c,12)}<circle r="${w*.15}" fill="${K}" opacity=".35"/>${T('$',0,w*.09,w*.26,C)}</g>`;
Object.assign(S,{
D158:{bg:'#1b2a4a',d:3.4,f:t=>{let s='';const n=Math.floor(4+22*eo(p(t,0,1.9)));for(let i=0;i<n;i++){const sway=Math.sin(t*3+i*.3)*i*.9+(t>2?ei(p(t,2,.9))*i*34:0);s+=`<g transform="translate(${500+sway+(i%3-1)*14} ${1640-i*34}) rotate(${(i%5-2)*1.6+(t>2?ei(p(t,2,.9))*i*2.2:0)})">${rect(-230,-17,460,32,i%2?C:'#d9d0ba',4)}${rect(-200,-6,180,8,'#9a937f')}${rect(60,-6,90,8,R)}</g>`}
 s+=T('$'+Math.round(47*(.3+.7*eo(p(t,0,1.3))))+' BILLION',540,400,210,Y)+T('OF RENT PROMISED',540,530,110,C);s+=pop('THEN BANKRUPT',540,690,165,'#ff6b5e',t,2.0);return s}},
D161:{bg:'#12344d',d:3.4,f:t=>{const out=eo(p(t,0,1.3)),bk2=eo(p(t,1.45,.45)),x=330+out*480-bk2*560;let s=rect(0,1260,1080,660,'#0c2434')+rect(40,860,210,400,'#7d1420',10)+T('DEAL',145,1090,86,C);
 const sag=t<1.3?120*(1-out):0;s+=`<path d="M250 1060 Q${(250+x)/2} ${1060+sag} ${x-50} 1075" stroke="${Y}" stroke-width="16" fill="none"/>`;const lean=t<1.45?8:-24*(1-p(t,1.9,.4));
 s+=`<g transform="rotate(${lean} ${x} 1260)">${man(x,1120+Math.abs(Math.sin(t*9))*-10*(t<1.3?1:0),1.9,C)}</g>`;
 s+=t<1.45?T('MUSK WANTED',540,410,170,C)+T('TO WALK AWAY',540,580,170,C):pop('ONE CLAUSE',540,430,215,Y,t,1.45)+pop('PULLED HIM BACK',540,610,150,C,t,1.85);return s}},
D163:{bg:'#3a1418',d:3.4,f:t=>{const k=.35+.65*eo(p(t,0,1.1)),h=980*k;let s=rect(150,1680-h,330,h,R)+rect(0,1680,1080,10,C)+T('CLAIMED',315,1790,80,C)+T('FOUND',765,1790,80,C);s+=T('$45 BILLION',540,400,230,C);
 if(t>1.3){const j=p(t,1.3,.3);s+=rect(600,1680-7*j,330,7*j,G)+pop('$255 MILLION',540,590,175,'#5fd99b',t,1.4);s+=`<path d="M765 ${1500+Math.sin(t*10)*14}v120m-40-44l40 44 40-44" stroke="${Y}" stroke-width="16" fill="none" opacity="${j}"/>`}return s}},
D164:{bg:'#14323a',d:3.4,f:t=>{const f=ei(p(t,1.35,.7)),tot=1000,h=tot*(1-.8*f);let s=rect(330,1720-h,420,h,G,8)+rect(0,1720,1080,10,C);for(let i=0;i<8;i++){if(f>0)s+=dcash(540+(i%2?1:-1)*(120+i*34)*f,800+i*60+f*1300,150,'#2a7f5a',(i%2?1:-1)*140*f)}
 s+=t<1.35?T('HP PAID',540,360,160,C)+T('$11 BILLION',540,590,220,Y):pop('$8.8 BILLION',540,410,215,'#ff6b5e',t,1.35)+pop('GONE IN A YEAR',540,590,150,C,t,1.8);return s}},
D160:{bg:'#101a3a',d:3.4,f:t=>{let s='';const q=p(t,1.2,2);for(let i=0;i<26;i++){const y=-200+((t-1.1)*900+i*170)%2300;if(t>1.15)s+=dcash(90+(i*271)%920,y-200+Math.max(0,(i%4)*-60),190,G,(i%5-2)*14)}
 s+=T('NETFLIX',540,t>1.15?620:640,230,C,{});if(t<=1.2)s+=`<g transform="rotate(${-7*p(t,.1,.25)} 540 950)">`+rect(150,740,780,300,'#ff6b5e',20)+T('LOST',540,1000,300,'#101a3a')+'</g>'+T('THE DEAL',540,1240,190,C);if(t>1.2)s+=rect(40,700,1000,620,'#101a3a',30)+pop('GOT PAID',540,880,170,C,t,1.2)+pop('$2.8 BILLION',540,1100,205,Y,t,1.4)+pop('FOR LOSING',540,1260,130,C,t,1.9);return s}},
D162:{bg:'#2a1746',d:3.3,f:t=>{const k=.4+.6*eo(p(t,0,.6)),j=p(t,1.2,.4);let s=rect(540-500*k,700,400,330,B,16)+rect(540+100*k,700,400,330,Y,16)+T('BUYER',540-500*k+200,905,130,C)+T('SELLER',540+100*k+200,905,130,K);
 s+=`<path d="M${540-60} 1360L${540-300*k} 1040M${540+60} 1360L${540+300*k} 1040" stroke="${C}" stroke-width="26" stroke-linecap="round"/>`+man(540,1500,2.6,C);s+=T('BIGGEST TAKEOVER',540,360,140,C)+T('ON RECORD',540,500,120,Y);s+=pop('SAME MAN',540,665,140,'#ff6b5e',t,1.3);return s}},
D166:{bg:'#0f3d3a',d:3.4,f:t=>{const k=ei(p(t,.3,1.1)),x=880-360*k,o=t>1.4?0:1;const mouth=.6-.55*p(t,1.2,.25);const r=t>1.4?300+30*Math.sin(t*12)*(1-p(t,1.4,.9)):190;let s='';
 if(o)s+=`<circle cx="${x}" cy="1120" r="${270*(1-.55*k)}" fill="${B}"/>`+T('BIG',x,1160,120*(1-.5*k),C);
 const a=mouth,cx=330+170*p(t,1.2,.3);s+=`<path d="M${cx} 1120L${cx+r*Math.cos(a)} ${1120-r*Math.sin(a)}A${r} ${r} 0 1 0 ${cx+r*Math.cos(a)} ${1120+r*Math.sin(a)}Z" fill="${Y}"/><circle cx="${cx+10}" cy="${1120-r*.55}" r="${r*.1}" fill="${K}"/>`+T(t>1.4?'FULL':'SMALL',cx-30,1160,t>1.4?170:96,K);
 s+=T('THE SMALL ONE',540,380,160,C)+T('BOUGHT THE BIG ONE',540,530,130,Y);s+=pop('−$99 BILLION',540,1620,190,'#ff6b5e',t,1.9);return s}}
});
for(const k in S)DUR[k]=S[k].d;
Object.assign(S,{
D159:{bg:'#2b1a12',d:3.4,f:t=>{let s='';const k=eo(p(t,0,1.1)),f=ei(p(t,1.6,.6));s+=rect(0,1000,1080,10,C);const h=640*k*(1-f);s+=rect(330,1010,420,h,R,6);if(f>0){const u=620*eo(p(t,1.95,.7));s+=rect(330,1000-u*.62,420,u*.62,G,6)+`<path d="M540 ${940-u*.62}l-60 60h120z" fill="${G}"/>`}
 s+=t<1.6?T('LOST',540,420,170,C)+T('$'+Math.round(80*(.4+.6*k))+' BILLION',540,620,220,'#ff6b5e')+T('IN SIX MONTHS',540,760,110,C):pop('THEN THE',540,330,120,C,t,1.6)+pop('BIGGEST IPO',540,500,200,Y,t,1.75);return s}},
D165:{bg:'#14323a',d:3.4,f:t=>{let s='';const b=p(t,1.1,1.1);for(let i=0;i<6;i++)s+=`<g opacity="${1-cl((t-1.1-i*.1)/.5)}">${bond(270+(i%2)*540,880+Math.floor(i/2)*270,(i%2?4:-4)+t*2)}</g>`;const v=(16.5*(1-eo(p(t,1,1.1)))).toFixed(1);s+=T(v<.1?'ZERO':v+' BILLION',540,430,v<.1?250:215,v<.1?'#ff6b5e':Y)+T('FRANCS OF BONDS',540,570,120,C);s+=pop('ONE',540,1000,260,C,t,2.1)+pop('WEEKEND',540,1230,230,C,t,2.3);return s}},
D167:{bg:'#101a3a',d:3.3,f:t=>{const k=.25+.75*eo(p(t,0,1.3)),c=ei(p(t,1.7,.35)),sh=t>1.7&&t<2.1?Math.sin(t*90)*12:0;let s=`<g transform="translate(${sh} 0)">`+rect(0,1660,1080,10,C)+`<g transform="translate(540 1660) scale(1 ${1-.45*c})">`+rect(-280,-430,560,430,R,10)+rect(-320,-520,640,110,Y,10)+T('TOY SHOP',0,-438,92,K)+rect(-60,-210,120,210,K,6)+rect(-240,-300,140,140,B,6)+rect(100,-300,140,140,B,6)+'</g>';
 const y=1130-(1-c)*360*(1)+c*246-60;s+=`<g transform="translate(540 ${t<.4?-400+p(t,0,.4)*(y+400):y})">${rect(-230,-150,460,210,'#3b3f4c',16)}${T('DEBT',0,5,170,C)}</g></g>`;s+=T('IT DID NOT BORROW',540,350,130,C)+(t>1.1?pop('THE MONEY',540,490,150,Y,t,.9):'');s+=pop('THAT BROKE IT',540,640,150,'#ff6b5e',t,1.85);return s}}
});
for(const k in S)DUR[k]=S[k].d;
