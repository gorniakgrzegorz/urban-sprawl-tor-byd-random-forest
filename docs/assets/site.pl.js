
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
const OPIS={built:'Zabudowa wcześniejsza (ciemnoszara) i nowa zabudowa w okresie (czerwona) na tle kompozytu Sentinel-2 z lata 2025 r. Epoki 1975 i 1980 pochodzą z modelu MSS 60 m ograniczonego do zasięgu zabudowy z 1985 r. i mają charakter poglądowy (nie wchodzą do wyników badań), epoki 1985–2025 z serii A 30 m. W pierwszej klatce cała zabudowa jest czerwona, bo to stan początkowy. Przyrost w okresie 1985–1990 jest zawyżony przez pominięcia w epoce 1985 (artefakt pierwszej epoki).',
 lc:'Mapy modelu czteroklasowego Random Forest (Landsat 30 m, klasa zabudowa z serii A) w strefach analizy. Powierzchnia lasów w tych mapach odbiega od CORINE od −26,1% do +35,7%, więc zmian między klasami niezabudowanymi nie interpretujemy.',
 forms:'Nowa zabudowa każdego pięciolecia według liczby zabudowanych sąsiadów w oknie 3 × 3 w epoce wcześniejszej: wypełnianie (co najmniej 4 z 8 sąsiadów), przyrost krawędziowy (1–3) i zabudowa skokowa (0). Aby formy były widoczne w skali strony, pokazano formę dominującą nowej zabudowy w kwadratach 300 m (10 × 10 pikseli) z co najmniej trzema pikselami nowej zabudowy. W latach 1990–2025 zabudowa skokowa stanowiła 18,4% nowej zabudowy wokół Torunia i 20,5% wokół Bydgoszczy.'};
const NAZWA={built:'Narastanie zabudowy',lc:'Cztery klasy pokrycia terenu',forms:'Formy przyrostu'};
let mode='lc',idx=0,timer=null;const fr=document.getElementById('frame'),rng=document.getElementById('rng'),yr=document.getElementById('yr');
const zaladowane={};function wstepnie(m){if(zaladowane[m])return;zaladowane[m]=1;KLATKI[m].forEach(f=>{const i=new Image();i.src='/assets/anim/klatki/'+f;});}
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){wstepnie(mode);o.disconnect();if(!ruch&&!timer)document.getElementById('play').click();}}).observe(document.getElementById('animacje'));
function show(){const L=KLATKI[mode];idx=Math.max(0,Math.min(idx,L.length-1));fr.src='/assets/anim/klatki/'+L[idx];
 const y=L[idx].match(/(\d{4})/)[1];const lab=mode==='forms'?(+y-5)+'–'+y:y;yr.textContent=lab;rng.max=L.length-1;rng.value=idx;rng.setAttribute('aria-valuetext',lab);
 fr.alt=NAZWA[mode]+', '+lab+': Toruń (a) i Bydgoszcz (b)';document.getElementById('pdesc').textContent=OPIS[mode];}
