"""Página /simulacion: buses animados sobre la ruta real.

Las posiciones, el aforo y el estado de los buses se calculan con supuestos (no hay GPS abierto):
la página lo dice con un aviso discreto y una tarjeta de supuestos. Nunca se presenta como dato en vivo.
"""

PAGINA_SIMULACION = r"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#2563eb">
<title>TransportPublic · Mapa del transporte</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
<style>
:root{--bg:#f5f8fc;--card:#fff;--txt:#14213d;--sub:#5b6b82;--line:#e3e8ef;--pri:#2563eb;--ok:#16a34a;--lleno:#ea580c;--fs:#94a3b8;--sh:0 6px 24px rgba(20,33,61,.08)}
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--txt)}
header{background:linear-gradient(135deg,#2563eb,#0ea5e9 70%,#06b6d4);color:#fff;padding:12px 18px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.back{color:#fff;text-decoration:none;width:38px;height:38px;border-radius:12px;background:rgba(255,255,255,.18);display:grid;place-items:center;font-size:18px}
header h1{font-size:19px;margin:0}header small{display:block;font-size:12px;opacity:.9}
.demo{margin-left:auto;font-size:12px;background:rgba(255,255,255,.92);color:#1e40af;padding:5px 10px;border-radius:999px;font-weight:600;cursor:help}
#reloj{font-size:26px;font-weight:800;font-variant-numeric:tabular-nums}
.barra{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:12px 18px;background:var(--card);border-bottom:1px solid var(--line)}
.srvs{display:flex;gap:6px;flex-wrap:wrap;max-height:96px;overflow:auto;flex:1 1 100%}
.srv{border:2px solid transparent;border-radius:12px;padding:7px 12px;font-weight:800;font-size:13px;color:#fff;cursor:pointer;opacity:.55;transition:.15s}
.srv.off{opacity:.28;filter:grayscale(.6)}
.srv.on{opacity:1;border-color:#14213d22;transform:scale(1.06);box-shadow:0 4px 12px rgba(0,0,0,.15)}
.ctl{margin-left:auto;display:flex;gap:8px;align-items:center;font-size:13px;color:var(--sub)}
.seg{display:flex;background:var(--bg);border-radius:10px;padding:3px}.seg button{border:0;background:transparent;padding:6px 10px;border-radius:8px;cursor:pointer;font-weight:600;color:var(--txt)}
.seg button.on{background:var(--card);box-shadow:0 1px 3px rgba(0,0,0,.12)}
.ctl input,.ctl select{border:1px solid var(--line);border-radius:10px;padding:6px 8px;font-size:13px;background:var(--card);color:var(--txt)}
.play{border:0;background:var(--pri);color:#fff;border-radius:10px;padding:7px 12px;font-weight:700;cursor:pointer}
main{display:grid;grid-template-columns:minmax(320px,1fr) 390px;gap:14px;padding:14px 18px;height:calc(100dvh - 140px)}
@media(max-width:900px){main{grid-template-columns:1fr;height:auto}#mapa{height:68vh}.ctl{margin-left:0}}
.mapa-card{background:var(--card);border-radius:18px;box-shadow:var(--sh);position:relative;overflow:hidden}
#mapa{width:100%;height:100%}
.ley{z-index:500}
.bus{display:flex;align-items:center;justify-content:center;border-radius:8px;color:#fff;font-weight:800;font-size:10px;border:2.5px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.35);min-width:32px;height:22px;padding:0 4px;white-space:nowrap;transition:background .3s}
.bus::after{content:"";position:absolute;inset:-6px;border-radius:12px;border:2px solid currentColor;opacity:0}
.estlbl{background:rgba(255,255,255,.9);border:0;box-shadow:0 1px 4px rgba(0,0,0,.15);font-weight:600;font-size:11px;padding:2px 6px;border-radius:6px}
.leaflet-tooltip-left.estlbl::before,.leaflet-tooltip-right.estlbl::before{display:none}
.live{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;background:rgba(255,255,255,.92);color:#166534;padding:5px 10px;border-radius:999px}
.live i{width:8px;height:8px;border-radius:50%;background:#16a34a;animation:lp 1.6s infinite}
@keyframes lp{0%{box-shadow:0 0 0 0 rgba(22,163,74,.6)}70%{box-shadow:0 0 0 8px rgba(22,163,74,0)}100%{box-shadow:0 0 0 0 rgba(22,163,74,0)}}
.ley{position:absolute;left:14px;bottom:12px;background:rgba(255,255,255,.92);border-radius:12px;padding:6px 10px;font-size:12px;display:flex;gap:12px;box-shadow:var(--sh)}
.ley i{width:10px;height:10px;border-radius:3px;display:inline-block;margin-right:4px;vertical-align:-1px}
aside{overflow:auto;display:flex;flex-direction:column;gap:12px}
.card{background:var(--card);border-radius:18px;box-shadow:var(--sh);padding:14px 16px}
.card h2{font-size:14px;margin:0 0 10px;color:var(--sub);font-weight:600;text-transform:uppercase;letter-spacing:.4px}
.prox{display:flex;align-items:center;gap:14px}
.prox .ico{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;color:#fff;font-weight:900;font-size:18px;flex:none}
.prox .big{font-size:34px;font-weight:900;line-height:1;font-variant-numeric:tabular-nums}
.prox .big small{font-size:15px;font-weight:700;color:var(--sub)}
.prog{height:6px;background:var(--line);border-radius:6px;margin-top:12px;overflow:hidden}.prog div{height:100%;background:linear-gradient(90deg,#2563eb,#06b6d4);border-radius:6px;transition:width .3s}
select.est{width:100%;padding:9px 10px;border-radius:12px;border:1px solid var(--line);font-size:14px;margin-bottom:10px;background:var(--card);color:var(--txt)}
.lleg{display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-top:1px solid var(--line);font-size:14px}
.min{font-weight:800;font-size:17px;font-variant-numeric:tabular-nums}
.tag{font-size:11px;padding:2px 8px;border-radius:999px;margin-left:6px;font-weight:700}
.t-ok{background:#dcfce7;color:#166534}.t-lleno{background:#ffedd5;color:#9a3412}.t-fs{background:#f1f5f9;color:#475569}
table{width:100%;border-collapse:collapse;font-size:13px}td,th{padding:5px 4px;border-bottom:1px solid var(--line);text-align:left}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
tr.sel td{background:#eff6ff;font-weight:600}
details.sup{font-size:12px;color:var(--sub);line-height:1.5}details.sup summary{cursor:pointer;font-weight:700;color:var(--txt)}
svg text{font-size:11.5px;fill:#334155;paint-order:stroke;stroke:#fff;stroke-width:4px;font-weight:500}
.est-g{cursor:pointer}.est-g.sel text{font-weight:800;fill:#1d4ed8}
@keyframes pul{0%{r:8;opacity:.6}100%{r:22;opacity:0}}.pulse{animation:pul 1.6s infinite}
</style></head><body>
<header><a class="back" href="/" title="Volver al chat">←</a>
<div><h1>Mapa del transporte</h1><small id="sub">Ruta, estaciones y salidas del horario oficial</small></div>
<span class="demo" title="La ATU todavía no publica el GPS de los buses. Las posiciones, el aforo y los minutos se calculan con supuestos (ver 'Cómo se calcula').">ⓘ Demo · posiciones calculadas, sin GPS en vivo</span>
<span class="live"><i></i>En movimiento</span><div id="reloj">--:--</div></header>
<div class="barra"><div class="seg" id="tabs"><button data-s="metropolitano" class="on">Metropolitano</button><button data-s="metro">Metro</button><button data-s="corredor">Corredores</button><button data-s="alimentador">Alimentadores</button></div><button class="play" id="sentido" title="Cambiar sentido">⇅ Sentido</button><div class="srvs" id="srvs"></div>
<div class="ctl"><input type="time" id="hini"></div></div>
<main><div class="mapa-card"><div id="mapa"></div><div id="aviso" style="display:none;position:absolute;top:14px;left:50%;transform:translateX(-50%);z-index:600;background:#fff;border-radius:16px;box-shadow:0 8px 30px rgba(0,0,0,.18);padding:12px 16px;font-size:14px;max-width:520px;text-align:center"></div>
<div class="ley"><span><i style="background:var(--ok)"></i>Con espacio</span><span><i style="background:var(--lleno)"></i>Lleno</span><span><i style="background:var(--fs)"></i>Fuera de servicio</span></div></div>
<aside>
<div class="card"><h2>Tu estación</h2><select class="est" id="estSel"></select>
<div class="prox"><div class="ico" id="pIco">A</div><div><div class="big" id="pMin">–</div><div id="pTxt" style="color:var(--sub);font-size:13px"></div></div></div>
<div class="prog"><div id="pBar" style="width:0"></div></div></div>
<div class="card"><h2>Siguientes buses</h2><div id="lista"></div></div>
<div class="card"><h2>Tiempo entre estaciones</h2><table id="tramos"></table></div>
<div class="card"><details class="sup" id="supuestos"></details></div>
</aside></main>
<script>
const $=id=>document.getElementById(id),NS='http://www.w3.org/2000/svg';
const COLORES={A:'#2563eb',B:'#16a34a',C:'#ea580c',D:'#9333ea',SX:'#dc2626',SXN:'#db2777','SXN-22A':'#be185d'};
const color=s=>COLORES[s]||(s==='L1'?'#2E7D32':s==='L2'?'#f59e0b':D&&D.sistema==='corredor'?({CR:'#dc2626',CA:'#2563eb',CM:'#7c3aed',CY:'#ca8a04'}[D.route_id.slice(0,2)]||'#0f766e'):D&&D.sistema==='alimentador'?'#0d9488':'#0f766e');
const colorRuta=x=>COLORES[x.servicio]||(x.route_id==='L1'?'#2E7D32':x.route_id==='L2'?'#f59e0b':x.sistema==='corredor'?({CR:'#dc2626',CA:'#2563eb',CM:'#7c3aed',CY:'#ca8a04'}[x.route_id.slice(0,2)]||'#0f766e'):x.sistema==='alimentador'?'#0d9488':'#0f766e');
let SIST='metropolitano',SENT=0,RUTA='A';
let D=null,simT=0,corriendo=true,ultimo=performance.now(),sel=0,arr=[],dep=[],vel=6,proy,LISTA=[];
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return((h>>>0)%100000)/100000};
const hhmm=s=>{s=Math.floor(s);return String(Math.floor(s/3600)%24).padStart(2,'0')+':'+String(Math.floor(s%3600/60)).padStart(2,'0')};
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);(p||$('mapa')).appendChild(e);return e}
function horaLima(){const n=new Date(Date.now()-5*3600e3);return n.getUTCHours()*3600+n.getUTCMinutes()*60}
async function init(){LISTA=await(await fetch('/api/simulacion/servicios')).json();
 $('tabs').querySelectorAll('button').forEach(b=>b.onclick=()=>{SIST=b.dataset.s;$('tabs').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));pintarChips();const r=LISTA.find(x=>x.sistema===SIST);if(r)elegirRuta(r.route_id)});
 $('sentido').onclick=()=>{SENT=1-SENT;elegirRuta(RUTA)};
 let h=horaLima();if(h<5.5*3600||h>21*3600)h=7*3600;simT=h;$('hini').value=hhmm(h);pintarChips();elegirRuta('A')}
function pintarChips(){const vistos=new Set(),rutas=LISTA.filter(x=>x.sistema===SIST&&!vistos.has(x.route_id)&&vistos.add(x.route_id));
 $('srvs').innerHTML=rutas.map(x=>`<button class="srv" style="background:${colorRuta(x)}" data-r="${x.route_id}" title="${x.destino}">${x.servicio}</button>`).join('');
 $('srvs').querySelectorAll('.srv').forEach(b=>b.onclick=()=>elegirRuta(b.dataset.r))}
function operaAhora(v,t){t=t%86400;return v.some(([a,b])=>(t>=a&&t<=b)||(t+86400>=a&&t+86400<=b))}
function marcarChips(){const vis=new Set();$('srvs').querySelectorAll('.srv').forEach(b=>{const op=LISTA.filter(x=>x.route_id===b.dataset.r);b.classList.toggle('off',!op.some(x=>operaAhora(x.ventanas,simT)));b.title=b.classList.contains('off')?'Fuera de horario ahora':''})}
function elegirRuta(rid){RUTA=rid;const op=LISTA.filter(x=>x.route_id===rid);const t=op.find(x=>x.sentido===SENT)||op[0];if(t){SENT=t.sentido;cargar(t.trip_id)}
 $('srvs').querySelectorAll('.srv').forEach(b=>b.classList.toggle('on',b.dataset.r===rid))}
async function cargar(trip){
 D=await(await fetch('/api/simulacion?trip='+encodeURIComponent(trip))).json();
 const v=D.supuestos.velocidad_kmh/3.6,det=D.supuestos.detencion_s;arr=[0];dep=[0];
 for(let i=1;i<D.estaciones.length;i++){arr[i]=dep[i-1]+(D.estaciones[i].dist-D.estaciones[i-1].dist)/v;dep[i]=arr[i]+det}
 sel=Math.max(0,D.estaciones.findIndex(e=>e.id==='MET:INDEPENDENCIA:NARANJAL'));
 $('estSel').innerHTML=D.estaciones.map((e,i)=>`<option value="${i}">${e.nombre}</option>`).join('');$('estSel').value=sel;
 $('sub').textContent=`${D.nombre} → ${D.destino} · ${D.estaciones.length} paradas · ${((D.estaciones.at(-1).dist-D.estaciones[0].dist)/1000).toFixed(1)} km`;
 $('pIco').textContent=D.servicio;$('pIco').style.background=color(D.servicio);dibujarMapa();tablaTramos();supuestos()}
let MAP=null,capa=null,marcas={};
function dibujarMapa(){if(typeof L==='undefined'){$('mapa').innerHTML='<div style="padding:30px;color:#5b6b82">No se pudo cargar el mapa (revisa la conexión o un bloqueador de contenido) y recarga la página.</div>';return}
 if(!MAP){MAP=L.map('mapa',{zoomControl:true,attributionControl:true});
  let fallos=0;const respaldo=()=>L.tileLayer('https://{s}.tile.openstreetmap.fr/hot/{z}/{x}/{y}.png',{maxZoom:19,subdomains:'abc',attribution:'&copy; colaboradores de OpenStreetMap, OSM France'});
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,
   attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">colaboradores de OpenStreetMap</a>'}).on('tileerror',function(){if(++fallos===4){this.remove();respaldo().addTo(MAP)}}).addTo(MAP)}
 if(capa)capa.remove();capa=L.layerGroup().addTo(MAP);marcas={};
 const line=D.trazado.map(p=>[p[0],p[1]]);
 L.polyline(line,{color:color(D.servicio),weight:12,opacity:.18}).addTo(capa);
 const pl=L.polyline(line,{color:color(D.servicio),weight:5,opacity:.9}).addTo(capa);
 D.estaciones.forEach((e,i)=>{const m=L.circleMarker([e.lat,e.lon],{radius:i===sel?9:6,color:i===sel?'#1d4ed8':color(D.servicio),weight:i===sel?4:2.5,fillColor:'#fff',fillOpacity:1}).addTo(capa);
  const fija=D.estaciones.length<=18||i===sel||i===0||i===D.estaciones.length-1;m.bindTooltip(e.nombre,{permanent:fija,direction:i%2?'left':'right',offset:[i%2?-8:8,0],className:'estlbl'});m.on('click',()=>elegir(i))});
 if(!dibujarMapa.encuadrado||dibujarMapa.trip!==D.trip_id){MAP.invalidateSize();setTimeout(()=>{MAP.invalidateSize();MAP.fitBounds(pl.getBounds(),{padding:[30,30]})},150);dibujarMapa.trip=D.trip_id;dibujarMapa.encuadrado=true}
 proy=true}
function marcaBus(clave,la,lo,c){let m=marcas[clave];
 const html=`<div class="bus" style="background:${c}">${D.servicio}</div>`;
 if(!m){m=marcas[clave]=L.marker([la,lo],{icon:L.divIcon({html,className:'',iconSize:null,iconAnchor:[16,11]}),zIndexOffset:1000}).addTo(capa);m._c=c}
 else{m.setLatLng([la,lo]);if(m._c!==c){m.setIcon(L.divIcon({html,className:'',iconSize:null,iconAnchor:[16,11]}));m._c=c}}
 m._vivo=true}
function elegir(i){sel=i;$('estSel').value=i;dibujarMapa();tablaTramos()}
function posEnTrazado(d){const p=D.trazado;let a=0,b=p.length-1;while(b-a>1){const m=(a+b)>>1;if(p[m][2]<=d)a=m;else b=m}
 const f=p[b][2]>p[a][2]?(d-p[a][2])/(p[b][2]-p[a][2]):0;return[p[a][0]+(p[b][0]-p[a][0])*f,p[a][1]+(p[b][1]-p[a][1])*f]}
function salidas(){const o=[];for(const w of D.salidas)for(let t=w.desde;t<w.hasta;t+=w.intervalo)o.push(t);return o}
function estado(t0){const h=hash(D.trip_id+t0),hora=t0%86400,punta=hora>=6.5*3600&&hora<=8.5*3600;if(h<D.supuestos.prob_fuera_servicio)return{fs:true};
 return{fs:false,llenoDesde:hash('ll'+D.trip_id+t0)<(punta?.55:.15)?Math.floor(hash('st'+t0)*Math.min(5,D.estaciones.length-1)):99}}
function distBus(t0,t){const r=t-t0,E=D.estaciones,n=E.length;if(r<0||r>arr[n-1])return null;
 for(let i=0;i<n;i++){if(r<=arr[i]){const f=(r-dep[i-1])/(arr[i]-dep[i-1]);return{d:E[i-1].dist+(E[i].dist-E[i-1].dist)*f,i:i-1}}if(r<=dep[i])return{d:E[i].dist,i}}return null}
function tick(){const a=performance.now();if(corriendo)simT+=(a-ultimo)/1000*vel;ultimo=a;
 if(D&&proy){$('reloj').textContent=hhmm(simT);for(const k in marcas)marcas[k]._vivo=false;const lista=[];
  for(const t0 of salidas()){const st=estado(t0),b=distBus(t0,simT);
   if(b){const[la,lo]=posEnTrazado(b.d),lleno=!st.fs&&b.i>=st.llenoDesde,c=st.fs?'#94a3b8':lleno?'#ea580c':'#16a34a';marcaBus(t0,la,lo,c)}
   const ll=t0+arr[sel];if(ll>=simT-20&&ll-simT<60*60&&t0<=simT+3600)lista.push({ll,st,lleno:!st.fs&&sel>=st.llenoDesde,t0})}
  for(const k in marcas)if(!marcas[k]._vivo){marcas[k].remove();delete marcas[k]}
  const hay=Object.keys(marcas).length>0,av=$('aviso');
  if(!hay){const prox=D.salidas.map(w=>w.desde).sort((a,b)=>a-b);const sig=prox.find(x=>x>simT%86400)??prox[0];
   const html=`<b>El ${D.servicio} no circula a esta hora.</b><br>Horario oficial en este sentido: ${D.salidas.map(w=>hhmm(w.desde)+'–'+hhmm(w.hasta)).join(', ')}.<br><button class="play" style="margin-top:8px" id="saltar">Ver a las ${hhmm(sig)}</button>`;
   av.style.display='block';if(av._h!==html){av._h=html;av.innerHTML=html;$('saltar').onclick=()=>{simT=sig+90;$('hini').value=hhmm(simT)}}}else{av.style.display='none';av._h=''}
  if(Math.floor(a/1000)!==tick._s){tick._s=Math.floor(a/1000);marcarChips()}
  lista.sort((a,b)=>a.ll-b.ll);const utiles=lista.filter(x=>!x.st.fs);
  if(utiles.length){const p=utiles[0],m=Math.max(0,Math.round((p.ll-simT)/60));
   $('pMin').innerHTML=m===0?'Llegando':`${m} <small>min</small>`;$('pTxt').textContent=`Próximo ${D.servicio} en ${D.estaciones[sel].nombre}`+(p.lleno?' · viene lleno, el siguiente trae espacio':'');
   const hw=(D.salidas.find(w=>p.t0>=w.desde&&p.t0<w.hasta)||{intervalo:600}).intervalo;$('pBar').style.width=Math.max(4,100-((p.ll-simT)/hw)*100)+'%'}
  else{$('pMin').innerHTML='<small>Fuera de horario</small>';$('pTxt').textContent='Horario oficial en este sentido: '+D.salidas.map(w=>hhmm(w.desde)+'–'+hhmm(w.hasta)).join(', ')+'. Prueba ⇅ Sentido.';$('pBar').style.width='0'}
  $('lista').innerHTML=lista.slice(0,5).map(x=>{const m=Math.max(0,Math.round((x.ll-simT)/60));
   const tag=x.st.fs?'<span class="tag t-fs">fuera de servicio</span>':x.lleno?'<span class="tag t-lleno">lleno</span>':'<span class="tag t-ok">con espacio</span>';
   return`<div class="lleg"><span><b style="color:${color(D.servicio)}">${D.servicio}</b> → ${D.destino}${tag}</span><span class="min">${m===0?'ya':m+' min'}</span></div>`}).join('')||'<div style="color:var(--sub);font-size:13px">Sin buses en la próxima hora.</div>'}
 requestAnimationFrame(tick)}
function tablaTramos(){const E=D.estaciones,v=D.supuestos.velocidad_kmh/3.6;let h='<tr><th>Tramo</th><th class="n">m</th><th class="n">min</th></tr>',tot=0;
 for(let i=1;i<E.length;i++){const dm=E[i].dist-E[i-1].dist,s=dm/v+D.supuestos.detencion_s;tot+=s;h+=`<tr class="${i===sel||i-1===sel?'sel':''}"><td>${E[i-1].nombre} → ${E[i].nombre}</td><td class="n">${Math.round(dm)}</td><td class="n">${(s/60).toFixed(1)}</td></tr>`}
 $('tramos').innerHTML=h+`<tr><th>Recorrido completo</th><th class="n">${Math.round(E.at(-1).dist-E[0].dist)}</th><th class="n">${Math.round(tot/60)}</th></tr>`}
function supuestos(){const s=D.supuestos;$('supuestos').innerHTML=`<summary>ⓘ Cómo se calcula</summary><p><b>Del horario oficial:</b> trazado de la ruta, estaciones, distancias e intervalo entre salidas. ${D.fuente}</p>${D.intervalo_supuesto?'<p><b>Intervalo entre salidas:</b> el feed no lo trae para esta ruta; se usa uno supuesto dentro de su horario oficial.</p>':''}
 <p><b>Calculado (la ATU aún no publica el GPS):</b> velocidad media de ${s.velocidad_kmh} km/h, ${s.detencion_s} s por estación, aforo (más buses llenos de 6:30 a 8:30) y ${Math.round(s.prob_fuera_servicio*100)} % de buses fuera de servicio. Cuando la ATU abra su GPS, estas posiciones pasan a ser medidas.</p>`}
$('estSel').onchange=e=>elegir(Number(e.target.value));
$('hini').onchange=()=>{const[h,m]=$('hini').value.split(':').map(Number);simT=h*3600+m*60};
window.addEventListener('resize',()=>MAP&&MAP.invalidateSize());
init();requestAnimationFrame(tick);
</script></body></html>"""
