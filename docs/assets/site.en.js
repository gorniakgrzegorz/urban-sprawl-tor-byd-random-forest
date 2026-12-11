
const ZAB={"Bydgoszcz": {"miasto": {"1985": 5006.3, "1990": 5736.9, "1995": 6203.2, "2000": 6378.9, "2005": 6533.7, "2010": 6733.6, "2015": 7047.5, "2020": 7249.2, "2025": 7339.4}, "strefa_0_2_5": {"1985": 676.3, "1990": 960.8, "1995": 1136.2, "2000": 1172.4, "2005": 1251.4, "2010": 1395.3, "2015": 1703.7, "2020": 1936.1, "2025": 2059.5}, "strefa_2_5_5": {"1985": 969.3, "1990": 1323.0, "1995": 1592.2, "2000": 1636.4, "2005": 1733.5, "2010": 1952.5, "2015": 2362.0, "2020": 2739.4, "2025": 2932.4}}, "Toruń": {"miasto": {"1985": 2984.4, "1990": 3485.5, "1995": 3735.0, "2000": 3868.3, "2005": 4042.2, "2006": 4142.6, "2010": 4366.5, "2015": 4672.6, "2020": 4878.5, "2025": 4980.9}, "strefa_0_2_5": {"1985": 624.9, "1990": 948.9, "1995": 1084.2, "2000": 1122.8, "2005": 1216.2, "2006": 1287.1, "2010": 1442.0, "2015": 1631.0, "2020": 1753.5, "2025": 1835.6}, "strefa_2_5_5": {"1985": 408.9, "1990": 595.5, "1995": 671.7, "2000": 687.5, "2005": 759.3, "2006": 806.7, "2010": 955.5, "2015": 1189.8, "2020": 1336.7, "2025": 1412.1}}}, KLATKI={"built": ["built_1975.jpg", "built_1980.jpg", "built_1985.jpg", "built_1990.jpg", "built_1995.jpg", "built_2000.jpg", "built_2005.jpg", "built_2010.jpg", "built_2015.jpg", "built_2020.jpg", "built_2025.jpg"], "lc": ["lc_1985.jpg", "lc_1990.jpg", "lc_1995.jpg", "lc_2000.jpg", "lc_2005.jpg", "lc_2010.jpg", "lc_2015.jpg", "lc_2020.jpg", "lc_2025.jpg"], "forms": ["forms_1990.jpg", "forms_1995.jpg", "forms_2000.jpg", "forms_2005.jpg", "forms_2010.jpg", "forms_2015.jpg", "forms_2020.jpg", "forms_2025.jpg"]};
// zakładki opisów rycin (role ARIA, strzałki)
document.querySelectorAll('.fig').forEach(f=>{const bs=[...f.querySelectorAll('.tabs button')];
 const act=b=>{bs.forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;});
  f.querySelectorAll('.tab').forEach(t=>t.classList.toggle('on',t.classList.contains(b.dataset.t)));};
 bs.forEach((b,i)=>{b.onclick=()=>act(b);b.onkeydown=e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const n=bs[(i+(e.key==='ArrowRight'?1:bs.length-1))%bs.length];act(n);n.focus();}};});});
// lightbox
const lb=document.getElementById('lbox');let lbFrom=null;
const zamknij=()=>{lb.style.display='none';if(lbFrom)lbFrom.focus();};
document.querySelectorAll('a.lb').forEach(a=>a.onclick=e=>{e.preventDefault();lbFrom=a;const im=document.getElementById('lbimg');im.src=a.href;im.alt=a.querySelector('img')?a.querySelector('img').alt:'';
 document.getElementById('lbcap').textContent=a.dataset.cap;lb.style.display='flex';document.getElementById('lbclose').focus();});
