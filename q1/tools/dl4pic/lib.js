const CH=['','The page nobody expected','Buy long, sell short','The man with the votes','Six weeks','The second chance','What was left'];
const K=[];let c=0;const ch=n=>c=n;
const PIC={};const add=(s,h,src)=>{const k=PIC[c+'|'+s];K.push({ch:c,s,src:src||'',clip:k||'',h:k?`<div class="pk">${h.replace(/<div class="ctr">/,'<div class="ctr pt">')}<div class="pv"></div></div>`:h})};
const big=(n,l,sub='')=>`<div class="ctr"><div class="big">${n}</div><div class="bl">${l}</div>${sub?`<div class="bs">${sub}</div>`:''}</div>`;
const q=(t,w)=>`<div class="ctr"><div class="qt">“${t}”</div><div class="qw">${w}</div></div>`;
const ask=t=>`<div class="ctr"><div class="ask">${t}</div></div>`;
const split=(a,b,on=2)=>`<div class="sp"><div class="pn a ${on==2||on==0?'':'dim'}"><h3>${a[0]}</h3><p>${a[1]}</p></div><div class="pn b ${on==2||on==1?'':'dim'}"><h3>${b[0]}</h3><p>${b[1]}</p></div></div>`;
const tiles=(L,on,cols=3)=>`<div class="tl" style="grid-template-columns:repeat(${cols},1fr)">${L.map((t,i)=>{t=Array.isArray(t)?t:[t,''];const o=on==='all'||(Array.isArray(on)?on.includes(i):on===i);return `<div class="ti ${o?'on':'dim'}"><b>${i+1}</b><h4>${t[0]}</h4>${t[1]?`<p>${t[1]}</p>`:''}</div>`}).join('')}</div>`;
const list=(t,L,n)=>`<div class="ls">${t?`<h2>${t}</h2>`:''}${L.map((x,i)=>`<div class="li ${i<n?(i==n-1?'on':''):'hid'}"><b>${x[0]}</b><span>${x[1]||''}</span></div>`).join('')}</div>`;
const doc=(h,t,f)=>`<div class="doc"><h5>${h}</h5><div class="dt">${t}</div><div class="df">${f}</div></div>`;
const bars=(t,L)=>`<div class="ls"><h2>${t}</h2>${L.map(x=>`<div class="br"><label>${x[0]}</label><div class="bt"><i style="width:${x[1]}%;background:${x[2]}"></i></div><b>${x[1]}%</b></div>`).join('')}</div>`;
const time=(L,n)=>`<div class="tm"><div class="ln"></div>${L.map((x,i)=>`<div class="tp ${i<n?(i==n-1?'on':''):'hid'}"><b>${x[0]}</b><i></i><span>${x[1]}</span></div>`).join('')}</div>`;
const flow=(L,on)=>`<div class="fl">${L.map((x,i)=>`<div class="fb ${i<=on?(i==on?'on':''):'dim'}"><h4>${x[0]}</h4><p>${x[1]}</p></div>`).join('<div class="ar">→</div>')}</div>`;
const fixF=f=>{const g=f.geometry;if(!g)return f;const P=(g.type=='Polygon'?[g.coordinates]:g.coordinates).filter(c=>d3.geoArea({type:'Polygon',coordinates:c})<6);return {type:'Feature',properties:f.properties,geometry:{type:'MultiPolygon',coordinates:P}}};
// maps: carib view uses country borders; world view is land only (no borders drawn anywhere near India)
function map(o){const W=1920,H=1080;let P=o.world?d3.geoNaturalEarth1().scale(330).translate([960,600]):d3.geoMercator().center(o.c||[-79.5,23]).scale(o.z||4200).translate([960,500]);
 const path=d3.geoPath(P);let s=`<svg class="mp" viewBox="0 0 ${W} ${H}"><rect width="1920" height="1080" fill="#0f2231"/>`;
 if(o.world)s+=`<path d="${path(topojson.feature(LAND,LAND.objects.land))}" fill="#33404c"/>`;
 else for(const f0 of topojson.feature(CTY,CTY.objects.countries).features){const f=fixF(f0);const n=f.properties.name,hl=(o.hl||{})[n];const d=path(f);if(d)s+=`<path d="${d}" fill="${hl||'#33404c'}" stroke="#0f2231" stroke-width="2"/>`}
 for(const r of o.rings||[]){s+=`<path d="${path(d3.geoCircle().center(r.at).radius(r.km/111.2)())}" fill="${r.fill||'none'}" stroke="${r.col||'#e9a63a'}" stroke-width="5" ${r.dash?'stroke-dasharray="18 14"':''}/>`}
 for(const l of o.lines||[]){const a=P(l[0]),b=P(l[1]),m=[(a[0]+b[0])/2+(l[3]||0),(a[1]+b[1])/2-(l[4]??70)];const g=Math.atan2(b[1]-m[1],b[0]-m[0])*57.3;s+=`<path d="M${a}Q${m} ${b}" fill="none" stroke="${l[2]||'#e9a63a'}" stroke-width="9" ${l[5]?'stroke-dasharray="20 16"':''}/><path d="M0 0L-34 -18L-34 18Z" fill="${l[2]||'#e9a63a'}" transform="translate(${b})rotate(${g})"/>`}
 for(const t of o.pts||[]){const p=P(t.at),dx=t.dx??24,dy=t.dy??12;if(!t.nodot)s+=`<circle cx="${p[0]}" cy="${p[1]}" r="${t.r||13}" fill="${t.col||'#e9a63a'}" stroke="#fff" stroke-width="4"/>`;s+=`<text x="${p[0]+dx}" y="${p[1]+dy}" text-anchor="${t.an||'start'}" class="ml" font-size="${t.fs||44}" fill="${t.tc||'#f1eadb'}">${t.t}</text>`}
 return s+'</svg>'+(o.box?`<div class="mb ${o.bp||''}"><h2>${o.box[0]}</h2><p>${o.box[1]||''}</p></div>`:'')}
const R='#e9a63a',B='#4f8fc0',G='#8b97a3';
const HAV=[-82.36,23.14],MIA=[-80.2,25.77],KW=[-81.78,24.55],GTM=[-75.13,19.95],CAR=[-66.9,10.5],MEX=[-96.1,19.2];
const CUBA={'Cuba':'#a8382c'},US={'Cuba':'#a8382c','United States of America':'#3e6a8e'};