rng.oninput=()=>{idx=+rng.value;show();};
document.querySelectorAll('#ptabs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('#ptabs button').forEach(x=>x.classList.toggle('on',x===b));mode=b.dataset.m;idx=0;wstepnie(mode);show();});
document.getElementById('play').onclick=function(){if(timer){clearInterval(timer);timer=null;this.textContent='▶';this.setAttribute('aria-label','odtwórz');return;}this.textContent='❚❚';this.setAttribute('aria-label','zatrzymaj');
 wstepnie(mode);timer=setInterval(()=>{idx=(idx+1)%KLATKI[mode].length;show();},1100);};
show();

}
if(document.getElementById('svg')){
// wykres
let city='Toruń',view='idx';const svg=document.getElementById('svg'),tip=document.getElementById('tip');
const ZN={miasto:['miasto','#67000d'],strefa_0_2_5:['pierścień 0–2,5 km','#d95f02'],strefa_2_5_5:['pierścień 2,5–5 km','#1b9e77']};
function draw(){const d=ZAB[city];const mob=window.innerWidth<640;const W=mob?400:900,H=mob?400:420,m=mob?{l:52,r:90,t:34,b:36}:{l:70,r:150,t:20,b:44};const fs=mob?14:13;let S='';
 svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 const ser=Object.entries(d).map(([z,v])=>{let pts=Object.entries(v).map(([y,a])=>[+y,a]).filter(p=>p[0]!==2006).sort((a,b)=>a[0]-b[0]);
  if(view==='idx'){const b=v['1990'];pts=pts.map(p=>[p[0],100*p[1]/b]);}return [z,pts];});
 const ys=ser.flatMap(s=>s[1].map(p=>p[1]));const st=view==='ha'?1000:20;const ymax=Math.ceil(Math.max(...ys)*1.08/st)*st;const ymin=view==='ha'?0:Math.floor(Math.min(...ys)/20)*20;
 const X=y=>m.l+(y-1985)/40*(W-m.l-m.r),Y=v=>H-m.b-(v-ymin)/(ymax-ymin)*(H-m.t-m.b);
 const step=view==='ha'?(ymax>6000?2000:1000):(mob?40:20);
 for(let v=ymin;v<=ymax;v+=step){S+=`<line x1="${m.l}" x2="${W-m.r}" y1="${Y(v)}" y2="${Y(v)}" stroke="#e5e8e5"/><text x="${m.l-8}" y="${Y(v)+4}" text-anchor="end" font-size="${fs}" fill="#44546D">${v.toLocaleString('pl-PL')}</text>`;}
 for(let y=1985;y<=2025;y+=(mob?10:5))S+=`<text x="${X(y)}" y="${H-m.b+22}" text-anchor="middle" font-size="${fs}" fill="#44546D">${y}</text>`;
 S+=`<rect x="${X(1985)}" y="${m.t}" width="${X(1990)-X(1985)}" height="${H-m.t-m.b}" fill="#000" opacity=".05"/>`;
 const yt=view==='ha'?'powierzchnia zabudowy [ha]':'indeks 1990 = 100';S+=mob?`<text x="4" y="16" font-size="${fs}" fill="#44546D">${yt}</text>`:`<text x="14" y="${(H-m.b+m.t)/2}" transform="rotate(-90 14 ${(H-m.b+m.t)/2})" text-anchor="middle" font-size="${fs}" fill="#44546D">${yt}</text>`;
 let ly=[];ser.forEach(([z,p])=>{const [lab,c]=ZN[z];S+=`<polyline fill="none" stroke="${c}" stroke-width="3" points="${p.map(q=>X(q[0])+','+Y(q[1])).join(' ')}"/>`;
  p.forEach(q=>S+=`<circle cx="${X(q[0])}" cy="${Y(q[1])}" r="${mob?7:5}" fill="${c}" tabindex="0" role="img" aria-label="${city}, ${lab}, ${q[0]}: ${view==='ha'?q[1].toLocaleString('pl-PL',{maximumFractionDigits:0})+' ha':q[1].toFixed(0)}"/>`);
  ly.push([Y(p[p.length-1][1]),mob?lab.replace('pierścień ',''):lab,c]);});
 ly.sort((a,b)=>a[0]-b[0]);for(let i=1;i<ly.length;i++)if(ly[i][0]-ly[i-1][0]<18)ly[i][0]=ly[i-1][0]+18;
 ly.forEach(([y,l,c])=>S+=`<text x="${W-m.r+(mob?12:10)}" y="${y+4}" font-size="${fs}" font-weight="600" fill="${c}">${l}</text>`);
 svg.innerHTML=S;
 const pokaz=(c,x,y)=>{tip.style.display='block';tip.style.left=x+12+'px';tip.style.top=y-30+'px';tip.textContent=c.getAttribute('aria-label');};
 svg.querySelectorAll('circle').forEach(c=>{c.onmousemove=e=>pokaz(c,e.clientX,e.clientY);c.onmouseleave=()=>tip.style.display='none';
  c.onclick=e=>{pokaz(c,e.clientX,e.clientY);setTimeout(()=>tip.style.display='none',2500);};
  c.onfocus=()=>{const r=c.getBoundingClientRect();pokaz(c,r.right,r.top);};c.onblur=()=>tip.style.display='none';});
 // tabela wartości
 const lata=[1985,1990,1995,2000,2005,2010,2015,2020,2025];let T='<table class="src"><tr><th>Strefa</th>'+lata.map(y=>`<th>${y}</th>`).join('')+'</tr>';
 ser.forEach(([z,p])=>{T+=`<tr><td>${ZN[z][0]}</td>`+p.map(q=>`<td>${view==='ha'?q[1].toLocaleString('pl-PL',{maximumFractionDigits:0}):q[1].toFixed(0)}</td>`).join('')+'</tr>';});
 document.getElementById('vtab').innerHTML=T+'</table>';}
document.querySelectorAll('#cmiasto button').forEach(b=>b.onclick=()=>{if(b.dataset.c){city=b.dataset.c;document.querySelectorAll('#cmiasto [data-c]').forEach(x=>x.classList.toggle('on',x===b));}
 else{view=b.dataset.v;document.querySelectorAll('#cmiasto [data-v]').forEach(x=>x.classList.toggle('on',x===b));}draw();});
let rt;window.addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(draw,200);});draw();


}
if(document.getElementById('proces')){
// animowany schemat metody
(function(){
 const T=[
  ['Satelity Landsat od lat 70. obrazują powierzchnię Ziemi co 16 dni. Dla każdej epoki zestawiamy wszystkie obrazy z trzech lat: roku poprzedniego, roku epoki i roku następnego.','Landsat Collection 2 Level 2 (TM, ETM+, OLI), kompozyty z okna t − 1 … t + 1; epoki 1975 i 1980 z Landsat MSS (Collection 2 Level 1, 60 m) tylko w animacji.'],
  ['Część obrazów zawiera chmury. Po ich zamaskowaniu z pozostałych obserwacji każdego piksela liczona jest mediana. Powstają dwa kompozyty bezchmurne: letni i przedwiosenny.','Maskowanie chmur, cieni i śniegu na podstawie pasma jakości QA_PIXEL; mediana VI–IX (lato) i III–V (przedwiośnie); harmonizacja TM i ETM+ do OLI współczynnikami Roy i in. (2016).'],
  ['Klasyfikator nadzorowany wymaga próby uczącej. Jej źródłem jest współczesna mapa pokrycia terenu Dynamic World 2025, z której losowane są punkty o znanej klasie.','Etykieta roczna Dynamic World 10 m (moda etykiet scen Sentinel-2, VI–IX 2025) sprowadzona do 30 m; losowanie warstwowe 1500 punktów na klasę, ziarno 42. W aplikacji źródłem etykiet jest Impact Observatory LULC 2023.'],
  ['Model Random Forest składa się z kilkuset drzew decyzyjnych. Każde drzewo klasyfikuje piksel na podstawie odbicia w kanałach spektralnych, także spoza zakresu widzialnego. Z wyników drzew powstaje prawdopodobieństwo zabudowy.','RandomForest, 300 drzew, 4 cechy na podział; 19 cech w projekcie (18 w aplikacji): 6 pasm, NDVI, NDBI, NDWI, MNDWI, BU, BSI, kontrast i entropia GLCM, wskaźniki przedwiośnia. Model uczony na 2025 r. klasyfikuje bez zmian wszystkie wcześniejsze epoki.'],
  ['Piksel zalicza się do zabudowy, gdy prawdopodobieństwo osiąga próg. Wyższy próg zmniejsza liczbę fałszywych wykryć kosztem pominięć, niższy działa odwrotnie.','Próg p ≥ 0,55 w projekcie (wybrany na rdzeniach CORINE 2006), p ≥ 0,65 w aplikacji (wybrany na epoce 2005 względem serii A projektu).'],
  ['Serię map porządkują dwa więzy: zabudowa może wystąpić tylko w obrębie współczesnego zasięgu (jasnoniebieskie tło), a raz wykryta pozostaje zabudową. Więzy usuwają pozorne zmiany klasy pikseli między epokami.','Seria A: B_t = M ∩ ⋃_{s ≤ t} R_s; maska zasięgu M = Dynamic World 2015 ∪ 2025 (w aplikacji IO LULC 2017 ∪ 2023).'],
  ['Z serii map liczone są przyrost powierzchni zabudowy, scalanie i rozpraszanie płatów, kierunki przyrostu oraz relacja przyrostu zabudowy do zmian liczby ludności.','Powierzchnia i tempo od 1990 r., SDG 11.3.1 (LCRPGR), metryki płatów, formy przyrostu (wypełnianie, przyrost krawędziowy, zabudowa skokowa), współczynnik Giniego, gradient Clarka, kierunki ekspansji.'],
  ['Na koniec aplikacja wektoryzuje mapę rastrową: sąsiadujące piksele tej samej klasy tworzą jeden poligon. Wynikiem jest plik GeoPackage z klasami pokrycia terenu, z osobną warstwą dla każdej epoki, gotowy do otwarcia w QGIS.','Plik land_cover_4class.gpkg z aplikacji Land Cover Rewind 1.5.0: warstwy land_cover_<rok>, jeden poligon na spójny płat jednej klasy (sąsiedztwo 4-krotne), atrybuty epoch, class, name_en, name_pl, area_ha, układ współrzędnych rastra.']];
 // siatka prawdopodobieństw (krok 5)
 
 // serie (krok 6)
 
 document.querySelectorAll('.a-pkt circle').forEach((c,i)=>c.style.animationDelay=(0.3*i+0.4)+'s');
 document.querySelectorAll('.a-drz g').forEach((g,i)=>g.style.animationDelay=(0.5*i+0.3)+'s');
 const bs=[...document.querySelectorAll('.pr-nav button')],sc=[...document.querySelectorAll('.sc')];let cur=0,tm=null;
 function idz(i){cur=(i+sc.length)%sc.length;bs.forEach((b,k)=>{b.classList.toggle('on',k===cur);b.setAttribute('aria-selected',k===cur);});
  sc.forEach((x,k)=>{x.classList.remove('on');if(k===cur){void x.offsetWidth;x.classList.add('on');}});
  document.getElementById('prPro').textContent=T[cur][0];document.getElementById('prFach').textContent='Szczegóły techniczne: '+T[cur][1];}
 bs.forEach((b,k)=>b.onclick=()=>{stop();idz(k);});
 const pb=document.getElementById('prPlay');function stop(){if(tm){clearInterval(tm);tm=null;pb.textContent='▶ Odtwórz wszystko';}}
 pb.onclick=()=>{if(tm){stop();return;}pb.textContent='❚❚ Zatrzymaj';idz(cur);tm=setInterval(()=>{idz(cur+1);},6000);};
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
 const T={"alt": "Mapa zabudowy Torunia (a) i Bydgoszczy (b), epoka ", "mss": "Landsat MSS, piksel 60 m, tylko poglądowo", "tm": "Landsat TM, ETM+ i OLI, piksel 30 m, seria A", "graj": "Odtwórz 1975–2025", "stop": "Zatrzymaj"};let t=null;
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