lb.onclick=e=>{if(e.target!==document.getElementById('lbimg'))zamknij();};document.addEventListener('keydown',e=>{if(e.key==='Escape'&&lb.style.display==='flex')zamknij();});
// film w nagłówku: pauza i ograniczenie ruchu
const ruch=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if(document.getElementById('frame')){
// odtwarzacz klatek
const OPIS={built:'Earlier built-up land (dark grey) and new built-up land of the period (red) over a Sentinel-2 summer 2025 composite. Epochs 1975 and 1980 come from the 60 m MSS model restricted to the 1985 built-up extent and are shown for illustration (they are not part of the results of the study), epochs 1985–2025 from the 30 m series A. In the first frame all built-up land is red, because it is the initial state. Growth in 1985–1990 is inflated by omissions in the 1985 epoch (the first-epoch artefact).',
 lc:'Maps of the four-class Random Forest model (Landsat 30 m, built-up class from series A) in the analysis zones. Forest area in these maps departs from CORINE by −26.1% to +35.7%, so changes between the non-built classes are not interpreted.',
 forms:'New built-up land of each five-year period by the number of built-up neighbours in a 3 × 3 window in the earlier epoch: infill (at least 4 of 8 neighbours), edge expansion (1–3) and leapfrog (0). To make the forms visible at page scale, the dominant form of new built-up land is shown in 300 m squares (10 × 10 pixels) with at least three new built-up pixels. In 1990–2025, leapfrog made up 18.4% of new built-up land around Toruń and 20.5% around Bydgoszcz.'};
const NAZWA={built:'Growth of built-up land',lc:'Four land cover classes',forms:'Growth forms'};
let mode='lc',idx=0,timer=null;const fr=document.getElementById('frame'),rng=document.getElementById('rng'),yr=document.getElementById('yr');
const zaladowane={};function wstepnie(m){if(zaladowane[m])return;zaladowane[m]=1;KLATKI[m].forEach(f=>{const i=new Image();i.src='/assets/anim/klatki/'+f;});}
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){wstepnie(mode);o.disconnect();if(!ruch&&!timer)document.getElementById('play').click();}}).observe(document.getElementById('animacje'));
function show(){const L=KLATKI[mode];idx=Math.max(0,Math.min(idx,L.length-1));fr.src='/assets/anim/klatki/'+L[idx];
 const y=L[idx].match(/(\d{4})/)[1];const lab=mode==='forms'?(+y-5)+'–'+y:y;yr.textContent=lab;rng.max=L.length-1;rng.value=idx;rng.setAttribute('aria-valuetext',lab);
 fr.alt=NAZWA[mode]+', '+lab+': Toruń (a) and Bydgoszcz (b)';document.getElementById('pdesc').textContent=OPIS[mode];}
rng.oninput=()=>{idx=+rng.value;show();};
document.querySelectorAll('#ptabs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('#ptabs button').forEach(x=>x.classList.toggle('on',x===b));mode=b.dataset.m;idx=0;wstepnie(mode);show();});
document.getElementById('play').onclick=function(){if(timer){clearInterval(timer);timer=null;this.textContent='▶';this.setAttribute('aria-label','play');return;}this.textContent='❚❚';this.setAttribute('aria-label','pause');
 wstepnie(mode);timer=setInterval(()=>{idx=(idx+1)%KLATKI[mode].length;show();},1100);};
show();

}
if(document.getElementById('svg')){
// wykres
let city='Toruń',view='idx';const svg=document.getElementById('svg'),tip=document.getElementById('tip');
const ZN={miasto:['city','#67000d'],strefa_0_2_5:['ring 0–2.5 km','#d95f02'],strefa_2_5_5:['ring 2.5–5 km','#1b9e77']};
function draw(){const d=ZAB[city];const mob=window.innerWidth<640;const W=mob?400:900,H=mob?400:420,m=mob?{l:52,r:90,t:34,b:36}:{l:70,r:150,t:20,b:44};const fs=mob?14:13;let S='';
 svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 const ser=Object.entries(d).map(([z,v])=>{let pts=Object.entries(v).map(([y,a])=>[+y,a]).filter(p=>p[0]!==2006).sort((a,b)=>a[0]-b[0]);
  if(view==='idx'){const b=v['1990'];pts=pts.map(p=>[p[0],100*p[1]/b]);}return [z,pts];});
 const ys=ser.flatMap(s=>s[1].map(p=>p[1]));const st=view==='ha'?1000:20;const ymax=Math.ceil(Math.max(...ys)*1.08/st)*st;const ymin=view==='ha'?0:Math.floor(Math.min(...ys)/20)*20;
 const X=y=>m.l+(y-1985)/40*(W-m.l-m.r),Y=v=>H-m.b-(v-ymin)/(ymax-ymin)*(H-m.t-m.b);
 const step=view==='ha'?(ymax>6000?2000:1000):(mob?40:20);
 for(let v=ymin;v<=ymax;v+=step){S+=`<line x1="${m.l}" x2="${W-m.r}" y1="${Y(v)}" y2="${Y(v)}" stroke="#e5e8e5"/><text x="${m.l-8}" y="${Y(v)+4}" text-anchor="end" font-size="${fs}" fill="#44546D">${v.toLocaleString('en-GB')}</text>`;}
 for(let y=1985;y<=2025;y+=(mob?10:5))S+=`<text x="${X(y)}" y="${H-m.b+22}" text-anchor="middle" font-size="${fs}" fill="#44546D">${y}</text>`;
 S+=`<rect x="${X(1985)}" y="${m.t}" width="${X(1990)-X(1985)}" height="${H-m.t-m.b}" fill="#000" opacity=".05"/>`;
 const yt=view==='ha'?'built-up area [ha]':'index 1990 = 100';S+=mob?`<text x="4" y="16" font-size="${fs}" fill="#44546D">${yt}</text>`:`<text x="14" y="${(H-m.b+m.t)/2}" transform="rotate(-90 14 ${(H-m.b+m.t)/2})" text-anchor="middle" font-size="${fs}" fill="#44546D">${yt}</text>`;
 let ly=[];ser.forEach(([z,p])=>{const [lab,c]=ZN[z];S+=`<polyline fill="none" stroke="${c}" stroke-width="3" points="${p.map(q=>X(q[0])+','+Y(q[1])).join(' ')}"/>`;
  p.forEach(q=>S+=`<circle cx="${X(q[0])}" cy="${Y(q[1])}" r="${mob?7:5}" fill="${c}" tabindex="0" role="img" aria-label="${city}, ${lab}, ${q[0]}: ${view==='ha'?q[1].toLocaleString('en-GB',{maximumFractionDigits:0})+' ha':q[1].toFixed(0)}"/>`);
  ly.push([Y(p[p.length-1][1]),mob?lab.replace('ring ',''):lab,c]);});
 ly.sort((a,b)=>a[0]-b[0]);for(let i=1;i<ly.length;i++)if(ly[i][0]-ly[i-1][0]<18)ly[i][0]=ly[i-1][0]+18;
 ly.forEach(([y,l,c])=>S+=`<text x="${W-m.r+(mob?12:10)}" y="${y+4}" font-size="${fs}" font-weight="600" fill="${c}">${l}</text>`);
 svg.innerHTML=S;
 const pokaz=(c,x,y)=>{tip.style.display='block';tip.style.left=x+12+'px';tip.style.top=y-30+'px';tip.textContent=c.getAttribute('aria-label');};
 svg.querySelectorAll('circle').forEach(c=>{c.onmousemove=e=>pokaz(c,e.clientX,e.clientY);c.onmouseleave=()=>tip.style.display='none';
  c.onclick=e=>{pokaz(c,e.clientX,e.clientY);setTimeout(()=>tip.style.display='none',2500);};
  c.onfocus=()=>{const r=c.getBoundingClientRect();pokaz(c,r.right,r.top);};c.onblur=()=>tip.style.display='none';});
 // tabela wartości
 const lata=[1985,1990,1995,2000,2005,2010,2015,2020,2025];let T='<table class="src"><tr><th>Zone</th>'+lata.map(y=>`<th>${y}</th>`).join('')+'</tr>';
 ser.forEach(([z,p])=>{T+=`<tr><td>${ZN[z][0]}</td>`+p.map(q=>`<td>${view==='ha'?q[1].toLocaleString('en-GB',{maximumFractionDigits:0}):q[1].toFixed(0)}</td>`).join('')+'</tr>';});
 document.getElementById('vtab').innerHTML=T+'</table>';}
document.querySelectorAll('#cmiasto button').forEach(b=>b.onclick=()=>{if(b.dataset.c){city=b.dataset.c;document.querySelectorAll('#cmiasto [data-c]').forEach(x=>x.classList.toggle('on',x===b));}
 else{view=b.dataset.v;document.querySelectorAll('#cmiasto [data-v]').forEach(x=>x.classList.toggle('on',x===b));}draw();});
let rt;window.addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(draw,200);});draw();


}
if(document.getElementById('proces')){
// animowany schemat metody
(function(){
 const T=[
  ['Landsat satellites have imaged the Earth’s surface every 16 days since the 1970s. For each epoch we compile all images from three years: the preceding year, the epoch year and the following year.','Landsat Collection 2 Level 2 (TM, ETM+, OLI), composites of the window t − 1 … t + 1; epochs 1975 and 1980 from Landsat MSS (Collection 2 Level 1, 60 m) in the animation only.'],
  ['Some images contain clouds. After masking them, the median of the remaining observations of each pixel is computed. The result is two cloud-free composites: summer and spring.','Masking of clouds, shadows and snow with the QA_PIXEL quality band; median of June–September (summer) and March–May (spring); harmonisation of TM and ETM+ to OLI with the coefficients of Roy et al. (2016).'],
  ['A supervised classifier needs a training sample. Its source is the present-day Dynamic World 2025 land cover map, from which points of known class are drawn.','Dynamic World 10 m annual label (mode of the Sentinel-2 scene labels, June–September 2025) aggregated to 30 m; stratified sampling of 1500 points per class, seed 42. In the app, the label source is Impact Observatory LULC 2023.'],
  ['A Random Forest model consists of several hundred decision trees. Each tree classifies a pixel from its reflectance in the spectral bands, including those outside the visible range. The built-up probability is derived from the results of the trees.','RandomForest, 300 trees, 4 features per split; 19 features in the project (18 in the app): 6 bands, NDVI, NDBI, NDWI, MNDWI, BU, BSI, GLCM contrast and entropy, spring indices. The model trained on 2025 classifies all earlier epochs unchanged.'],
  ['A pixel is classed as built-up when its probability reaches the threshold. A higher threshold reduces false detections at the cost of omissions; a lower one does the opposite.','Threshold p ≥ 0.55 in the project (chosen on CORINE 2006 cores), p ≥ 0.65 in the app (chosen on the 2005 epoch against the project’s series A).'],
  ['Two constraints order the map series: built-up land can occur only within the present-day extent (light green background), and once detected it remains built-up. The constraints remove spurious class changes of pixels between epochs.','Series A: B_t = M ∩ ⋃_{s ≤ t} R_s; extent mask M = Dynamic World 2015 ∪ 2025 (in the app IO LULC 2017 ∪ 2023).'],
  ['From the map series we compute the growth of built-up area, the coalescence and dispersion of patches, the directions of growth and the relation of built-up growth to population change.','Area and rate from 1990, SDG 11.3.1 (LCRPGR), patch metrics, growth forms (infill, edge expansion, leapfrog), Gini coefficient, Clark gradient, directions of expansion.'],
  ['Finally, the app vectorises the raster map: adjacent pixels of the same class form one polygon. The result is a GeoPackage file with the land cover classes, one layer per epoch, ready to open in QGIS.','File land_cover_4class.gpkg from Land Cover Rewind 1.5.0: layers land_cover_<year>, one polygon per connected single-class patch (4-connectivity), attributes epoch, class, name_en, name_pl, area_ha, in the raster coordinate system.']];
 // siatka prawdopodobieństw (krok 5)
 
 // serie (krok 6)
 
 document.querySelectorAll('.a-pkt circle').forEach((c,i)=>c.style.animationDelay=(0.3*i+0.4)+'s');
 document.querySelectorAll('.a-drz g').forEach((g,i)=>g.style.animationDelay=(0.5*i+0.3)+'s');
 const bs=[...document.querySelectorAll('.pr-nav button')],sc=[...document.querySelectorAll('.sc')];let cur=0,tm=null;
 function idz(i){cur=(i+sc.length)%sc.length;bs.forEach((b,k)=>{b.classList.toggle('on',k===cur);b.setAttribute('aria-selected',k===cur);});
  sc.forEach((x,k)=>{x.classList.remove('on');if(k===cur){void x.offsetWidth;x.classList.add('on');}});
  document.getElementById('prPro').textContent=T[cur][0];document.getElementById('prFach').textContent='Technical details: '+T[cur][1];}
 bs.forEach((b,k)=>b.onclick=()=>{stop();idz(k);});
 const pb=document.getElementById('prPlay');function stop(){if(tm){clearInterval(tm);tm=null;pb.textContent='▶ Play all';}}
 pb.onclick=()=>{if(tm){stop();return;}pb.textContent='❚❚ Pause';idz(cur);tm=setInterval(()=>{idz(cur+1);},6000);};
 document.getElementById('prPrev').onclick=()=>{stop();idz(cur-1);};document.getElementById('prNext').onclick=()=>{stop();idz(cur+1);};
 idz(0);
 (function(){var sec=document.getElementById('proces');if(!sec||ruch||!('IntersectionObserver' in window))return;var done=false;var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!done&&!tm){done=true;pb.click();io.disconnect();}});},{threshold:0.35});io.observe(sec);})();
})();

}
// po skoku z menu: ponowne dopasowanie po wczytaniu obrazów
document.querySelectorAll('nav.top a, .badges a[href^="#"]').forEach(a=>a.addEventListener('click',()=>{const id=a.getAttribute('href');setTimeout(()=>{const el=document.querySelector(id);if(el)el.scrollIntoView();},900);}));
if(document.getElementById('szukaj')){
// wyszukiwarka bibliografii (bez polskich znaków diakrytycznych)
const norm=t=>t.toLowerCase().normalize('NFD').replace(/\p{Diacritic}/gu,'').replace(/ł/g,'l');
document.querySelectorAll('#bib li').forEach(li=>li.dataset.n=norm(li.textContent));
document.getElementById('szukaj').oninput=e=>{const q=norm(e.target.value);document.querySelectorAll('#bib li').forEach(li=>li.style.display=li.dataset.n.includes(q)?'':'none');};


}
if(document.getElementById('hframe')){
// pierwszy ekran: epoki mapy
(function(){const F=KLATKI.built,P="",im=document.getElementById('hframe'),bs=[...document.querySelectorAll('#hepoki button')],yr=document.getElementById('hyr'),se=document.getElementById('hsens'),pb=document.getElementById('hplay');
 const T={"alt": "Built-up map of Toruń (a) and Bydgoszcz (b), epoch ", "mss": "Landsat MSS, 60 m pixel, for illustration only", "tm": "Landsat TM, ETM+ and OLI, 30 m pixel, series A", "graj": "Play 1975–2025", "stop": "Stop"};let t=null;
 function show(k){const y=F[k].match(/(\d{4})/)[1];im.src=P+'/assets/anim/klatki/'+F[k];im.alt=T.alt+y;yr.textContent=y;se.textContent=k<2?T.mss:T.tm;
  bs.forEach((b,i)=>{b.classList.toggle('on',i===k);b.classList.toggle('byl',i<k);b.setAttribute('aria-pressed',i===k);});}
 function stop(){if(t){clearInterval(t);t=null;pb.textContent=T.graj;}}
 function play(){stop();let k=0;show(0);pb.textContent=T.stop;t=setInterval(()=>{k++;show(k);if(k>=F.length-1)stop();},850);}
 bs.forEach((b,i)=>b.onclick=()=>{stop();show(i);});pb.onclick=()=>{t?stop():play();};
 let n=0;F.forEach(f=>{const i=new Image();i.onload=i.onerror=()=>{if(++n===F.length&&!ruch)play();};i.src=P+'/assets/anim/klatki/'+f;});
})();

}
// bibliografia: rozwiń, gdy odnośnik prowadzi do pozycji
(function(){const d=document.getElementById('bibd');if(!d)return;function chk(h){if(!h||h.length<2)return;let el;try{el=document.querySelector(h);}catch(e){return;}if(el&&d.contains(el)&&!d.open){d.open=true;setTimeout(()=>el.scrollIntoView(),30);}}
 document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a)chk(a.getAttribute('href'));},true);chk(location.hash);})();
// pasek postępu czytania i zaznaczenie bieżącej sekcji w menu
(function(){const bar=document.getElementById('postep'),ls=[...document.querySelectorAll('nav.top a[href^="#"]')],ss=ls.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);let tick=false;
 function upd(){tick=false;const d=document.documentElement,max=d.scrollHeight-innerHeight;bar.style.width=(max>0?scrollY/max*100:0)+'%';
  let cur=-1;ss.forEach((x,i)=>{if(x.getBoundingClientRect().top<=120)cur=i;});
  ls.forEach((a,i)=>{const on=i===cur;if(on&&!a.classList.contains('tu')){a.classList.add('tu');a.setAttribute('aria-current','true');const w=a.parentElement;w.scrollLeft=a.offsetLeft-w.clientWidth/2+a.clientWidth/2;}else if(!on){a.classList.remove('tu');a.removeAttribute('aria-current');}});}
 addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});upd();
})();
